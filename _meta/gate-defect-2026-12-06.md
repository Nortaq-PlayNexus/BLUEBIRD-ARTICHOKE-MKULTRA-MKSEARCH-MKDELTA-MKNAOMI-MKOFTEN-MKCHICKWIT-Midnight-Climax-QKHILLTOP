# Batch 03 gate defect correction — 2026-12-06

Base commit: 03deb3186f86b67c0200dd67edcd68c1c724ffb7
Source pin: MuckRock/TodayInCIA eb1ce44031a35d2a640b067abe7784c211903d93

## Defect and correction

Batch 02 used the literal case-sensitive expression supplied at that time. The lowercase RDP URLs in TodayInCIA failed its uppercase RDP literal. Batch 03 changes the expression to the following, compiled with Python re.IGNORECASE:

```python
PATTERN = r"^cia-rdp[0-9]{2}[-a-z]?[0-9]{5}[ra][0-9]{12}-[0-9]$"
record_id_norm = record_id.upper()
id_format_valid = re.fullmatch(PATTERN, record_id_norm, re.IGNORECASE) is not None
```

Verbatim record_id is never overwritten. Path existence and committed blob status (B and C) were already checked against the pinned, non-truncated tree in Batch 02; these checks remain valid at the immutable pin. All 18,361 bulk observations were restamped from fail-format to pass; B03;ABC=pass denotes the corrected format and retained path/blob results. The first 60 historical trust rows (30 original access observations plus 30 prior literal-gate outcomes) keep their original results and notes. The active trust register adds record_id_norm to every row. The original registers are preserved byte-for-byte as Git blobs under _meta/history/batch02-*.csv and in Git history.

A pass is a coordinate/syntax/path check only, not an official record confirmation or subject identification. No CIA requests, PDF bytes or clone attempts.

## Normalized candidate contract

Active candidates.csv header:
```csv
record_id,record_id_norm,doc_date,source_file,windows[],window_count,provenance,gate_result,confidence
```
One row per uppercase normalized ID; semicolon-joined, unique, ordered programme-window labels; source_file is the committed daily CSV path from the trust register. Existing date metadata is preserved as reported by the source, not independently verified. The 39,216 original window assignments collapse to 11,944 unique in-window IDs, all 39,216 assignments retained. The 6,417 out-of-window IDs do not gain fabricated dates or candidate rows. Existing provenance is muckrock-github-pinned-batch02; incoming local feed provenance is muckrock-local. Use unverified confidence for date-only claims.

Active record_ids.csv header:
```csv
record_id,record_id_norm,repo_url,commit_sha,programme_claimed,confidence
```
Twelve prior strict offline passes now have sourced-file confidence (11 existing rows upgraded, one previously unassigned ID added). This status does not verify the document or programme. The CIACR ID and the additional black-project-index ID remain unassigned. Per the Batch 02 promotion rule, corrected in-window candidates also enter record_ids.csv with unverified confidence and semicolon-joined claimed date windows. 11,943 new date-only IDs plus one existing normalized-ID collision, whose existing claim was retained and windows unioned. Final register 11,960 rows, 12 sourced-file. Historical record rows retained in original snapshot. No document, relationship, claim or original-file manifest rows changed.

## Local feed checkpoint

Expected files: ids/muckrock-ids.tsv, ids/bluebird-candidates.tsv, ids/artichoke-candidates.tsv. Not present in inspected repository or available uploads at this checkpoint. Ingested 0 files and 0 rows. Local-feed collisions not measured (no feed); 0 observed. Do not invent records or retry clone. Verify the feed pin and provenance when supplied, preserve original spelling/date/source_file, merge on normalized ID, union windows and report duplicate collisions and any conflicting dates or paths separately. Source path validation must use the pinned committed file tree, not a live CIA URL. No silent date overwrite.

## Counts
```csv
metric,value
restamped,18361
corrected_pass,18361
corrected_fail,0
historical_trust_rows_preserved,60
active_trust_rows,18421
original_candidate_rows,39216
unique_candidate_rows,11944
collapsed_redundant_rows,27272
window_assignments_preserved,39216
outside_windows,6417
sourced_file_promotions,12
existing_promotions,11
new_sourced_file_rows,1
new_unverified_date_window_ids,11943
existing_date_window_collision,1
local_feed_files_ingested,0
local_feed_rows_ingested,0
local_feed_collisions,not_measured
record_ids_rows,11960
sandbox_dns_observations_added,1
cia_requests,0
clone_attempts,0
pdf_downloads,0
```
