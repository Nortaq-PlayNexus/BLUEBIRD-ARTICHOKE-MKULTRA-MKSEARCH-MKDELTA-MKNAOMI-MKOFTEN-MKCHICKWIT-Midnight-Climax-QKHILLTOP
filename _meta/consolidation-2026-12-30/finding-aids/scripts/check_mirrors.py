from urllib.request import Request, urlopen
urls = [
'https://archive.org/advancedsearch.php?q=title%3A%22REPORT%20OF%20INSPECTION%20OF%20MKULTRA%22&fl%5B%5D=identifier&fl%5B%5D=title&rows=50&page=1&output=json',
'https://archive.org/advancedsearch.php?q=identifier%3ADOC_0000017427&fl%5B%5D=identifier&fl%5B%5D=title&rows=10&output=json',
'https://www.esd.whs.mil/Portals/54/Documents/FOID/Reading%20Room/Other/02-A-0846_RELEASE.pdf?ver=2017-05-16-150239-310',
'https://www.esd.whs.mil/Portals/54/Documents/FOID/Reading%20Room/NCB/02-A-0846_RELEASE.pdf?ver=2017-05-16-150239-310',
'https://nsarchive.gwu.edu/sites/default/files/documents/1963-07-26%20JM%20Box%208%20F2%20MKUltra-IG_Report-ocr.pdf',
]
for url in urls:
  try:
    req=Request(url,headers={'User-Agent':'Mozilla/5.0'})
    with urlopen(req,timeout=45) as r:
      b=r.read(1000)
      print(r.status,r.headers.get('Content-Type'),r.headers.get('Content-Length'),b[:12],r.geturl())
      if 'json' in (r.headers.get('Content-Type') or ''): print(b.decode('utf-8','replace')[:700])
  except Exception as e: print(type(e).__name__,str(e),url)
