"""Validate six register headers, IDs, deposited document hashes and manifests.
Run from a checkout with originals present (hydrate LFS if used).
"""
import csv
import hashlib
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HEADERS = {"sources":"source_id,publisher,title,url,source_type,programme_scope,status,verified","documents":"document_id,programme,title,agency,original_date,release_date,archive_id,source_url,local_path,sha256,page_count,rights,verification_status,source_id,category,redaction_state,retrieved_at,retrieved_by","claims":"claim_id,programme,claim,document_id,page,evidence_type,confidence,review_status","relationships":"relationship_id,entity_a,entity_b,relationship,date,document_id,page,verification_status","leads":"lead_id,programme,question,source_ids,status","discoverability":"audit_id,document_id,query,search_provider,tested_at,found,rank,ocr_status,index_directive,comparison_group,notes,source_id,lead_id"}
def read(path, header):
    with path.open(encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        assert reader.fieldnames == header.split(","), f"Header mismatch: {path}"
        rows = list(reader)
    assert all(None not in row and None not in row.values() for row in rows), f"Malformed row: {path}"
    return rows
registers = {k: read(ROOT / "registers" / (k + ".csv"), v) for k, v in HEADERS.items()}
idfields = dict(sources="source_id", documents="document_id", claims="claim_id",
                relationships="relationship_id", leads="lead_id", discoverability="audit_id")
ids = {}
for k, rows in registers.items():
    values = [row[idfields[k]] for row in rows]
    assert all(values) and len(values) == len(set(values)), f"Blank/duplicate ID: {k}"
    ids[k] = set(values)
assert all(r["verified"] in {"Y", "N"} for r in registers["sources"])
vocab = read(ROOT / "_meta/vocab.csv", "dimension,value,label")
allowed = {}
for row in vocab:
    allowed.setdefault(row["dimension"], set()).add(row["value"])
seen = set()
for row in registers["documents"]:
    assert re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,63}", row["retrieved_by"]), "Use a public handle only"
    digest = row["sha256"]
    assert re.fullmatch(r"[0-9a-f]{64}", digest), row["document_id"]
    assert digest not in seen, f"Duplicate original: {digest}"
    seen.add(digest)
    assert row["source_id"] in ids["sources"], row
    for field in ("programme", "category", "redaction_state"):
        assert row[field] in allowed[field], row
    assert row["verification_status"] in allowed["document_status"], row
    p = (ROOT / row["local_path"]).resolve()
    assert p.is_relative_to(ROOT / "programmes" / row["programme"] / "raw") and p.is_file(), row
    with p.open("rb") as f:
        assert hashlib.file_digest(f, "sha256").hexdigest() == digest, f"Hash mismatch: {p}"
for row in registers["claims"] + registers["relationships"]:
    assert row["document_id"] in ids["documents"] and row["page"], row
for row in registers["leads"]:
    assert row["programme"] in allowed["programme"] | {"cross-programme"}, row
    assert row["status"] in allowed["lead_status"] and set(row["source_ids"].split()) <= ids["sources"], row
for row in registers["discoverability"]:
    refs = [(row["document_id"], "documents"), (row["source_id"], "sources"), (row["lead_id"], "leads")]
    assert any(ref for ref, _ in refs) and all(not ref or ref in ids[k] for ref, k in refs), row
    assert row["found"] in allowed["found"], row
for slug in allowed["programme"]:
    rows = read(ROOT / "programmes" / slug / "manifest.csv", HEADERS["documents"])
    assert rows == [r for r in registers["documents"] if r["programme"] == slug], f"Manifest mismatch: {slug}"
print("PASS: register headers, IDs, document hashes, and programme manifests")
