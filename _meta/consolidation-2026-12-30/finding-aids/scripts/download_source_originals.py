"""Download cited archival source artifacts, not OCR-only derivatives.

The CIA Reading Room currently redirects several document and attachment URLs
to the Reading Room home page.  For those records this script downloads the
PDF scan from the Internet Archive mirror of the CIA Reading Room item while
retaining the official CIA URLs in the manifest.  NARA TIFFs are downloaded
directly from NARA's media endpoint.
"""

from __future__ import annotations

import csv
import hashlib
import time
from pathlib import Path
from urllib.request import Request, urlopen


ROOT = Path(__file__).resolve().parent
OUT = ROOT / "source-originals"
MANIFEST = ROOT / "source-originals-manifest.tsv"
USER_AGENT = "Mozilla/5.0 archival research; source artifact preservation"


def cia_item(
    folder: str,
    identifier: str,
    title: str,
    official_record: str,
    official_attachment: str,
) -> dict[str, str]:
    attachment_note = (
        "CIA route retained because the current attachment endpoint redirects "
        "to /readingroom/."
        if official_attachment
        else (
            "Official CIA record route retained. No official attachment "
            "filename was independently reconstructed; the local PDF is an "
            "identified Internet Archive mirror artifact."
        )
    )
    return {
        "category": "CIA Reading Room PDF scan",
        "folder": folder,
        "filename": f"{identifier}.pdf",
        "title": title,
        "official_record_url": official_record,
        "official_attachment_url": official_attachment,
        "download_url": (
            f"https://archive.org/download/cia-readingroom-document-{identifier}/"
            f"{identifier}.pdf"
        ),
        "catalogue_url": "",
        "notes": (
            "PDF artifact downloaded from the Internet Archive mirror of the "
            "CIA Reading Room item; "
            f"{attachment_note}"
        ),
    }


def nara_tiff(
    folder: str,
    naid: str,
    object_id: str,
    filename: str,
    media_url: str,
) -> dict[str, str]:
    return {
        "category": "NARA original TIFF",
        "folder": folder,
        "filename": filename,
        "title": f"NAID {naid}, object {object_id}",
        "official_record_url": f"https://catalog.archives.gov/id/{object_id}",
        "official_attachment_url": media_url,
        "download_url": media_url,
        "catalogue_url": f"https://catalog.archives.gov/id/{naid}",
        "notes": (
            "Direct NARA media download. OCR JSON is retained separately and "
            "is not substituted for this image."
        ),
    }


SOURCES: list[dict[str, str]] = [
    cia_item(
        "cia/mknaomi",
        "00146162",
        "CIA ACTIVITIES AT FORT DETRICK, FREDERICK, MARYLAND",
        "https://www.cia.gov/readingroom/document/00146162",
        "",
    ),
    cia_item(
        "cia/mknaomi",
        "00146120",
        "DESTRUCTION OF RECORDS ON DRUGS AND TOXINS",
        "https://www.cia.gov/readingroom/document/00146120",
        "",
    ),
    cia_item(
        "cia/mknaomi",
        "00146143",
        "(ESTIMATED PUB DATE) DISCUSSIONS OF MKNAOMI WITH (DELETED)",
        "https://www.cia.gov/readingroom/document/00146143",
        "",
    ),
    cia_item(
        "cia/mknaomi",
        "00146172",
        "DISCUSSIONS WITH (DELETED) ON MKNAOMI",
        "https://www.cia.gov/readingroom/document/00146172",
        "",
    ),
    cia_item(
        "cia/mknaomi",
        "00146181",
        "DISCUSSION WITH (DELETED) ON MKNAOMI",
        "https://www.cia.gov/readingroom/document/00146181",
        "",
    ),
    cia_item(
        "cia/mkdelta",
        "00146164",
        "MKULTRA/MKDELTA",
        "https://www.cia.gov/readingroom/document/00146164",
        "https://www.cia.gov/readingroom/docs/MKULTRA-MKDELTA%5B12885159%5D.pdf",
    ),
    cia_item(
        "cia/mkdelta",
        "06767515",
        "REPORT OF INSPECTION OF MKULTRA",
        "https://www.cia.gov/readingroom/document/06767515",
        "https://www.cia.gov/readingroom/docs/REPORT%20OF%20INSPECTION%20OF%20M%5B15603475%5D.pdf",
    ),
    cia_item(
        "cia/mkdelta",
        "01434878",
        "CIA R&D AND TESTING OF BEHAVIORAL DRUGS",
        "https://www.cia.gov/readingroom/document/01434878",
        "https://www.cia.gov/readingroom/docs/cia%20r%26d%20and%20testing%20of%20be%5B15132315%5D.pdf",
    ),
    cia_item(
        "cia/mkdelta",
        "00146202",
        "OVERSEAS TESTING AND APPLICATION OF BEHAVIORAL DRUGS WITHOUT ATTACHMENT",
        "https://www.cia.gov/readingroom/document/00146202",
        "https://www.cia.gov/readingroom/docs/OVERSEAS%20TESTING%20AND%20APPL%5B12884614%5D.pdf",
    ),
    cia_item(
        "cia/mkdelta",
        "00146152",
        "(UNTITLED) RE BRIEF DESCRIPTION OF MKDELTA",
        "https://www.cia.gov/readingroom/document/00146152",
        "https://www.cia.gov/readingroom/docs/%28UNTITLED%29%20RE%20%20BRIEF%20DESCRIPTION%20OF%20MKDELTA%5B12884548%5D.pdf",
    ),
    cia_item(
        "cia/mkdelta",
        "00146197",
        "(ESTIMATED PUB DATE) SUMMARY OF INSPECTOR GENERAL REPORT OF INSPECTION OF MKULTRA",
        "https://www.cia.gov/readingroom/document/00146197",
        "https://www.cia.gov/readingroom/docs/%28ESTIMATED%20PUB%20DATE%29%20SUMMARY%20OF%20INSPECTOR%20GENERAL%20REPORT%20OF%20INSPECTION%20OF%20MKULTRA%5B12888376%5D.pdf",
    ),
    cia_item(
        "cia/hearing",
        "00163357",
        "PROJECT MKULTRA, THE CIA'S PROGRAM OF RESEARCH IN BEHAVIORAL MODIFICATION",
        "https://www.cia.gov/readingroom/document/00163357",
        "https://www.cia.gov/readingroom/docs/PROJECT%20MKULTRA%2C%20THE%20CIA%27S%20PROGRAM%20OF%20RESEARCH%20IN%20BEHAVIORAL%20MODIFICATION%5B15545700%5D.pdf",
    ),
    cia_item(
        "cia/bluebird-artichoke",
        "01434879",
        "PROJECT BLUEBIRD/ARTICHOKE",
        "https://www.cia.gov/readingroom/document/01434879",
        "https://www.cia.gov/readingroom/docs/project%20bluebirdartichoke%5B15132379%5D.pdf",
    ),
    cia_item(
        "cia/bluebird-artichoke",
        "00146151",
        "PROJECT ARTICHOKE",
        "https://www.cia.gov/readingroom/document/00146151",
        "https://www.cia.gov/readingroom/docs/PROJECT%20ARTICHOKE%5B12888369%5D.pdf",
    ),
    cia_item(
        "cia/bluebird-artichoke",
        "00149463",
        "ARTICHOKE - SPECIAL COMMENTS - WHEN TO USE ARTICHOKE TECHNIQUES; FACILITIES REQUIREMENTS",
        "https://www.cia.gov/readingroom/document/00149463",
        "https://www.cia.gov/readingroom/docs/ARTICHOKE%20-%20SPECIAL%20COMME%5B12884997%5D.pdf",
    ),
    cia_item(
        "cia/bluebird-artichoke",
        "00144765",
        "REPORT OF TRIP TO MINNEAPOLIS, MINNESOTA, AND DETROIT, MICHIGAN, FOR ARTICHOKE PURPOSES",
        "https://www.cia.gov/readingroom/document/00144765",
        "https://www.cia.gov/readingroom/docs/REPORT%20OF%20TRIP%20TO%20MINNEAP%5B12885422%5D.pdf",
    ),
    cia_item(
        "cia/bluebird-artichoke",
        "00149617",
        "BLUEBIRD - ARTICHOKE, PROPOSED RESEARCH, WITH COVERING MEMO",
        "https://www.cia.gov/readingroom/document/00149617",
        "https://www.cia.gov/readingroom/docs/BLUEBIRD%20-%20ARTICHOKE%2C%20PROPOSED%20RESEARCH%5B12885183%5D.pdf",
    ),
    cia_item(
        "cia/bluebird-artichoke",
        "00149524",
        "MEETING ON PROJECT BLUEBIRD HELD 9 MAY 1951 AT 1600 HOURS",
        "https://www.cia.gov/readingroom/document/00149524",
        "https://www.cia.gov/readingroom/docs/MEETING%20ON%20PROJECT%20BLUEBIRD%5B12885069%5D.pdf",
    ),
    cia_item(
        "cia/bluebird-artichoke",
        "00148333",
        "(UNTITLED) RE CIA INTEREST IN PROJECT BLUEBIRD",
        "https://www.cia.gov/readingroom/document/00148333",
        "https://www.cia.gov/readingroom/docs/%28UNTITLED%29%20RE%20CIA%20INTEREST%20IN%20PROJECT%20BLUEBIRD%5B12885279%5D.pdf",
    ),
    {
        "category": "CIA Reading Room PDF scan",
        "folder": "cia/bluebird-artichoke",
        "filename": "CIA-RDP83-01042R000800010003-1.pdf",
        "title": "PROJECT BLUEBIRD",
        "official_record_url": "https://www.cia.gov/readingroom/document/cia-rdp83-01042r000800010003-1",
        "official_attachment_url": "https://www.cia.gov/readingroom/docs/CIA-RDP83-01042R000800010003-1.pdf",
        "download_url": "https://archive.org/download/CIA-RDP83-01042R000800010003-1/CIA-RDP83-01042R000800010003-1.pdf",
        "catalogue_url": "",
        "notes": (
            "PDF artifact downloaded from the Internet Archive mirror of the "
            "CIA Reading Room item; CIA route retained because the current "
            "attachment endpoint redirects to /readingroom/."
        ),
    },
    {
        "category": "CIA Reading Room PDF scan",
        "folder": "cia/bluebird-artichoke",
        "filename": "CIA-RDP81-00261R000300050005-3.pdf",
        "title": "DESCRIPTION OF NEWLY DISCOVERED PROJECT ARTICHOKE/BLUEBIRD MATERIALS",
        "official_record_url": "https://www.cia.gov/readingroom/document/cia-rdp81-00261r000300050005-3",
        "official_attachment_url": "https://www.cia.gov/readingroom/docs/CIA-RDP81-00261R000300050005-3.pdf",
        "download_url": "https://archive.org/download/CIA-RDP81-00261R000300050005-3/CIA-RDP81-00261R000300050005-3.pdf",
        "catalogue_url": "",
        "notes": (
            "PDF artifact downloaded from the Internet Archive mirror of the "
            "CIA Reading Room item; CIA route retained because the current "
            "attachment endpoint redirects to /readingroom/."
        ),
    },
    {
        "category": "Department of Defense PDF scan",
        "folder": "dod",
        "filename": "02-A-0846_Experimentation_Programs.pdf",
        "title": "Experimentation Programs Conducted by the Department of Defense That Had CIA Sponsorship or Participation",
        "official_record_url": "",
        "official_attachment_url": "https://www.esd.whs.mil/Portals/54/Documents/FOID/Reading%20Room/NCB/02-A-0846_RELEASE.pdf",
        "download_url": "https://everydayconcerned.net/wp-content/uploads/2024/01/02-A-0846_Experimentation_Programs.pdf",
        "catalogue_url": "",
        "notes": (
            "PDF artifact downloaded from a public mirror because the current "
            "DoD endpoint returned HTTP 403. The official DoD URL is retained "
            "for provenance; use the PDF image, not a text extraction."
        ),
    },
]


SOURCES.extend(
    [
        nara_tiff(
            "nara/mkdelta",
            "609243321",
            "609243428",
            "F3_472752610-058-03_0107.tif",
            "https://catalog.archives.gov/medialz/dc-metro/rg-046/472752610/472752610-058-03/472752610-058-03_0107.tif",
        ),
        nara_tiff(
            "nara/mkdelta",
            "609243523",
            "609243736",
            "F4_472752610-058-04_0213.tif",
            "https://catalog.archives.gov/medialz/dc-metro/rg-046/472752610/472752610-058-04/472752610-058-04_0213.tif",
        ),
        nara_tiff(
            "nara/mkdelta",
            "609243959",
            "609244116",
            "F6_472752610-058-06_0157.tif",
            "https://catalog.archives.gov/medialz/dc-metro/rg-046/472752610/472752610-058-06/472752610-058-06_0157.tif",
        ),
        nara_tiff(
            "nara/mkdelta",
            "609243959",
            "609244118",
            "F6_472752610-058-06_0159.tif",
            "https://catalog.archives.gov/medialz/dc-metro/rg-046/472752610/472752610-058-06/472752610-058-06_0159.tif",
        ),
        nara_tiff(
            "nara/mkdelta",
            "609243959",
            "609244122",
            "F6_472752610-058-06_0163.tif",
            "https://catalog.archives.gov/medialz/dc-metro/rg-046/472752610/472752610-058-06/472752610-058-06_0163.tif",
        ),
        nara_tiff(
            "nara/mkdelta",
            "609243959",
            "609244124",
            "F6_472752610-058-06_0165.tif",
            "https://catalog.archives.gov/medialz/dc-metro/rg-046/472752610/472752610-058-06/472752610-058-06_0165.tif",
        ),
        nara_tiff(
            "nara/mkdelta",
            "609243959",
            "609244128",
            "F6_472752610-058-06_0169.tif",
            "https://catalog.archives.gov/medialz/dc-metro/rg-046/472752610/472752610-058-06/472752610-058-06_0169.tif",
        ),
        nara_tiff(
            "nara/mkdelta",
            "609243959",
            "609244130",
            "F6_472752610-058-06_0171.tif",
            "https://catalog.archives.gov/medialz/dc-metro/rg-046/472752610/472752610-058-06/472752610-058-06_0171.tif",
        ),
        nara_tiff(
            "nara/mkdelta",
            "609243959",
            "609244132",
            "F6_472752610-058-06_0173.tif",
            "https://catalog.archives.gov/medialz/dc-metro/rg-046/472752610/472752610-058-06/472752610-058-06_0173.tif",
        ),
        nara_tiff(
            "nara/mkdelta",
            "609243959",
            "609244138",
            "F6_472752610-058-06_0179.tif",
            "https://catalog.archives.gov/medialz/dc-metro/rg-046/472752610/472752610-058-06/472752610-058-06_0179.tif",
        ),
        nara_tiff(
            "nara/mkdelta",
            "609243959",
            "609244258",
            "F6_472752610-058-06_0299.tif",
            "https://catalog.archives.gov/medialz/dc-metro/rg-046/472752610/472752610-058-06/472752610-058-06_0299.tif",
        ),
        nara_tiff(
            "nara/mkdelta",
            "669706668",
            "669706819",
            "ARRB_338449-001-003-0151.tif",
            "https://catalog.archives.gov/medialz/dc-metro/rg-541/645744/338449-001-003/338449-001-003-0151.tif",
        ),
        nara_tiff(
            "nara/bluebird-artichoke",
            "609243321",
            "609243388",
            "F3_472752610-058-03_0067.tif",
            "https://catalog.archives.gov/medialz/dc-metro/rg-046/472752610/472752610-058-03/472752610-058-03_0067.tif",
        ),
        nara_tiff(
            "nara/bluebird-artichoke",
            "609243321",
            "609243394",
            "F3_472752610-058-03_0073.tif",
            "https://catalog.archives.gov/medialz/dc-metro/rg-046/472752610/472752610-058-03/472752610-058-03_0073.tif",
        ),
        nara_tiff(
            "nara/bluebird-artichoke",
            "609243321",
            "609243396",
            "F3_472752610-058-03_0075.tif",
            "https://catalog.archives.gov/medialz/dc-metro/rg-046/472752610/472752610-058-03/472752610-058-03_0075.tif",
        ),
        nara_tiff(
            "nara/bluebird-artichoke",
            "609243321",
            "609243442",
            "F3_472752610-058-03_0121.tif",
            "https://catalog.archives.gov/medialz/dc-metro/rg-046/472752610/472752610-058-03/472752610-058-03_0121.tif",
        ),
        nara_tiff(
            "nara/bluebird-artichoke",
            "609243321",
            "609243476",
            "F3_472752610-058-03_0155.tif",
            "https://catalog.archives.gov/medialz/dc-metro/rg-046/472752610/472752610-058-03/472752610-058-03_0155.tif",
        ),
    ]
)

SOURCES.extend(
    [
        nara_tiff(
            "nara/mknaomi",
            "609243321",
            "609243476",
            "F3_472752610-058-03_0155.tif",
            "https://catalog.archives.gov/medialz/dc-metro/rg-046/472752610/472752610-058-03/472752610-058-03_0155.tif",
        ),
        nara_tiff(
            "nara/mknaomi",
            "609243321",
            "609243480",
            "F3_472752610-058-03_0159.tif",
            "https://catalog.archives.gov/medialz/dc-metro/rg-046/472752610/472752610-058-03/472752610-058-03_0159.tif",
        ),
        nara_tiff(
            "nara/mknaomi",
            "609243959",
            "609244060",
            "F6_472752610-058-06_0101.tif",
            "https://catalog.archives.gov/medialz/dc-metro/rg-046/472752610/472752610-058-06/472752610-058-06_0101.tif",
        ),
        nara_tiff(
            "nara/mknaomi",
            "609243959",
            "609244062",
            "F6_472752610-058-06_0103.tif",
            "https://catalog.archives.gov/medialz/dc-metro/rg-046/472752610/472752610-058-06/472752610-058-06_0103.tif",
        ),
        nara_tiff(
            "nara/mknaomi",
            "609243959",
            "609244064",
            "F6_472752610-058-06_0105.tif",
            "https://catalog.archives.gov/medialz/dc-metro/rg-046/472752610/472752610-058-06/472752610-058-06_0105.tif",
        ),
        nara_tiff(
            "nara/mknaomi",
            "609243959",
            "609244098",
            "F6_472752610-058-06_0139.tif",
            "https://catalog.archives.gov/medialz/dc-metro/rg-046/472752610/472752610-058-06/472752610-058-06_0139.tif",
        ),
        nara_tiff(
            "nara/mknaomi",
            "669706668",
            "669706827",
            "ARRB_338449-001-003-0159.tif",
            "https://catalog.archives.gov/medialz/dc-metro/rg-541/645744/338449-001-003/338449-001-003-0159.tif",
        ),
    ]
)


def download(source: dict[str, str]) -> dict[str, str]:
    destination = OUT / source["folder"] / source["filename"]
    destination.parent.mkdir(parents=True, exist_ok=True)
    status = "downloaded"
    content_type = ""
    content_length = ""
    magic = ""
    error = ""

    try:
        if destination.exists() and destination.stat().st_size > 0:
            status = "already-present"
        else:
            request = Request(source["download_url"], headers={"User-Agent": USER_AGENT})
            with urlopen(request, timeout=180) as response, destination.open("wb") as handle:
                content_type = response.headers.get("Content-Type", "")
                content_length = response.headers.get("Content-Length", "")
                first = b""
                while True:
                    chunk = response.read(1024 * 1024)
                    if not chunk:
                        break
                    if not first:
                        first = chunk[:16]
                    handle.write(chunk)
                magic = first.hex(" ")
    except Exception as exc:  # retain the failed source in the manifest
        status = "error"
        error = f"{type(exc).__name__}: {exc}"
        if destination.exists() and destination.stat().st_size == 0:
            destination.unlink()

    if destination.exists():
        data = destination.read_bytes()
        digest = hashlib.sha256(data).hexdigest()
        size = str(len(data))
        if not magic:
            magic = data[:16].hex(" ")
    else:
        digest = ""
        size = ""

    return {
        **source,
        "local_path": str(destination.relative_to(ROOT)) if destination.exists() else "",
        "status": status,
        "content_type": content_type,
        "content_length_header": content_length,
        "bytes": size,
        "sha256": digest,
        "magic": magic,
        "error": error,
    }


def main() -> None:
    results = []
    for number, source in enumerate(SOURCES, 1):
        print(f"[{number}/{len(SOURCES)}] {source['title']}")
        result = download(source)
        print(f"  {result['status']} {result['bytes']} bytes {result['sha256'][:16]}")
        results.append(result)
        time.sleep(0.2)

    fields = [
        "category",
        "folder",
        "filename",
        "title",
        "official_record_url",
        "official_attachment_url",
        "download_url",
        "catalogue_url",
        "local_path",
        "status",
        "content_type",
        "content_length_header",
        "bytes",
        "sha256",
        "magic",
        "notes",
        "error",
    ]
    with MANIFEST.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, delimiter="\t", lineterminator="\n")
        writer.writeheader()
        writer.writerows({key: row.get(key, "") for key in fields} for row in results)

    errors = [row for row in results if row["status"] == "error"]
    print(f"Manifest: {MANIFEST}")
    print(f"Artifacts present: {len(results) - len(errors)}/{len(results)}")
    if errors:
        print("Errors:")
        for row in errors:
            print(f"  {row['title']}: {row['error']}")


if __name__ == "__main__":
    main()
