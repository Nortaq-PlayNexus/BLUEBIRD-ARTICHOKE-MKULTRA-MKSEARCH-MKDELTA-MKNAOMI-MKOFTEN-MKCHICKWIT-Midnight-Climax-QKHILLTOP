# Append-only session log

Use dated entries with base commit, scope, actual changes, evidence acquisitions, validation, blockers and next action. Correct errors in new entries or explicit correction notes; do not silently erase history.

## 2026-12-06 | Archive initialisation

- Initial README commit: `3dfb2714b8ddd910232b4dc3ef198a64eb86fe5e`.
- Full skeleton commit: `a867b28b290e2c1661393b562280b9107823a71c`.
- Verified 181 tracked files, ten programme directories, 160 evidence folders; eleven seed source links, ten initial open leads.
- Acquired originals: none. Sources are leads, not authenticated document deposits.

## 2026-12-06 | Persistent memory initialisation

- Inspected baseline tree and README, source, document and lead registers.
- Added AGENTS.md, PROJECT_MEMORY.md, memory/HANDOVER.md, memory/SESSION_LOG.md, memory/BASELINE_INVENTORY.tsv and memory/README.md; linked memory from root README.
- No research evidence added in this change. Next action: verify S06 and S01–S02.
- Base commit: `a867b28b290e2c1661393b562280b9107823a71c`. The commit containing this entry is discoverable through Git history; no self-referential commit hash is required.

## 2026-12-06 | ZERODAY structure audit

- Base: 377fcbaae08cec39a9dc96f0dc0d0b180064c37d. Verified 187 tracked files and 160 tracked category READMEs; no evidence originals.
- Replaced placeholder programme paths with numbered lowercase folders; manifests and controlled vocabulary now define the structure. Added six schemas, chain-of-custody contract, licence, disclaimer, attributes and checkout validator. Root memory and navigation updated.
- All 11 source leads retained; S06 indexed page text accessible but PDF bytes and page image not acquired. Added three bounded discoverability observations and L011 for unverified prefix relevance. Zero authenticated documents; no claim or relationship rows promoted.
- Old placeholder paths preserved in Git history; no evidence bytes removed. Local download failed at DNS resolution; direct web PDF redirected. No local CLI auth or validator execution claimed. Next task: obtain original S06 and verify page 2.

## 2026-12-06 | BLUEBIRD Step 1

- Base 8d7e46459a20e42608643d8422f2e398267f0c3c. Official advanced-search redirected; legacy query inaccessible. Exact prefix external searches produced zero confirmed relevant hits; one unverified full ID CIA-RDP80-01794R000100230024-0 from a 2019 discussion, linked PDF inaccessible. No official hit count, no confirmed 404, no original bytes.
- Added date-precision fetchlog and A004–A007; updated BLUEBIRD README, memory and handover. Added retrieved_by handle column to empty document register and all ten empty manifests, schema v2 and validator. No evidence acquired; validator not executed. Next: OPCHRON finding aid or verified anchors, no sibling walk or ARTICHOKE transition yet.

## 2026-12-06 | Citation-led pivot / Step 1

- Base 26f5652a1c809a81a8648469498bad7bec6d62d9. Confirmed official GovInfo package CHRG-95shrg96408O and hearing date; corrected second hearing to September 1977 via library bibliographic records and CIA v. Sims citation. No second GovInfo package identified.
- Added S12–S15, L012–L014, A008–A011; closed L011 as retired method, not disproved record. Updated fetchlog and memory. Source catalogue verification recorded separately from full-document verification.
- No downloads or hashes: local curl DNS resolution failed and mediated PDF retrieval inaccessible. No documents/claims/relationships rows created. Next task: acquire original bytes via a network-capable environment.

## 2026-12-06 | CIA-only GitHub discovery batch 1

- Base 28f4e37654b93f600e7a767c43c61f1430aaccd4. 10 candidates screened; bounded tree and metadata-file inspection, not a full corpus enumeration. No PDF/image bytes downloaded. 15 candidate IDs; 0 NAIDs. Trust checks: all unresolved (tool inaccessible or homepage redirect); no definitive dead links. GitHub repository metadata, IDs and trust paths recorded separately from original-document manifest. Scope remains the ten CIA programmes only. Existing registers appended in place where compatible; no originals or findings promoted.

## 2026-12-06 | Batch 02 offline gate checkpoint

- Base 057ddab5352c59f933cff98869371d95b49e95eb. Rechecked 30 prior rows against eight pinned trees (one tree per non-skipped repository); 12 pass, 18 fail-format, 0 fail-path. All paths exist as committed blobs. Appended all results and 30 historical access observations without altering earlier rows. Extracted one CIACR transcript filename ID; unassigned because no programme evidence. Parent API retry 404; lead L016.
- Local git remote DNS resolution failed; gh not installed. TodayInCIA pinned tree has 366 daily CSVs and 3 non-CSV files. No CIA requests or PDF downloads. Next: process bounded metadata subset and record coverage accurately.

## Batch 02 bounded TodayInCIA scan

10/366 daily CSVs read from the pinned commit (18361 distinct identifiers; 11944 in at least one requested date window; 39216 candidate-window rows). All 18361 fail the literal case-sensitive RDP format test, although all match after uppercasing; this is a diagnostic, not permission to alter source spelling. All selected source paths exist as committed blobs. Candidate rows and all 18361 gate results are recorded. No new MuckRock IDs promoted into record_ids.csv. Source OTD dates are metadata, not independently confirmed document dates or evidence of programme relevance. Full corpus scan incomplete: local DNS blocked, gh unavailable, larger mediated batch timed out. No document bytes acquired. See _meta/batch02_muckrock_scan.json. Continue with full local metadata runner when a pinned clone is available; preserve earlier history.

Full-corpus runner added at tools/scan_todayincia.py. It reads a local shallow clone at the exact pinned SHA, validates 366 daily CSV blobs, deduplicates case-insensitively while retaining verbatim spelling, runs the literal gate and writes review-stage CSVs in ignored working/batch02-full. It has not been executed on the complete corpus here. No automatic commit, push, CIA requests or PDF retrieval. Review output sizes and preserve earlier trust and record rows before integrating full results.

## Batch 03 correction and local-feed handoff (2026-12-06)

Corrected the prior case-sensitive RDP gate using re.IGNORECASE and uppercase record_id_norm while retaining verbatim record_id. All 18,361 bulk rows pass; 60 historical trust observations retain original outcomes. Collapsed 39,216 candidate window assignments into 11,944 unique candidate rows (all assignments retained); 6,417 sampled IDs outside windows. Original three registers preserved byte-for-byte under _meta/history/batch02-*.csv. Twelve previous offline passes promoted to sourced-file (11 updated, one new unassigned); 11,943 date-only candidate IDs added with unverified confidence, one existing normalized-ID collision merged by unioning window labels. record_ids.csv now 11,960 rows; programme_claimed never programme_confirmed. No claim, document, relationship or manifest changes. Added A044 sandbox-dns-blocked once using the prior recorded failure (verbatim stderr unavailable); 30 historical access observations unchanged. Local TSV feed not present; zero files/rows ingested, feed collisions not measurable. L017 pending feed; L016 stays blocked. Stop clone attempts and external CIA requests; another agent supplies pinned local metadata. See _meta/gate-defect-2026-12-06.md for schema and count details.

## Local consolidation deposit (2026-12-30)

Searched C:\Users\PlayNexus (151,836 files) and D:\ (450,472 files) by filename, then content-searched text files under D:\THE JUICE (7,179 scanned), PORTABLE_BACKUP index and the local investigation-archive copy. Relevant material concentrated in D:\THE JUICE: source manifest (46 rows, 45 unique SHA-256), working-text OCR generations, NARA hit indexes, four derived reports, archive.org metadata harvest. Local originals under source-originals/ were absent; all 45 were re-acquired from recorded public URLs and hash-verified (45/45 match). Deposited 46 originals (incl. 1 local Senate capture version), 18 canonical transcripts, 4 reports, 223 finding-aid files on branch archive/consolidate-local-research. Excluded: Jack Ruby file, JFK checklist, Glass Ceiling memo, QKDEMON cartoon page, HTML error stub, cookies/credentials zip contents, probe artefacts, unmanifested NARA samples, LSIC submissions and out-of-scope corpora (see excluded-register.tsv). Validator/checks: see consolidation README. feed-01 untouched; no force-push; originals remain unmodified locally.

## Phase 2 acquisition + verification (2026-12-30)

Acquired 144 IA items (216 MB) + gap candidates; deposited 147 new originals after classification/dedupe/exclusions (see acquisition-failure-register). Verified 18 transcripts (1 VERIFIED, 10 PARTIALLY_VERIFIED, 5 DISCREPANCY_FOUND, 2 SOURCE_UNAVAILABLE). Added 12 claims + 7 relationships, coverage matrix + timeline. Validator pending at commit time in this log entry; see bundle README.
