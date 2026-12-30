from urllib.request import Request,urlopen
urls=['https://catalog.archives.gov/medialz/dc-metro/rg-046/472752610/472752610-058-06/472752610-058-06_0157.tif','https://catalog.archives.gov/medialz/dc-metro/rg-541/645744/338449-001-003/338449-001-003-0151.tif','https://catalog.archives.gov/medialz/dc-metro/rg-046/472752610/472752610-058-03/472752610-058-03.pdf']
for u in urls:
 try:
  with urlopen(Request(u,headers={'User-Agent':'Mozilla/5.0 archival research'}),timeout=45) as r:
   b=r.read(32); print(r.status,r.headers.get('Content-Type'),r.headers.get('Content-Length'),b[:16],r.geturl())
 except Exception as e: print(type(e).__name__,str(e))
