#!/usr/bin/env python3
"""Resumable NARA catalogue harvester.

The default operation is ``project``.  It creates collection state, enumerates
catalogue records, writes URL/manifest caches, and reports a conservative
pre-download projection.  It does not fetch media bytes.

``download`` is intentionally a separate command.  It stages each object,
validates the response, hashes it, checks the global index, and only then
publishes a new file.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
import os
import re
import shutil
import sys
import time
from dataclasses import asdict, dataclass
from pathlib import Path, PurePosixPath
from typing import Any, Iterable
from urllib.error import HTTPError, URLError
from urllib.parse import quote, unquote, urlencode, urlsplit
from urllib.request import Request, urlopen


DEFAULT_ROOT = Path(r"D:\nara")
DEFAULT_API = "https://catalog.archives.gov/proxy"
MIN_BYTES = 200 * 1024
PAGE_LIMIT = 100
RETRY_COUNT = 3
RETRY_SLEEP = 1.0
SAFE_SLUG = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]*$")
DEFAULT_ARCHIVE_DESTINATIONS = {
    "pbb_photos": Path("ORIGINAL_FILES/NARA/Blue_Book"),
    "pbb_mopix": Path("ORIGINAL_FILES/NARA/Blue_Book"),
    "pbb_cases": Path("ORIGINAL_FILES/NARA/Blue_Book_Cases"),
    "nsa_uap": Path("ORIGINAL_FILES/NARA/UAP"),
}
VIDEO_EXTENSIONS = {
    ".mp4",
    ".m4v",
    ".mov",
    ".avi",
    ".mkv",
    ".webm",
    ".wmv",
    ".mpeg",
    ".mpg",
    ".3gp",
    ".flv",
    ".ts",
}

COLLECTION_HEADER = ("rg", "naId", "term", "slug", "method")
MANIFEST_HEADER = (
    "rg",
    "naId",
    "term",
    "slug",
    "method",
    "record_naId",
    "series_naId",
    "series_title",
    "record_title",
    "object_id",
    "url",
    "filename",
    "extension",
    "object_size",
    "status",
)
PROJECTION_HEADER = (
    "slug",
    "requested",
    "eligible",
    "projected_unique",
    "projected_deduped",
    "known_duplicate_pct",
    "unverified_content",
    "under_200k",
    "already_done",
    "estimated_unique_bytes",
    "estimated_requested_bytes",
    "flag",
)


class HarvesterError(RuntimeError):
    pass


@dataclass(frozen=True)
class Collection:
    rg: str
    naid: str
    term: str
    slug: str
    method: str


@dataclass
class Candidate:
    rg: str
    naid: str
    term: str
    slug: str
    method: str
    record_naid: str
    series_naid: str
    series_title: str
    record_title: str
    object_id: str
    url: str
    filename: str
    extension: str
    object_size: int | None
    source_request: str


def clean_text(value: Any) -> str:
    return str(value or "").replace("\t", " ").replace("\r", " ").replace("\n", " ").strip()


def as_string(value: Any) -> str:
    if value is None:
        return ""
    return str(value)


def total_value(total: Any) -> tuple[int, str]:
    if isinstance(total, dict):
        return int(total.get("value") or 0), str(total.get("relation") or "eq")
    return int(total or 0), "eq"


def record_from_hit(hit: dict[str, Any]) -> dict[str, Any]:
    source = hit.get("_source") or {}
    record = dict(source.get("record") or {})
    record.update(hit.get("fields") or {})
    return record


def record_level(record: dict[str, Any]) -> str:
    return clean_text(record.get("levelOfDescription") or record.get("recordType"))


def record_ancestors(record: dict[str, Any]) -> list[dict[str, Any]]:
    value = record.get("ancestors") or []
    return value if isinstance(value, list) else []


def series_context(record: dict[str, Any]) -> tuple[str, str]:
    if record_level(record) == "series":
        return as_string(record.get("naId")), clean_text(record.get("title"))
    for ancestor in record_ancestors(record):
        if clean_text(ancestor.get("levelOfDescription")) == "series":
            return as_string(ancestor.get("naId")), clean_text(ancestor.get("title"))
    return "", ""


def record_group_number(record: dict[str, Any]) -> str:
    direct = record.get("recordGroupNumber")
    if direct is not None:
        return clean_text(direct)
    for ancestor in record_ancestors(record):
        if clean_text(ancestor.get("levelOfDescription")) == "recordGroup":
            value = ancestor.get("recordGroupNumber")
            if value is not None:
                return clean_text(value)
    return ""


def object_name(obj: dict[str, Any]) -> str:
    name = clean_text(obj.get("objectFilename"))
    if name:
        return Path(name).name
    url = clean_text(obj.get("objectUrl"))
    return Path(unquote(urlsplit(url).path)).name


def object_url(obj: dict[str, Any]) -> str:
    return clean_text(obj.get("objectUrl") or obj.get("url"))


def object_size(obj: dict[str, Any]) -> int | None:
    value = obj.get("objectFileSize")
    try:
        return int(value) if value is not None else None
    except (TypeError, ValueError):
        return None


def extension_for(name: str, url: str) -> str:
    extension = Path(name).suffix.lower()
    if extension:
        return extension
    return Path(unquote(urlsplit(url).path)).suffix.lower()


def candidate_objects(
    collection: Collection,
    record: dict[str, Any],
    source_request: str,
) -> Iterable[Candidate]:
    record_id = as_string(record.get("naId"))
    series_id, series_title = series_context(record)
    title = clean_text(record.get("title") or record.get("heading"))
    for obj in record.get("digitalObjects") or []:
        if not isinstance(obj, dict):
            continue
        url = object_url(obj)
        name = object_name(obj)
        extension = extension_for(name, url)
        # objectUrl is the catalogue's original digital object.  Do not use
        # thumbnailUrl, technicalMetadataUrl, IIIF derivatives, or an
        # extension allowlist: callers explicitly asked for every original
        # file type.
        if not url or not name:
            continue
        yield Candidate(
            rg=collection.rg,
            naid=collection.naid,
            term=collection.term,
            slug=collection.slug,
            method=collection.method,
            record_naid=record_id,
            series_naid=series_id,
            series_title=series_title,
            record_title=title,
            object_id=as_string(obj.get("objectId")),
            url=url,
            filename=name,
            extension=extension,
            object_size=object_size(obj),
            source_request=source_request,
        )


class NaraClient:
    def __init__(
        self,
        api_base: str = DEFAULT_API,
        retries: int = RETRY_COUNT,
        retry_sleep: float = RETRY_SLEEP,
    ) -> None:
        self.api_base = api_base.rstrip("/")
        self.retries = retries
        self.retry_sleep = retry_sleep

    def get_json(self, params: dict[str, Any]) -> dict[str, Any]:
        query = urlencode(
            [(key, value) for key, value in params.items() if value not in ("", None)]
        )
        url = f"{self.api_base}/records/search?{query}"
        last_error: Exception | None = None
        for attempt in range(1, self.retries + 1):
            try:
                request = Request(
                    url,
                    headers={
                        "Accept": "application/json",
                        "User-Agent": "nara-bulk-harvester/1.0",
                    },
                )
                with urlopen(request, timeout=120) as response:
                    payload = response.read()
                    content_type = response.headers.get("Content-Type", "")
                if not payload.lstrip().startswith(b"{") or "html" in content_type.lower():
                    raise HarvesterError(
                        f"catalog returned non-JSON for {url}: {content_type}"
                    )
                return json.loads(payload)
            except (HTTPError, URLError, TimeoutError, OSError, ValueError, HarvesterError) as error:
                last_error = error
                if attempt < self.retries:
                    time.sleep(self.retry_sleep)
        raise HarvesterError(f"catalog request failed after retries: {url}: {last_error}")

    def page(self, params: dict[str, Any], page: int, abbreviated: bool = False) -> dict[str, Any]:
        values = dict(params)
        values["page"] = page
        values["limit"] = PAGE_LIMIT
        if abbreviated:
            values["abbreviated"] = "true"
        return self.get_json(values)

    def full_record(self, naid: str) -> dict[str, Any] | None:
        data = self.get_json({"naId": naid})
        hits = ((data.get("body") or {}).get("hits") or {}).get("hits") or []
        if not hits:
            return None
        return record_from_hit(hits[0])


def load_collections(path: Path) -> list[Collection]:
    if not path.is_file():
        raise HarvesterError(f"collection manifest not found: {path}")
    with path.open("r", encoding="utf-8-sig", newline="") as stream:
        rows = list(csv.DictReader(stream, delimiter="\t"))
    if not rows or tuple(rows[0].keys()) != COLLECTION_HEADER:
        raise HarvesterError(
            f"{path} must have exactly this header: {' '.join(COLLECTION_HEADER)}"
        )
    collections: list[Collection] = []
    slugs: set[str] = set()
    for number, row in enumerate(rows, 2):
        values = {key: clean_text(row.get(key)) for key in COLLECTION_HEADER}
        if values["method"] not in {"ancestor", "typefilter", "q_rg"}:
            raise HarvesterError(f"{path}:{number}: unsupported method {values['method']!r}")
        if not values["rg"] or not values["slug"]:
            raise HarvesterError(f"{path}:{number}: rg and slug are required")
        if not SAFE_SLUG.fullmatch(values["slug"]):
            raise HarvesterError(f"{path}:{number}: unsafe slug {values['slug']!r}")
        if values["slug"] in slugs:
            raise HarvesterError(f"{path}:{number}: duplicate slug {values['slug']!r}")
        if values["method"] == "ancestor" and not values["naId"]:
            raise HarvesterError(f"{path}:{number}: ancestor requires naId")
        if values["method"] in {"typefilter", "q_rg"} and not values["term"]:
            raise HarvesterError(f"{path}:{number}: {values['method']} requires term")
        slugs.add(values["slug"])
        collections.append(
            Collection(
                rg=values["rg"],
                naid=values["naId"],
                term=values["term"],
                slug=values["slug"],
                method=values["method"],
            )
        )
    return collections


def ensure_file(path: Path, header: str | None = None) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists():
        return
    with path.open("x", encoding="utf-8", newline="\n") as stream:
        if header is not None:
            stream.write(header)


def ensure_collection_state(root: Path, collection: Collection) -> Path:
    folder = root / "coll" / collection.slug
    folder.mkdir(parents=True, exist_ok=True)
    ensure_file(folder / "urls.txt")
    ensure_file(folder / "done.txt")
    ensure_file(folder / "dupes.log")
    ensure_file(folder / "manifest.tsv", "\t".join(MANIFEST_HEADER) + "\n")
    return folder


def append_tsv(path: Path, row: Iterable[Any]) -> None:
    with path.open("a", encoding="utf-8", newline="\n") as stream:
        stream.write("\t".join(clean_text(value) for value in row) + "\n")


def load_lines(path: Path) -> set[str]:
    if not path.is_file():
        return set()
    return {line.strip() for line in path.read_text(encoding="utf-8", errors="replace").splitlines() if line.strip()}


def load_done_names(path: Path) -> set[str]:
    names: set[str] = set()
    for line in load_lines(path):
        names.add(line.split("\t", 1)[0].split(" ", 1)[0])
    return names


def load_index(root: Path) -> tuple[set[str], dict[str, str]]:
    path = root / "index.tsv"
    if not path.is_file():
        raise HarvesterError(f"global index missing: {path}")
    hashes: set[str] = set()
    urls: dict[str, str] = {}
    with path.open("r", encoding="utf-8-sig", newline="") as stream:
        reader = csv.reader(stream, delimiter="\t")
        header = next(reader, None)
        if header != ["sha256", "url", "filename"]:
            raise HarvesterError(f"{path} has wrong header")
        for line_number, row in enumerate(reader, 2):
            if len(row) != 3 or not re.fullmatch(r"[0-9a-fA-F]{64}", row[0]):
                raise HarvesterError(f"{path}:{line_number}: malformed index row")
            digest, url, _filename = row
            hashes.add(digest.lower())
            if url:
                urls[url] = digest.lower()
    return hashes, urls


def append_index(root: Path, digest: str, url: str, filename: str) -> None:
    append_tsv(root / "index.tsv", (digest, url, filename))


def write_url_if_new(path: Path, url: str, known: set[str]) -> None:
    if url in known:
        return
    with path.open("a", encoding="utf-8", newline="\n") as stream:
        stream.write(url + "\n")
    known.add(url)


def assign_filenames(candidates: list[Candidate]) -> None:
    counts: dict[str, int] = {}
    for candidate in candidates:
        counts[candidate.filename] = counts.get(candidate.filename, 0) + 1
    for candidate in candidates:
        if counts[candidate.filename] > 1:
            stem = Path(candidate.filename).stem
            suffix = Path(candidate.filename).suffix
            short = hashlib.sha1(candidate.url.encode("utf-8")).hexdigest()[:10]
            candidate.filename = f"{stem}--{short}{suffix}"


def collect_structural(
    client: NaraClient,
    collection: Collection,
    ancestor_id: str,
) -> tuple[list[Candidate], list[str]]:
    candidates: list[Candidate] = []
    errors: list[str] = []
    page = 1
    seen_record_ids: set[str] = set()
    search_after: str | None = None
    while True:
        if search_after is None:
            data = client.page({"ancestorNaId": ancestor_id}, page)
        else:
            data = client.get_json(
                {
                    "ancestorNaId": ancestor_id,
                    "limit": PAGE_LIMIT,
                    "searchAfter": search_after,
                }
            )
        hits = ((data.get("body") or {}).get("hits") or {})
        raw_hits = hits.get("hits") or []
        for hit in raw_hits:
            record = record_from_hit(hit)
            record_id = as_string(record.get("naId") or hit.get("_id"))
            if record_id in seen_record_ids:
                continue
            seen_record_ids.add(record_id)
            candidates.extend(
                candidate_objects(
                    collection,
                    record,
                    (
                        f"ancestorNaId={ancestor_id}&page={page}"
                        if search_after is None
                        else f"ancestorNaId={ancestor_id}&searchAfter={search_after}"
                    ),
                )
            )
        total, relation = total_value(hits.get("total"))
        if not raw_hits:
            break
        if search_after is None and relation == "eq" and page * PAGE_LIMIT < total:
            if page < 100:
                page += 1
                continue
            last_sort = raw_hits[-1].get("sort") or []
            search_after = as_string(last_sort[-1] if last_sort else raw_hits[-1].get("_id"))
            if not search_after:
                errors.append(
                    f"ancestorNaId={ancestor_id} reached the 10,000-result API ceiling "
                    "without a usable searchAfter cursor"
                )
                break
            continue
        if search_after is None:
            break
        last_sort = raw_hits[-1].get("sort") or []
        next_cursor = as_string(last_sort[-1] if last_sort else raw_hits[-1].get("_id"))
        if not next_cursor or next_cursor == search_after:
            break
        search_after = next_cursor
    if not candidates:
        errors.append(
            f"ancestorNaId={ancestor_id} returned no descendant digital objects; "
            "the supplied ID may be a leaf or non-record authority ID"
        )
    return candidates, errors


def locate_ids(
    client: NaraClient,
    collection: Collection,
) -> tuple[list[str], list[str]]:
    params: dict[str, Any] = {
        "recordGroupNumber": collection.rg,
    }
    if collection.method == "q_rg":
        params["q"] = collection.term
    else:
        params["typeOfMaterials"] = collection.term
    ids: list[str] = []
    errors: list[str] = []
    page = 1
    while True:
        data = client.page(params, page, abbreviated=True)
        hits = ((data.get("body") or {}).get("hits") or {})
        raw_hits = hits.get("hits") or []
        for hit in raw_hits:
            record = record_from_hit(hit)
            number = record_group_number(record)
            if number and number != collection.rg:
                continue
            naid = as_string(record.get("naId"))
            if naid and naid not in ids:
                ids.append(naid)
        total, relation = total_value(hits.get("total"))
        if not raw_hits or (relation == "eq" and page * PAGE_LIMIT >= total):
            break
        page += 1
    if not ids:
        errors.append(f"locator returned no records for {collection.method}:{collection.term!r}")
    return ids, errors


def collect_located(
    client: NaraClient,
    collection: Collection,
) -> tuple[list[Candidate], list[str]]:
    ids, errors = locate_ids(client, collection)
    candidates: list[Candidate] = []
    seen_ids: set[str] = set()
    for naid in ids:
        if naid in seen_ids:
            continue
        seen_ids.add(naid)
        record = client.full_record(naid)
        if record is None:
            errors.append(f"naId={naid} could not be retrieved after locator")
            continue
        level = record_level(record)
        if level == "series":
            found, found_errors = collect_structural(client, collection, naid)
            candidates.extend(found)
            errors.extend(found_errors)
        else:
            # The locator only identifies the record.  Object metadata is
            # fetched by naId, never by replaying q= or a type filter.
            candidates.extend(candidate_objects(collection, record, f"naId={naid}"))
    return candidates, errors


def collect_precovered_mopix(
    root: Path,
    collection: Collection,
) -> tuple[list[Candidate], list[str]]:
    """Use the user-supplied complete MP4 inventory as a no-download set.

    The manifest's 10468957 is an organization NAID, not an ancestor NAID.
    The supplied mp4.txt inventory is explicit and contains the already-held
    48 original MP4 URLs, so it is safer to record those as covered than to
    reinterpret the organization as a series.
    """
    source = root / "mp4.txt"
    if not source.is_file():
        return [], ["pbb_mopix precovered inventory mp4.txt is missing"]
    urls = [line.strip() for line in source.read_text(encoding="utf-8", errors="replace").splitlines() if line.strip()]
    if len(urls) != 48 or len(set(urls)) != 48:
        return [], [f"pbb_mopix precovered inventory expected 48 unique URLs, found {len(set(urls))}"]
    candidates: list[Candidate] = []
    for url in urls:
        filename = Path(unquote(urlsplit(url).path)).name
        candidates.append(
            Candidate(
                rg=collection.rg,
                naid=collection.naid,
                term=collection.term,
                slug=collection.slug,
                method=collection.method,
                record_naid="",
                series_naid="",
                series_title="precovered original MP4 inventory",
                record_title="already held; do not restore",
                object_id="",
                url=url,
                filename=filename,
                extension=Path(filename).suffix.lower(),
                object_size=None,
                source_request="precovered:mp4.txt",
            )
        )
    return unique_candidates(candidates), []


def unique_candidates(candidates: list[Candidate]) -> list[Candidate]:
    by_url: dict[str, Candidate] = {}
    for candidate in candidates:
        by_url.setdefault(candidate.url, candidate)
    result = list(by_url.values())
    result.sort(key=lambda item: (item.filename.lower(), item.url))
    assign_filenames(result)
    return result


def merge_candidates(old: list[Candidate], new: list[Candidate]) -> list[Candidate]:
    merged: dict[str, Candidate] = {candidate.url: candidate for candidate in old}
    merged.update({candidate.url: candidate for candidate in new})
    return unique_candidates(list(merged.values()))


def cache_candidates(folder: Path, candidates: list[Candidate]) -> None:
    path = folder / "candidates.jsonl"
    existing_urls = {candidate.url for candidate in load_candidates(folder)}
    with path.open("a", encoding="utf-8", newline="\n") as stream:
        for candidate in candidates:
            if candidate.url in existing_urls:
                continue
            stream.write(json.dumps(asdict(candidate), ensure_ascii=False) + "\n")
            existing_urls.add(candidate.url)


def load_candidates(folder: Path) -> list[Candidate]:
    path = folder / "candidates.jsonl"
    if not path.is_file():
        return []
    values: list[Candidate] = []
    for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
        if line.strip():
            values.append(Candidate(**json.loads(line)))
    return values


def append_manifest_rows(
    root: Path,
    folder: Path,
    collection: Collection,
    candidates: list[Candidate],
) -> None:
    existing = load_lines(folder / "manifest.tsv")
    root_manifest = root / "manifest.tsv"
    ensure_file(root_manifest, "\t".join(MANIFEST_HEADER) + "\n")
    root_existing = load_lines(root_manifest)
    for candidate in candidates:
        row = (
            collection.rg,
            collection.naid,
            collection.term,
            collection.slug,
            collection.method,
            candidate.record_naid,
            candidate.series_naid,
            candidate.series_title,
            candidate.record_title,
            candidate.object_id,
            candidate.url,
            candidate.filename,
            candidate.extension,
            "" if candidate.object_size is None else candidate.object_size,
            "enumerated",
        )
        line = "\t".join(clean_text(value) for value in row)
        if line not in existing:
            append_tsv(folder / "manifest.tsv", row)
            existing.add(line)
        if line not in root_existing:
            append_tsv(root_manifest, row)
            root_existing.add(line)


def project_collection(
    root: Path,
    collection: Collection,
    candidates: list[Candidate],
    index_hashes: set[str],
    index_urls: dict[str, str],
    global_seen_urls: set[str],
) -> dict[str, Any]:
    folder = root / "coll" / collection.slug
    done = load_done_names(folder / "done.txt")
    requested = len(candidates)
    eligible = 0
    projected_unique = 0
    projected_deduped = 0
    under_200k = 0
    already_done = 0
    unverified = 0
    requested_bytes = 0
    unique_bytes = 0
    for candidate in candidates:
        if candidate.object_size is not None:
            requested_bytes += max(candidate.object_size, 0)
        if candidate.filename in done:
            already_done += 1
            projected_deduped += 1
            continue
        if candidate.object_size is not None and candidate.object_size < MIN_BYTES:
            under_200k += 1
            projected_deduped += 1
            continue
        eligible += 1
        known_hash = index_urls.get(candidate.url)
        if known_hash and known_hash in index_hashes:
            projected_deduped += 1
            continue
        if candidate.url in global_seen_urls:
            projected_deduped += 1
            continue
        global_seen_urls.add(candidate.url)
        projected_unique += 1
        if candidate.object_size is not None:
            unique_bytes += max(candidate.object_size, 0)
        else:
            unverified += 1
    pct = (projected_deduped / requested * 100.0) if requested else 0.0
    flag = ""
    if projected_unique < 5:
        flag = "UNDIGITIZED_OR_ALREADY_COVERED"
    return {
        "slug": collection.slug,
        "requested": requested,
        "eligible": eligible,
        "projected_unique": projected_unique,
        "projected_deduped": projected_deduped,
        "known_duplicate_pct": f"{pct:.2f}",
        "unverified_content": unverified,
        "under_200k": under_200k,
        "already_done": already_done,
        "estimated_unique_bytes": unique_bytes,
        "estimated_requested_bytes": requested_bytes,
        "flag": flag,
    }


def disk_free_bytes(root: Path) -> int:
    return shutil.disk_usage(root.anchor or root).free


def format_bytes(value: int) -> str:
    units = ("B", "KB", "MB", "GB", "TB")
    number = float(value)
    for unit in units:
        if number < 1024 or unit == units[-1]:
            return f"{number:.2f} {unit}"
        number /= 1024
    return f"{value} B"


def is_video(candidate: Candidate) -> bool:
    return candidate.extension.lower() in VIDEO_EXTENSIONS


def record_link(naid: str) -> str:
    return f"https://catalog.archives.gov/id/{quote(naid)}" if naid else ""


def write_video_references(
    root: Path,
    collections: list[Collection],
    archive_root: Path | None = None,
) -> tuple[Path, int]:
    """Write reference-only links for every cached video object.

    This intentionally does not open any media URL.  The global index is also
    included so already-held Roswell/Blue Book videos remain discoverable even
    when they are outside the current collection manifest.
    """
    header = (
        "slug",
        "topic",
        "record_naId",
        "series_naId",
        "record_title",
        "filename",
        "bytes",
        "catalog_record",
        "source_url",
        "status",
    )
    rows: list[tuple[str, ...]] = []
    seen: set[tuple[str, str]] = set()
    for collection in collections:
        folder = root / "coll" / collection.slug
        for candidate in load_candidates(folder):
            if not is_video(candidate):
                continue
            key = (collection.slug, candidate.url)
            if key in seen:
                continue
            seen.add(key)
            rows.append(
                (
                    collection.slug,
                    collection.term or collection.slug,
                    candidate.record_naid,
                    candidate.series_naid,
                    candidate.record_title,
                    candidate.filename,
                    "" if candidate.object_size is None else str(candidate.object_size),
                    record_link(candidate.record_naid),
                    candidate.url,
                    "reference_only_video",
                )
            )
    index_path = root / "index.tsv"
    if index_path.is_file():
        with index_path.open("r", encoding="utf-8-sig", newline="") as stream:
            reader = csv.DictReader(stream, delimiter="\t")
            for row in reader:
                url = clean_text(row.get("url"))
                filename = clean_text(row.get("filename"))
                extension = Path(unquote(urlsplit(url).path or filename)).suffix.lower()
                if extension not in VIDEO_EXTENSIONS or not url:
                    continue
                key = ("indexed", url)
                if key in seen:
                    continue
                seen.add(key)
                rows.append(
                    (
                        "indexed",
                        "already indexed video",
                        "",
                        "",
                        "",
                        Path(filename).name or Path(unquote(urlsplit(url).path)).name,
                        "",
                        "",
                        url,
                        "reference_only_already_indexed",
                    )
                )
    rows.sort(key=lambda row: (row[0], row[5].lower(), row[8]))
    output = root / "video_references.tsv"
    with output.open("w", encoding="utf-8", newline="\n") as stream:
        stream.write("\t".join(header) + "\n")
        for row in rows:
            stream.write("\t".join(clean_text(value) for value in row) + "\n")
    if archive_root is not None:
        archive_output = archive_root / "VIDEO_REFERENCES.tsv"
        with archive_output.open("w", encoding="utf-8", newline="\n") as stream:
            stream.write("\t".join(header) + "\n")
            for row in rows:
                stream.write("\t".join(clean_text(value) for value in row) + "\n")
    return output, len(rows)


def run_project(args: argparse.Namespace) -> int:
    root = args.root
    collections = load_collections(args.collections)
    index_hashes, index_urls = load_index(root)
    client = NaraClient(args.api, args.retries, args.sleep)
    projection_rows: list[dict[str, Any]] = []
    global_seen_urls: set[str] = set()
    errors: list[tuple[str, str]] = []
    for collection in collections:
        folder = ensure_collection_state(root, collection)
        try:
            if collection.slug == "pbb_mopix":
                candidates, collection_errors = collect_precovered_mopix(root, collection)
            elif collection.method == "ancestor":
                candidates, collection_errors = collect_structural(
                    client, collection, collection.naid
                )
            else:
                candidates, collection_errors = collect_located(client, collection)
            candidates = unique_candidates(candidates)
            candidates = merge_candidates(load_candidates(folder), candidates)
            cache_candidates(folder, candidates)
            append_manifest_rows(root, folder, collection, candidates)
            urls = load_lines(folder / "urls.txt")
            for candidate in candidates:
                write_url_if_new(folder / "urls.txt", candidate.url, urls)
            for message in collection_errors:
                errors.append((collection.slug, message))
            row = project_collection(
                root,
                collection,
                candidates,
                index_hashes,
                index_urls,
                global_seen_urls,
            )
            projection_rows.append(row)
            print(
                f"{collection.slug}: requested={row['requested']} "
                f"projected_unique={row['projected_unique']} "
                f"known_deduped={row['projected_deduped']} "
                f"known_dup_pct={row['known_duplicate_pct']}% "
                f"flag={row['flag'] or '-'}"
            )
        except Exception as error:
            errors.append((collection.slug, str(error)))
            projection_rows.append(
                {
                    "slug": collection.slug,
                    "requested": 0,
                    "eligible": 0,
                    "projected_unique": 0,
                    "projected_deduped": 0,
                    "known_duplicate_pct": "0.00",
                    "unverified_content": 0,
                    "under_200k": 0,
                    "already_done": 0,
                    "estimated_unique_bytes": 0,
                    "estimated_requested_bytes": 0,
                    "flag": "ERROR",
                }
            )
            print(f"{collection.slug}: ERROR: {error}", file=sys.stderr)
    projection_path = root / "projection.tsv"
    with projection_path.open("w", encoding="utf-8", newline="\n") as stream:
        stream.write("\t".join(PROJECTION_HEADER) + "\n")
        for row in projection_rows:
            stream.write("\t".join(clean_text(row[key]) for key in PROJECTION_HEADER) + "\n")
    error_path = root / "projection-errors.log"
    with error_path.open("w", encoding="utf-8", newline="\n") as stream:
        for slug, message in errors:
            stream.write(f"{slug}\t{message}\n")
    total_unique = sum(int(row["projected_unique"]) for row in projection_rows)
    total_requested = sum(int(row["requested"]) for row in projection_rows)
    total_deduped = sum(int(row["projected_deduped"]) for row in projection_rows)
    total_bytes = sum(int(row["estimated_unique_bytes"]) for row in projection_rows)
    total_requested_bytes = sum(int(row["estimated_requested_bytes"]) for row in projection_rows)
    duplicate_pct = (total_deduped / total_requested * 100.0) if total_requested else 0.0
    print(
        f"TOTAL: requested={total_requested} projected_unique={total_unique} "
        f"known_deduped={total_deduped} known_dup_pct={duplicate_pct:.2f}% "
        f"estimated_unique={format_bytes(total_bytes)} "
        f"estimated_requested={format_bytes(total_requested_bytes)}"
    )
    print(f"Projection written to {projection_path}")
    if errors:
        print(f"{len(errors)} collection warnings/errors written to {error_path}", file=sys.stderr)
    print(
        "No media bytes were fetched. Remote candidates without an indexed URL "
        "remain content-unverified until the download/staging pass."
    )
    return 0


def download_one(
    root: Path,
    folder: Path,
    candidate: Candidate,
    index_hashes: set[str],
    index_urls: dict[str, str],
    retries: int,
    retry_sleep: float,
    archive_root: Path | None = None,
) -> tuple[str, int, str]:
    done_path = folder / "done.txt"
    done = load_done_names(done_path)
    if candidate.filename in done:
        return "already_done", 0, ""
    known_hash = index_urls.get(candidate.url)
    if known_hash and known_hash in index_hashes:
        with (folder / "dupes.log").open("a", encoding="utf-8", newline="\n") as log:
            log.write(
                f"{candidate.url}\t{candidate.filename}\t{known_hash}\t"
                "duplicate_of=indexed-url-no-refetch\n"
            )
        with done_path.open("a", encoding="utf-8", newline="\n") as done_stream:
            done_stream.write(f"{candidate.filename}\tDUP\n")
        return "deduped", 0, known_hash
    if candidate.object_size is not None and candidate.object_size < MIN_BYTES:
        return "under_200k", 0, "catalog objectFileSize below 200 KB"
    temp_dir = folder / ".tmp"
    temp_dir.mkdir(exist_ok=True)
    temp_path = temp_dir / f"{hashlib.sha1(candidate.url.encode()).hexdigest()}.part"
    last_error: Exception | None = None
    for attempt in range(1, retries + 1):
        try:
            request = Request(
                candidate.url,
                headers={
                    "Accept": "*/*",
                    "User-Agent": "nara-bulk-harvester/1.0",
                },
            )
            with urlopen(request, timeout=180) as response, temp_path.open("wb") as output:
                expected = response.headers.get("Content-Length")
                expected_bytes = int(expected) if expected and expected.isdigit() else None
                digest = hashlib.sha256()
                count = 0
                while True:
                    chunk = response.read(8 * 1024 * 1024)
                    if not chunk:
                        break
                    output.write(chunk)
                    digest.update(chunk)
                    count += len(chunk)
            if expected_bytes is not None and count != expected_bytes:
                raise HarvesterError(
                    f"content-length mismatch: expected {expected_bytes}, received {count}"
                )
            if count < MIN_BYTES:
                raise HarvesterError(f"received {count} bytes, below 200 KB")
            sha256 = digest.hexdigest()
            if sha256 in index_hashes:
                existing = index_urls.get(candidate.url, "")
                with (folder / "dupes.log").open("a", encoding="utf-8", newline="\n") as log:
                    log.write(
                        f"{candidate.url}\t{candidate.filename}\t{sha256}\t"
                        f"duplicate_of={existing or 'indexed-content'}\n"
                    )
                append_index(root, sha256, candidate.url, candidate.filename)
                with done_path.open("a", encoding="utf-8", newline="\n") as done_stream:
                    done_stream.write(f"{candidate.filename}\tDUP\n")
                index_hashes.add(sha256)
                index_urls[candidate.url] = sha256
                temp_path.unlink(missing_ok=True)
                return "deduped", count, sha256
            if archive_root is None:
                objects_dir = folder / "objects"
            else:
                objects_dir = archive_root / DEFAULT_ARCHIVE_DESTINATIONS.get(
                    candidate.slug,
                    Path("ORIGINAL_FILES/NARA") / candidate.slug,
                )
            objects_dir.mkdir(exist_ok=True)
            destination = objects_dir / candidate.filename
            if destination.exists():
                raise HarvesterError(f"refusing to overwrite {destination}")
            os.rename(temp_path, destination)
            index_name = (
                str(destination.relative_to(root))
                if destination.is_relative_to(root)
                else str(destination)
            )
            append_index(root, sha256, candidate.url, index_name)
            with done_path.open("a", encoding="utf-8", newline="\n") as done_stream:
                done_stream.write(f"{candidate.filename}\tOK\n")
            index_hashes.add(sha256)
            index_urls[candidate.url] = sha256
            return "downloaded", count, sha256
        except (HTTPError, URLError, TimeoutError, OSError, HarvesterError, ValueError) as error:
            last_error = error
            temp_path.unlink(missing_ok=True)
            if attempt < retries:
                time.sleep(retry_sleep)
    return "failed", 0, str(last_error)


def run_download(args: argparse.Namespace) -> int:
    if not args.confirm:
        raise HarvesterError(
            "download requires --confirm; run project first and review D:\\nara\\projection.tsv"
        )
    root = args.root
    collections = load_collections(args.collections)
    if args.slugs:
        requested_slugs = {
            value.strip() for value in args.slugs.split(",") if value.strip()
        }
        collections = [
            collection for collection in collections if collection.slug in requested_slugs
        ]
        if not collections:
            raise HarvesterError(f"none of --slugs matched {args.collections}")
    index_hashes, index_urls = load_index(root)
    total = {"downloaded": 0, "deduped": 0, "failed": 0, "bytes": 0}
    batch_bytes = 0
    batch_limit_reached = False
    for collection in collections:
        folder = ensure_collection_state(root, collection)
        free = disk_free_bytes(root)
        if free < 100 * 1024**3:
            message = f"aborted collection: only {format_bytes(free)} free; minimum is 100 GB"
            with (folder / "report.tsv").open("w", encoding="utf-8", newline="\n") as report:
                report.write("requested\tdownloaded\tdeduped\tfailed\tbytes\tstatus\n")
                report.write(f"0\t0\t0\t0\t0\t{message}\n")
            print(f"{collection.slug}: {message}", file=sys.stderr)
            continue
        candidates = load_candidates(folder)
        if not candidates:
            print(f"{collection.slug}: no cached candidates; run project first", file=sys.stderr)
            continue
        if args.eligible_only:
            candidates = [
                candidate
                for candidate in candidates
                if candidate.object_size is None or candidate.object_size >= MIN_BYTES
            ]
        if args.no_video:
            candidates = [candidate for candidate in candidates if not is_video(candidate)]
        projection_by_slug: dict[str, str] = {}
        projection_path = root / "projection.tsv"
        if projection_path.is_file():
            with projection_path.open("r", encoding="utf-8-sig", newline="") as stream:
                for row in csv.DictReader(stream, delimiter="\t"):
                    projection_by_slug[row.get("slug", "")] = row.get("projected_unique", "")
        try:
            projected_unique = int(projection_by_slug.get(collection.slug, ""))
        except ValueError:
            projected_unique = -1
        if 0 <= projected_unique < 5:
            message = "undigitized/already covered: projected unique count is below 5"
            with (folder / "report.tsv").open("w", encoding="utf-8", newline="\n") as report:
                report.write("requested\tdownloaded\tdeduped\tfailed\tbytes\tstatus\n")
                report.write(f"{len(candidates)}\t0\t0\t0\t0\t{message}\n")
            print(f"{collection.slug}: {message}")
            continue
        requested = len(candidates)
        downloaded = deduped = failed = bytes_written = 0
        for candidate in candidates:
            if (
                args.max_bytes is not None
                and batch_bytes + max(candidate.object_size or 0, 0) > args.max_bytes
            ):
                batch_limit_reached = True
                print(
                    f"{collection.slug}: stopping at --max-bytes "
                    f"{format_bytes(args.max_bytes)}"
                )
                break
            status, count, detail = download_one(
                root,
                folder,
                candidate,
                index_hashes,
                index_urls,
                args.retries,
                args.sleep,
                args.archive_root,
            )
            if status == "downloaded":
                downloaded += 1
                bytes_written += count
            elif status == "deduped":
                deduped += 1
            elif status == "failed":
                failed += 1
                with (folder / "dupes.log").open("a", encoding="utf-8", newline="\n") as log:
                    log.write(f"{candidate.url}\t{candidate.filename}\tFAILED\t{detail}\n")
            total[status] = total.get(status, 0) + 1
            total["bytes"] += count
            batch_bytes += count
        status = "verified" if failed == 0 else "incomplete"
        if batch_limit_reached:
            status = "batch_limit"
        with (folder / "report.tsv").open("w", encoding="utf-8", newline="\n") as report:
            report.write("requested\tdownloaded\tdeduped\tfailed\tbytes\tstatus\n")
            report.write(f"{requested}\t{downloaded}\t{deduped}\t{failed}\t{bytes_written}\t{status}\n")
        print(
            f"{collection.slug}: requested={requested} downloaded={downloaded} "
            f"deduped={deduped} failed={failed} bytes={bytes_written} status={status}"
        )
        if batch_limit_reached:
            break
    summary = root / "summary.tsv"
    with summary.open("w", encoding="utf-8", newline="\n") as stream:
        stream.write("downloaded\tdeduped\tfailed\tbytes\n")
        stream.write(
            f"{total.get('downloaded', 0)}\t{total.get('deduped', 0)}\t"
            f"{total.get('failed', 0)}\t{total.get('bytes', 0)}\n"
        )
    return 0


def run_references(args: argparse.Namespace) -> int:
    root = args.root
    collections = load_collections(args.collections)
    output, count = write_video_references(root, collections, args.archive_root)
    print(f"Wrote {count} reference-only video links to {output}")
    if args.archive_root is not None:
        print(f"Archive copy: {args.archive_root / 'VIDEO_REFERENCES.tsv'}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=DEFAULT_ROOT)
    parser.add_argument("--collections", type=Path)
    parser.add_argument("--api", default=DEFAULT_API)
    parser.add_argument("--retries", type=int, default=RETRY_COUNT)
    parser.add_argument("--sleep", type=float, default=RETRY_SLEEP)
    subparsers = parser.add_subparsers(dest="command", required=True)
    subparsers.add_parser("project")
    download = subparsers.add_parser("download")
    download.add_argument("--confirm", action="store_true")
    download.add_argument(
        "--slugs",
        help="comma-separated collection slugs to download; omit to process all",
    )
    download.add_argument(
        "--eligible-only",
        action="store_true",
        help="skip catalog objects already known to be below 200 KB",
    )
    download.add_argument(
        "--max-bytes",
        type=int,
        help="maximum bytes written in this batch",
    )
    download.add_argument(
        "--archive-root",
        type=Path,
        help="structured archive root for ORIGINAL_FILES destinations",
    )
    video = download.add_mutually_exclusive_group()
    video.add_argument(
        "--no-video",
        dest="no_video",
        action="store_true",
        default=True,
        help="never download video objects (default)",
    )
    video.add_argument(
        "--include-video",
        dest="no_video",
        action="store_false",
        help="override the safe default and permit video downloads",
    )
    references = subparsers.add_parser(
        "references",
        help="write reference-only links for cached video objects and indexed media",
    )
    references.add_argument(
        "--archive-root",
        type=Path,
        help="also write VIDEO_REFERENCES.tsv under the structured archive",
    )
    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    if args.collections is None:
        args.collections = args.root / "collections.tsv"
    try:
        if args.command == "project":
            return run_project(args)
        if args.command == "download":
            return run_download(args)
        if args.command == "references":
            return run_references(args)
        parser.error("unknown command")
    except (HarvesterError, OSError) as error:
        print(f"ERROR: {error}", file=sys.stderr)
        return 2
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
