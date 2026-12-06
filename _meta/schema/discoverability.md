# discoverability.csv schema v1

Header (exact order):

```csv
audit_id,document_id,query,search_provider,tested_at,found,rank,ocr_status,index_directive,comparison_group,notes,source_id,lead_id
```

Stable A ID; existing D ID if acquired (otherwise blank); exact query; search provider or access route; tested_at ISO date/time; found Y/N/UNKNOWN (observed result, not universal absence); positive rank if observed otherwise blank; OCR status unknown/available/unavailable/partial; index directive observed value or unknown; comparison group; notes; existing S ID or L ID if no D ID. At least one D/S/L reference required.

Example only (not a real record; never import):

```csv
A999,,example query,example search,2026-12-06,UNKNOWN,,unknown,unknown,example,illustrative only,S999,
```

UTF-8, LF, RFC 4180 CSV quoting. IDs are immutable and unique within the register. Never silently change column order or meaning; update schema, migration note and validator together. Unknown values must not be fabricated.

Batch 03 tooling category: `sandbox-dns-blocked` is recorded in the existing comparison_group field. It represents a sandbox DNS limitation, not a repository failure, an archival gap or a failed trust gate. The 30 historical access observations are unchanged.
