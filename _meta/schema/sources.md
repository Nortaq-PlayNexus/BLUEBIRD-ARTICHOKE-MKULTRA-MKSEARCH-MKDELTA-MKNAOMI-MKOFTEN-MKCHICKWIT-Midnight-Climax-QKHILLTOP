# sources.csv schema v1

Header (exact order):

```csv
source_id,publisher,title,url,source_type,programme_scope,status,verified
```

Stable S ID; publisher; observed title; public URL; source type (descriptive); programme scope (descriptive, may contain multiple names); status (free text, includes limitations); verified Y/N (Y only when source identity and content have been checked against the actual source, not snippets).

Example only (not a real record; never import):

```csv
S999,Example agency,Example finding aid,https://example.org/finding-aid,finding aid,BLUEBIRD,example only,N
```

UTF-8, LF, RFC 4180 CSV quoting. IDs are immutable and unique within the register. Never silently change column order or meaning; update schema, migration note and validator together. Unknown values must not be fabricated.
