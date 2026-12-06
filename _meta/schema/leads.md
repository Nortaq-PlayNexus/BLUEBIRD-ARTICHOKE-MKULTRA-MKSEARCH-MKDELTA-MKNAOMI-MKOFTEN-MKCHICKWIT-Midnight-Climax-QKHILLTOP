# leads.csv schema v1

Header (exact order):

```csv
lead_id,programme,question,source_ids,status
```

Stable L ID; programme slug or cross-programme; question; space-separated existing S IDs (may be blank); status open/blocked/resolved/closed.

Example only (not a real record; never import):

```csv
L999,01-bluebird,Example question,S999,open
```

UTF-8, LF, RFC 4180 CSV quoting. IDs are immutable and unique within the register. Never silently change column order or meaning; update schema, migration note and validator together. Unknown values must not be fabricated.
