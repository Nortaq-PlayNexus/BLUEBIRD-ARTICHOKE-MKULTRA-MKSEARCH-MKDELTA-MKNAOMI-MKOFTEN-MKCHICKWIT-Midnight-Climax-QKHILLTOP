from pathlib import Path
terms={'ARTICHOKE':'"PROJECT ARTICHOKE"','BLUEBIRD':'"PROJECT BLUEBIRD"'}
lines=Path('nara-exact-title-dump.txt').read_text(encoding='utf-8').splitlines()
out=[]
current=None
for line in lines:
 if line.startswith('TERM '):
  current=line.split('\t',1)[0][5:]
 if current in terms.values(): out.append(line)
Path('bluebird-artichoke-nara-title-dump.txt').write_text('\n'.join(out)+'\n',encoding='utf-8')
print(Path('bluebird-artichoke-nara-title-dump.txt').read_text(encoding='utf-8'))
