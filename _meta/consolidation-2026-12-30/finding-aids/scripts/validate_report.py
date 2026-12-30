import csv
import hashlib
import pathlib
import re

rows=list(csv.DictReader(open('nara-ocr-hit-index.tsv',encoding='utf8'),delimiter='\t'))
assert len(rows)==103, len(rows)
assert sum(1 for _ in open('nara-exact-title-dump.txt',encoding='utf8')) > 100
assert pathlib.Path('mkultra-report.md').stat().st_size > 10000
print('validated:',len(rows),'hit-index rows;',pathlib.Path('mkultra-report.md').stat().st_size,'report bytes')

mknaomi_dump = pathlib.Path('mknaomi-nara-title-dump.txt').read_text(encoding='utf8')
assert 'TERM "MKNAOMI"\tTOTAL 7\tRECORDS ENUMERATED 7' in mknaomi_dump
assert pathlib.Path('mknaomi-report.md').stat().st_size > 10000

with open('source-originals-manifest.tsv', encoding='utf8', newline='') as handle:
    manifest = list(csv.DictReader(handle, delimiter='\t'))

mknaomi_rows = [
    row for row in manifest if row['folder'] in {'nara/mknaomi', 'cia/mknaomi'}
]
assert len(mknaomi_rows) == 12, len(mknaomi_rows)
for row in mknaomi_rows:
    path = pathlib.Path(row['local_path'])
    assert path.exists(), path
    assert path.stat().st_size == int(row['bytes']), path
    assert hashlib.sha256(path.read_bytes()).hexdigest() == row['sha256'], path

report = pathlib.Path('mknaomi-report.md').read_text(encoding='utf8')
local_links = [
    link.split('#', 1)[0]
    for link in re.findall(r'\]\(([^)]+)\)', report)
    if not re.match(r'^[a-zA-Z][a-zA-Z0-9+.-]*://', link)
    and not link.startswith('#')
]
assert all(pathlib.Path(link).exists() for link in local_links), local_links
print('validated:', len(mknaomi_rows), 'MKNAOMI artifacts and', len(local_links), 'local report links')
