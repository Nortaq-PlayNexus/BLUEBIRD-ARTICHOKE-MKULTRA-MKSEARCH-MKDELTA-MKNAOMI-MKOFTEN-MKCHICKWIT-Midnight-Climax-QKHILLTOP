"""Batch 03 corrected gate: optional existing local metadata checkout only, without network or PDFs.
Do not clone in the sandbox; use another agent's supplied TSV feed.

Run with Python 3.10+: python tools/scan_todayincia.py PATH_TO_PINNED_CLONE
Outputs are staged in working/batch03-full for review, never auto-pushed.
"""
import argparse
import csv
import json
import re
import subprocess
from collections import Counter
from datetime import date
from pathlib import Path

SHA = "eb1ce44031a35d2a640b067abe7784c211903d93"
REPO = "https://github.com/MuckRock/TodayInCIA"
GATE = re.compile(r"^cia-rdp[0-9]{2}[-a-z]?[0-9]{5}[ra][0-9]{12}-[0-9]$", re.IGNORECASE)
EXTRACT = re.compile(r"\bCIA-RDP[A-Z0-9-]+[AR]\d{9,}-\d\b", re.I)
YEAR = re.compile(r"OTD in (\d{4}):", re.I)
WINDOWS = [
    ("01-bluebird", 1950, 1951), ("02-artichoke", 1951, 1952),
    ("03-mkultra", 1953, 1964), ("04-mksearch", 1964, 1973),
    ("05-mkdelta", 1960, 1969), ("06-mknaomi", 1960, 1969),
    ("07-mkoften", 1960, 1969), ("08-mkchickwit", 1960, 1969),
    ("09-midnight-climax", 1955, 1965), ("10-qkhilltop", 1954, 1957),
]

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("clone", type=Path)
    ap.add_argument("--out", type=Path, default=Path("working/batch02-full"))
    args = ap.parse_args()
    def git(*argv):
        return subprocess.check_output(["git", "-C", str(args.clone), *argv])
    if git("rev-parse", "HEAD").decode().strip() != SHA:
        raise SystemExit("Checkout HEAD does not match pinned commit.")
    tree = {}
    for entry in git("ls-tree", "-r", "-t", "-z", SHA).split(b"\0"):
        if not entry:
            continue
        meta, path = entry.split(b"\t", 1)
        tree[path.decode("utf-8")] = meta.decode("ascii").split()[1]
    paths = sorted(p for p, kind in tree.items()
                   if kind == "blob" and re.fullmatch(r"csv/\d{2}-\d{2}\.csv", p))
    if len(paths) != 366:
        raise SystemExit(f"Expected 366 CSV blobs, got {len(paths)}")
    records = {}
    for p in paths:
        # Read Git object bytes, not potentially modified working-tree files.
        raw = git("show", f"{SHA}:{p}").decode("utf-8", errors="strict")
        month, day = map(int, Path(p).stem.split("-"))
        for line in raw.splitlines():
            y = YEAR.search(line)
            d = None
            if y:
                try:
                    d = date(int(y.group(1)), month, day).isoformat()
                except ValueError:
                    pass
            for m in EXTRACT.finditer(line):
                rid = m.group(0)
                key = rid.upper()
                rec = records.setdefault(key, {"id": rid, "path": p, "dates": set()})
                if not GATE.fullmatch(rec["id"]) and GATE.fullmatch(rid):
                    rec["id"], rec["path"] = rid, p
                if d:
                    rec["dates"].add(d)
        print(f"read {p}", flush=True)
    args.out.mkdir(parents=True, exist_ok=True)
    counts, decades, window_counts = Counter(), Counter(), Counter()
    dates = []
    ambiguous = candidate_count = distinct_in_windows = promoted = normalized = 0
    with (
        (args.out / "candidates.csv").open("w", newline="", encoding="utf-8") as cf,
        (args.out / "record_ids.csv").open("w", newline="", encoding="utf-8") as rf,
        (args.out / "trust_sample.csv").open("w", newline="", encoding="utf-8") as tf,
    ):
        cw, rw, tw = [csv.writer(f, lineterminator="\n") for f in (cf, rf, tf)]
        cw.writerow(["record_id", "record_id_norm", "doc_date", "source_file", "windows[]", "window_count", "provenance", "gate_result", "confidence"])
        rw.writerow(["record_id", "record_id_norm", "repo_url", "commit_sha", "programme_claimed", "confidence"])
        tw.writerow(["repo_url", "record_id", "source_path", "test_url", "result", "notes", "record_id_norm"])
        for key in sorted(records):
            rec = records[key]
            rid, p = rec["id"], rec["path"]
            a = bool(GATE.fullmatch(key))
            b, c = p in tree, tree.get(p) == "blob"
            result = "fail-format" if not a else "fail-path" if not (b and c) else "pass"
            counts[result] += 1
            normalized += bool(GATE.fullmatch(rid.upper()))
            flag = lambda x: "pass" if x else "fail"
            tw.writerow([REPO, rid, p, REPO + "/tree/" + SHA, result,
                         f"batch03-gate;A={flag(a)};B={flag(b)};C={flag(c)}", key])
            if len(rec["dates"]) != 1:
                ambiguous += 1
                continue
            d = next(iter(rec["dates"]))
            y = int(d[:4])
            dates.append(d)
            decades[y // 10 * 10] += 1
            matched = [slug for slug, lo, hi in WINDOWS if lo <= y <= hi]
            distinct_in_windows += bool(matched)
            for slug in matched:
                window_counts[slug] += 1
            if matched:
                joined = ";".join(matched)
                cw.writerow([rid, key, d, p, joined, len(matched),
                             "muckrock-local", result, "unverified"])
                candidate_count += 1
                if result == "pass":
                    rw.writerow([rid, key, REPO, SHA, joined, "unverified"])
                    promoted += 1
    summary = {
        "scope": "full pinned CSV tree", "pinned_commit": SHA,
        "csvs_read": len(paths), "distinct_ids": len(records),
        "source_date_min": min(dates, default=None),
        "source_date_max": max(dates, default=None),
        "unknown_or_conflicting_dates": ambiguous,
        "ids_by_decade": dict(sorted(decades.items())),
        "distinct_ids_in_windows": distinct_in_windows,
        "candidate_rows": candidate_count,
        "window_counts": {slug: window_counts[slug] for slug, _, _ in WINDOWS},
        "literal_gate": {k: counts[k] for k in ("pass", "fail-format", "fail-path")},
        "case_normalized_diagnostic": normalized, "passing_candidate_rows": promoted,
        "date_basis": "OTD year + filename month/day; source metadata, unverified",
        "candidate_rule": "one row per normalized ID; overlapping date windows are not programme evidence",
        "window_assignments": sum(window_counts.values()),
        "output_sizes": {p.name: p.stat().st_size for p in args.out.glob("*.csv")},
    }
    (args.out / "summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(summary, indent=2))
    if any(n >= 100_000_000 for n in summary["output_sizes"].values()):
        print("Large CSV: review storage limits before committing. No push attempted.")

if __name__ == "__main__":
    main()
