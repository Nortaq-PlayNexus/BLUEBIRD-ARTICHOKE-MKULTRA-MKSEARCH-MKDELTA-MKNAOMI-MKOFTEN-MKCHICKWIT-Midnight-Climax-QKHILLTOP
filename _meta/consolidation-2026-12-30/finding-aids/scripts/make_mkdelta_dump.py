from pathlib import Path
lines=Path('nara-exact-title-dump.txt').read_text(encoding='utf-8').splitlines()
start=next(i for i,l in enumerate(lines) if l.startswith('TERM "MKDELTA"'))
end=next((i for i in range(start+1,len(lines)) if lines[i].startswith('TERM ')),len(lines))
Path('mkdelta-nara-title-dump.txt').write_text('\n'.join(lines[start:end])+'\n',encoding='utf-8')
print(Path('mkdelta-nara-title-dump.txt').read_text(encoding='utf-8'))
