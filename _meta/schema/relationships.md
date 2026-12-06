# relationships.csv schema v1

Header (exact order):

```csv
relationship_id,entity_a,entity_b,relationship,date,document_id,page,verification_status
```

Stable R ID; entity_a and entity_b (canonical programme slug or documented stable entity label); relationship description; date ISO or unknown; existing D ID; precise page; verification_status pending/supported/contradicted/withdrawn.

Example only (not a real record; never import):

```csv
R999,01-bluebird,02-artichoke,Example relationship only,unknown,D999,2,pending
```

UTF-8, LF, RFC 4180 CSV quoting. IDs are immutable and unique within the register. Never silently change column order or meaning; update schema, migration note and validator together. Unknown values must not be fabricated.
