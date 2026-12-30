from pathlib import Path
import json, shutil

root = Path('.')
out = root / 'maxwell'
out.mkdir(exist_ok=True)
rows = []
for source in sorted((root / 'nara-ocr').glob('*.json')):
    try:
        data = json.loads(source.read_text(encoding='utf-8'))
        text = ((data.get('response', {}).get('digitalObjects') or [{}])[0].get('extractedText') or '')
    except Exception:
        continue
    if 'maxwell' not in text.lower():
        continue
    destination = out / source.name
    shutil.copy2(source, destination)
    na = data['naId']
    oid = data['objectId']
    filename = data['filename']
    if na == 609243321:
        media_prefix = 'https://catalog.archives.gov/medialz/dc-metro/rg-046/472752610/472752610-058-03/'
    elif na == 609243523:
        media_prefix = 'https://catalog.archives.gov/medialz/dc-metro/rg-046/472752610/472752610-058-04/'
    elif na == 609243959:
        media_prefix = 'https://catalog.archives.gov/medialz/dc-metro/rg-046/472752610/472752610-058-06/'
    else:
        media_prefix = ''
    rows.append((na, oid, filename, text.lower().count('maxwell'), source.name, f'https://catalog.archives.gov/id/{oid}', media_prefix + filename))

rows.sort(key=lambda row: (int(row[0]), int(row[1])))
manifest = out / 'manifest.tsv'
with manifest.open('w', encoding='utf-8', newline='') as f:
    f.write('naId\tobjectId\tNARA filename\tMaxwell occurrences\tlocal copy\tcatalog URL\tdirect media URL\n')
    for row in rows:
        f.write('\t'.join(map(str, row)) + '\n')

readme = out / 'README.md'
readme.write_text(f'''# Maxwell-matching NARA files

This folder contains {len(rows)} cached NARA OCR response files whose `extractedText` contains the case-insensitive string `Maxwell`.

- F3 / NAID 609243321: {sum(r[0] == 609243321 for r in rows)} files
- F4 / NAID 609243523: {sum(r[0] == 609243523 for r in rows)} files
- F6 / NAID 609243959: {sum(r[0] == 609243959 for r in rows)} files
- Total OCR occurrences: {sum(r[3] for r in rows)}

`manifest.tsv` gives each object's NAID, object ID, original filename, occurrence count, catalogue URL, and direct NARA media URL. Originals remain in `..\\nara-ocr`; the JSON copies were made rather than moved. The document-level F3 PDF OCR response is included because it also contains the name; it duplicates the frame OCR and is marked in the manifest by its filename.

This is a text/OCR match, not a claim that every mention is substantive or that OCR found every occurrence. The linked NARA images/PDFs are the source records.
''', encoding='utf-8')
print('copied', len(rows), 'files to', out)
print('occurrences', sum(r[3] for r in rows))
