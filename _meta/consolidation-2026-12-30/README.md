# Consolidation audit — 2026-12-30 local archive upload

Branch: `archive/consolidate-local-research` (from `main` 65324fd). Originals in local
sources were absent (`D:\THE JUICE\source-originals\` empty); the 45 unique originals
below were re-acquired from the public URLs recorded in
`finding-aids/source-originals-manifest.tsv` and SHA-256-verified byte-for-byte
against that manifest before deposit. One pre-existing local hearing PDF version
was hashed and deposited additionally. Nothing was taken from generated prose:
derived reports and transcripts are labelled as such and are not registered as
originals in `registers/documents.csv`.

## Contents of this bundle

- `master-inventory.tsv` — every discovered candidate file (hash where computed): original location, format, size, SHA-256, destination, disposition.
- `sha256-manifest.tsv` — SHA-256 + size for every uploaded consolidation file (originals, transcripts, analysis, finding aids).
- `upload-manifest.tsv` — same files with document linkage and verification method.
- `provenance-register.tsv` — per-document source URLs, manifest vs retrieved hashes, retrieval date.
- `programme-classification-register.tsv` — per-document programme/category rationale and cross-references.
- `duplicate-register.tsv` — exact-hash duplicate groups and retained-locally variants.
- `excluded-register.tsv` — excluded files/folders with reasons (credentials never uploaded).
- `finding-aids/` — local research artefacts: source manifest, NARA hit indexes/title dumps, archive.org metadata harvest (`juice-meta/`, `juice-items/`), harvester scripts (`scripts/`).

## Counts (this bundle)

- Originals deposited: 46 documents (400711568 bytes); all bundle kinds together: 405311884 bytes (see sha256-manifest.tsv)
- Transcripts (canonical OCR per document): 18
- Analysis reports: 4
- Finding-aid files: 223

## Method and limits

- Verification status is `hash-verified` (byte identity vs local manifest / local file), not `page-verified`. No claim rows were created; see lead L019.
- Programme assignment follows document titles first, then the local manifest folder; deviations are recorded in the classification register. Single canonical copy per SHA-256; other programmes are cross-referenced, not duplicated.
- `feed-01` branch content (TodayInCIA metadata TSVs) was left untouched.
- TIFF originals are stored as regular Git blobs (each <20 MB, under GitHub's 100 MB file limit) because the account's Git LFS budget is exhausted; see final consolidation report. No LFS pointers are used in this branch.
- `sha256-manifest.tsv` / `upload-manifest.tsv` hash the committed (LF-normalised) blob bytes; `master-inventory.tsv` hashes describe the local source files as found on disk (CRLF working copies where applicable). Binary originals are identical under both.
- Large excluded corpora (UAP/Dulce/Tesla/Stargate trees, ~470 GB) were registered at folder level only; per-file hashing was not performed for rejected corpora.
