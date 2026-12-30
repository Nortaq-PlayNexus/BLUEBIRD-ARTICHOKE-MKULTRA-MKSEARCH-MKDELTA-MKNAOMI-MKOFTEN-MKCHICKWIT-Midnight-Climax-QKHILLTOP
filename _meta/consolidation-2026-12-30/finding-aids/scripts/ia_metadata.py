import json
from urllib.request import Request,urlopen
ids=['cia-readingroom-document-00146164','cia-readingroom-document-06767515','cia-readingroom-document-01434878','cia-readingroom-document-00163357','cia-readingroom-document-01434879','cia-readingroom-document-00146151','cia-readingroom-document-00149463','cia-readingroom-document-00144765','cia-readingroom-document-00146202','cia-readingroom-document-00146197','cia-readingroom-document-00146152','cia-readingroom-document-00149554']
for ident in ids:
  url='https://archive.org/metadata/'+ident
  try:
    req=Request(url,headers={'User-Agent':'Mozilla/5.0 archival research'})
    with urlopen(req,timeout=45) as r:
      j=json.load(r)
    files=[f.get('name') for f in j.get('files',[]) if f.get('name','').lower().endswith(('.pdf','.tif','.tiff','.jp2'))]
    print(ident, j.get('metadata',{}).get('title'), files[:20])
  except Exception as e: print(ident,type(e).__name__,str(e))
