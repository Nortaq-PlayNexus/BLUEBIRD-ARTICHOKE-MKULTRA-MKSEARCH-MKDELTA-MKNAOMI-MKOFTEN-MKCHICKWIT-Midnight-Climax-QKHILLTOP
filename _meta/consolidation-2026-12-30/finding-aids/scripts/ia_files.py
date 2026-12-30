import json
from urllib.request import Request,urlopen
ids=['cia-readingroom-document-00146164','cia-readingroom-document-06767515','cia-readingroom-document-01434878','cia-readingroom-document-00163357','cia-readingroom-document-00146202','cia-readingroom-document-00146152','cia-readingroom-document-00146197','cia-readingroom-document-01434879','cia-readingroom-document-00146151','cia-readingroom-document-00149463','cia-readingroom-document-00144765','cia-readingroom-document-00149617','cia-readingroom-document-00149524','cia-readingroom-document-00148333','CIA-RDP83-01042R000800010003-1','CIA-RDP81-00261R000300050005-3']
for ident in ids:
 try:
  with urlopen(Request('https://archive.org/metadata/'+ident,headers={'User-Agent':'Mozilla/5.0'}),timeout=45) as r:j=json.load(r)
  files=[f.get('name') for f in j.get('files',[]) if f.get('name','').lower().endswith(('.pdf','.tif','.tiff','.jp2'))]
  print(ident, files[:10])
 except Exception as e:print(ident,type(e).__name__,str(e))
