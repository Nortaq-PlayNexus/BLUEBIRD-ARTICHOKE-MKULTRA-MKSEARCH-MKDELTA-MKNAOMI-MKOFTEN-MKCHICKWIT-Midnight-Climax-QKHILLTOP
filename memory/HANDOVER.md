# Current handover

Date: 2026-12-06
Inspected base HEAD: 377fcbaae08cec39a9dc96f0dc0d0b180064c37d

## Completed
- Audit: confirmed all ten programmes already separate and every category tracked via README, not empty Git directories.
- Normalised ten programme folders to numbered lowercase paths. Removed placeholder-only old folders; preserved history and original memory baseline. Added schemas, vocabulary, provenance, rights/disclaimer, manifests and checkout validator.
- S06 indexed page 2 text describes the CIA director's report of 14 BLUEBIRD/ARTICHOKE boxes and hundreds of MKSEARCH records. Original bytes and screenshot unavailable: no document, claim or relationship row created. Direct open redirected; external exact ID search succeeded. Logged both observations.
- Tested the proposed CIA-RDP80-01794 search; no confirmed relevant results in returned output. Logged bounded negative result and L011. Prefix relevance remains unverified.

## Next action: acquire evidence, not more scaffolding
1. Obtain S06 via lawful public download or alternate authenticated archival copy, check source identity/rights and hash original bytes. Verify page 2 visually.
2. Confirm the proposed prefix through an official finding aid before following sibling records. Verify S01/S02 and use documented cross-references. Do not guess that numerical siblings share a subject.
3. Commit original bytes to numbered programme/raw, update central document register and manifest, then add supported page-cited claims and relationships. Follow _meta/provenance.md.
4. Verify S04, S03, S05, S07, S08 and S11 as previously queued. Continue controlled discoverability comparisons (topic, title, exact ID, comparator records).
5. No local gh authentication or PDF rehash verified. The live repo is public; no publishing script required. Validator has been added but not run on a local checkout by this session. No background task configured.

## Latest Step 1 checkpoint

Official advanced-search URL redirected, legacy search inaccessible, and the only candidate full ID from external search was in an unrelated database-technology discussion. No verified prefix coordinate or official hit count; no sibling walk. Await the offered OPCHRON entry-level finding aid or a verified anchor-derived prefix. Keep BLUEBIRD OPEN. Fetchlog date-only entries record mediated observations, not raw HTTP telemetry. No direct rate-controlled acquisition run performed.

## Latest checkpoint: citation-led pivot (supersedes older queue)

L011 closed as an abandoned search method; candidate relevance unverified. Acquire S12 and S13/S14/S15, hash and review before any manifest entries. Then extract cited IDs, search current CIA routes and verify NARA coordinates under L014. User supplied search paths: https://catalog.archives.gov/search?q=OPCHRON&recordGroupNumber=263 and https://catalog.archives.gov/search?q=%22Executive%20Registry%22&recordGroupNumber=263. No NAID yet verified. Do not label tooling limitations as suppression. No ARTICHOKE transition. No evidence bytes obtained.

## CIA-only GitHub discovery checkpoint

10 candidate repositories screened (8 metadata trees; 1 fork skipped; 1 empty skipped). No originals downloaded. 15 target-associated candidate IDs copied verbatim; zero NAIDs. All tested landing pages inaccessible or redirected; trust inconclusive, IDs only. Four discovery registers added; existing source, lead and discoverability registers appended in place; document, claim, relationship registers and manifests untouched. No programme transition. Continue with network-capable landing-page verification; do not treat web tool failures as dead links.

## Batch 02 offline gate

Historic checks completed: 12 pass, 18 fail-format, no path failures. CIACR filename coordinate retained unassigned. Parent retry 404 logged as L016. Continue TodayInCIA metadata-only scan at pinned SHA; 366 CSVs in 369-file tree. Local clone blocked by DNS and gh unavailable. Literal regex excludes lower-case rdp; normalized diagnostics do not count as passes. No CIA website retrieval, no evidence bytes.

## Batch 02 bounded TodayInCIA scan

10/366 daily CSVs read from the pinned commit (18361 distinct identifiers; 11944 in at least one requested date window; 39216 candidate-window rows). All 18361 fail the literal case-sensitive RDP format test, although all match after uppercasing; this is a diagnostic, not permission to alter source spelling. All selected source paths exist as committed blobs. Candidate rows and all 18361 gate results are recorded. No new MuckRock IDs promoted into record_ids.csv. Source OTD dates are metadata, not independently confirmed document dates or evidence of programme relevance. Full corpus scan incomplete: local DNS blocked, gh unavailable, larger mediated batch timed out. No document bytes acquired. See _meta/batch02_muckrock_scan.json. Continue with full local metadata runner when a pinned clone is available; preserve earlier history.

Full-corpus runner added at tools/scan_todayincia.py. It reads a local shallow clone at the exact pinned SHA, validates 366 daily CSV blobs, deduplicates case-insensitively while retaining verbatim spelling, runs the literal gate and writes review-stage CSVs in ignored working/batch02-full. It has not been executed on the complete corpus here. No automatic commit, push, CIA requests or PDF retrieval. Review output sizes and preserve earlier trust and record rows before integrating full results.

## Batch 03 correction and local-feed handoff (2026-12-06)

Corrected the prior case-sensitive RDP gate using re.IGNORECASE and uppercase record_id_norm while retaining verbatim record_id. All 18,361 bulk rows pass; 60 historical trust observations retain original outcomes. Collapsed 39,216 candidate window assignments into 11,944 unique candidate rows (all assignments retained); 6,417 sampled IDs outside windows. Original three registers preserved byte-for-byte under _meta/history/batch02-*.csv. Twelve previous offline passes promoted to sourced-file (11 updated, one new unassigned); 11,943 date-only candidate IDs added with unverified confidence, one existing normalized-ID collision merged by unioning window labels. record_ids.csv now 11,960 rows; programme_claimed never programme_confirmed. No claim, document, relationship or manifest changes. Added A044 sandbox-dns-blocked once using the prior recorded failure (verbatim stderr unavailable); 30 historical access observations unchanged. Local TSV feed not present; zero files/rows ingested, feed collisions not measurable. L017 pending feed; L016 stays blocked. Stop clone attempts and external CIA requests; another agent supplies pinned local metadata. See _meta/gate-defect-2026-12-06.md for schema and count details.

## Latest checkpoint: local consolidation deposit (2026-12-30)

Branch `archive/consolidate-local-research` from 65324fd. 46 documents deposited hash-verified (see `_meta/consolidation-2026-12-30/provenance-register.tsv`); local `source-originals/` was empty, so originals were re-fetched from manifest URLs (archive.org CIA mirrors, NARA medialz, DoD mirror) and verified byte-for-byte. Next: page-verify transcripts and add claims (L019); acquire juice/meta-identified originals (L018); review branch before merging to main. MKSEARCH/MKOFTEN/MKCHICKWIT/Midnight Climax/QKHILLTOP still have no dedicated deposits.

## Latest checkpoint: Phase 2 primary-source acquisition (2026-12-30)

Branch `research/primary-source-acquisition`. L018/L019 resolved (see PROJECT_MEMORY). Next: L020 image-only transcriptions, L021 MKOFTEN primaries, L022 Midnight Climax records; then review/merge. MKSEARCH/MKOFTEN/MKCHICKWIT/Midnight Climax/QKHILLTOP now have dedicated deposits except Midnight Climax (discussed only).
