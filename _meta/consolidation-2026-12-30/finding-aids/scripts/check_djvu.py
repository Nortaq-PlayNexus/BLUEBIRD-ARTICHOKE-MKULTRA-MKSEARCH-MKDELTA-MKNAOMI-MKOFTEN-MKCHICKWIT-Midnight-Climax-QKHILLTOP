from urllib.request import Request,urlopen
urls=['https://archive.org/download/cia-readingroom-document-00146164/00146164_djvu.txt','https://archive.org/download/cia-readingroom-document-00146152/00146152_djvu.txt','https://archive.org/download/cia-readingroom-document-00146197/00146197_djvu.txt','https://archive.org/download/cia-readingroom-document-00146202/00146202_djvu.txt','https://archive.org/download/cia-readingroom-document-01434878/01434878_djvu.txt','https://archive.org/download/cia-readingroom-document-06767515/06767515_djvu.txt']
for u in urls:
 try:
  with urlopen(Request(u,headers={'User-Agent':'Mozilla/5.0 archival research'}),timeout=60) as r:
   d=r.read(); print(r.status,len(d),r.headers.get('Content-Type'),r.geturl(),d[:50])
 except Exception as e: print(type(e).__name__,str(e),u)
