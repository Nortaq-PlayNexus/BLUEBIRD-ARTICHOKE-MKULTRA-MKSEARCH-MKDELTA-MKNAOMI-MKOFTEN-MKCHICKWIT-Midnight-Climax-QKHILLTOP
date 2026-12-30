# Phase 2 audit bundle — primary-source acquisition (2026-12-30)

Branch: `research/primary-source-acquisition` (from `archive/consolidate-local-research` 47f0b1e). `main` untouched; Phase 1 commits preserved.

- `programme-coverage-matrix.tsv` — per-programme deposit counts (total 193 documents), Phase-2 claims, confidence notes.
- `transcript-verification-register.tsv` — all 18 transcripts: status, pages examined/matched, token recalls, OCR notes.
- `acquisition-failure-register.tsv` — not-deposited items with precise reasons (copyright clipping, FOIA logs assessed peripheral, garbled work folder, duplicate variants, DOC_0000151873 with no PDF).
- `provenance-addendum-phase2.tsv` / `programme-classification-addendum-phase2.tsv` — per-new-document URL, IA source flag, size-match note, rationale.
- `sha256-manifest-phase2.tsv` — new originals only (Phase 1 manifest in `_meta/consolidation-2026-12-30/` still governs the original 291 files).
- `master-inventory-addendum-phase2.tsv`, `timeline.md` (source-supported dates only).

Verification statuses: deposited originals are `hash-verified` (bytes hashed at acquisition; DOC_ files are IA Text PDF reproductions of scans — see provenance). Claims marked `supported` were checked against deposited PDF text layers with page references; they are not page-image proofreads. LFS note: new PDFs stored as regular blobs (account LFS budget exhausted in Phase 1).
