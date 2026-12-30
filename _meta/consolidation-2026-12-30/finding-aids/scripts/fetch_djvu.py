from pathlib import Path
from urllib.request import Request,urlopen
ids=['00146164','00146152','00146197','00146202','01434878','06767515','01434879','00146151','00149463','00144765','00149617','00149524','00148333']
out=Path('working-text/ia-djvu');out.mkdir(parents=True,exist_ok=True)
for ident in ids:
 u=f'https://archive.org/download/cia-readingroom-document-{ident}/{ident}_djvu.txt'
 try:
  with urlopen(Request(u,headers={'User-Agent':'Mozilla/5.0 archival research'}),timeout=120) as r:d=r.read()
  (out/f'{ident}.txt').write_bytes(d)
  print(ident,len(d))
 except Exception as e:print(ident,type(e).__name__,str(e))
