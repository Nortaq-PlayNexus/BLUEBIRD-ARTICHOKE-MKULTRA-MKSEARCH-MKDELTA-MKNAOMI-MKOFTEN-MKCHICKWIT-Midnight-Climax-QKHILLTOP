# documents.csv schema v2

Header (exact order):

```csv
document_id,programme,title,agency,original_date,release_date,archive_id,source_url,local_path,sha256,page_count,rights,verification_status,source_id,category,redaction_state,retrieved_at,retrieved_by
```

Stable D ID; canonical programme slug from vocabulary; title; agency; original/release date (ISO or unknown); archive ID; source URL; repository-relative local_path; 64 lowercase hex SHA-256 of deposited bytes (mandatory); positive integer page count for PDFs or unknown; rights assessment; verification_status hash-verified/page-verified; existing source_id; category and redaction_state from vocabulary; retrieval date ISO 8601; retrieved_by public handle only (no email, no real-name field). No original bytes or no SHA-256 means no row.

Example only (not a real record; never import):

```csv
D999,01-bluebird,Illustrative only,Example agency,unknown,unknown,EXAMPLE-1,https://example.org/example.pdf,programmes/01-bluebird/raw/example.pdf,0123456789abcdef0123456789abcdef0123456789abcdef0123456789abcdef,1,example only,hash-verified,S999,12-original-records,unknown,2026-12-06,archive-researcher
```

UTF-8, LF, RFC 4180 CSV quoting. IDs are immutable and unique within the register. Never silently change column order or meaning; update schema, migration note and validator together. Unknown values must not be fabricated.
