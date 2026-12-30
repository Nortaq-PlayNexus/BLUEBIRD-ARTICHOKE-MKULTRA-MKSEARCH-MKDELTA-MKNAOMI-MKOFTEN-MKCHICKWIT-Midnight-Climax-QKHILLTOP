from pathlib import Path
root=Path('.')
for p in root.rglob('*'):
    if p.is_file() and 'maxwell' not in p.parts:
        try:
            data=p.read_bytes()
        except Exception:
            continue
        if b'maxwell' in data.lower():
            print(p, len(data))
