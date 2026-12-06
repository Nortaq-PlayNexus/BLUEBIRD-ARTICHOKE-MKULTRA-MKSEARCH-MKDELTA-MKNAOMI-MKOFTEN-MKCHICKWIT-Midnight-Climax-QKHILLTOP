# claims.csv schema v1

Header (exact order):

```csv
claim_id,programme,claim,document_id,page,evidence_type,confidence,review_status
```

Stable C ID; programme slug; narrowly stated claim; existing D ID; precise page; evidence type (primary-record/testimony/secondary/other); confidence from vocabulary; review status from vocabulary.

Example only (not a real record; never import):

```csv
C999,01-bluebird,Example claim only,D999,2,primary-record,unknown,pending
```

UTF-8, LF, RFC 4180 CSV quoting. IDs are immutable and unique within the register. Never silently change column order or meaning; update schema, migration note and validator together. Unknown values must not be fabricated.
