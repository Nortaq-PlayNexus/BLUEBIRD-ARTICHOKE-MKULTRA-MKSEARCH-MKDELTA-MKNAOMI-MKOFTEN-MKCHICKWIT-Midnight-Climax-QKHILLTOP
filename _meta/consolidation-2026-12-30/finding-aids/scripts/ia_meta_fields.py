import json
from urllib.request import Request,urlopen
ids=['00149617','00149524','00148333','00149463','00144765','00146151','01434879','CIA-RDP83-01042R000800010003-1','CIA-RDP81-00261R000300050005-3']
for i in ids:
 try:
  with urlopen(Request('https://archive.org/metadata/'+('cia-readingroom-document-'+i if i.isdigit() else i),headers={'User-Agent':'Mozilla/5.0'}),timeout=60) as r:j=json.load(r)
  m=j.get('metadata',{})
  print('\n'+i)
  for k in ['title','date','publicationdate','description','subject','collection','identifier','creator','description','page_number','volume','format']:
   if k in m: print(k,repr(m[k])[:1000])
 except Exception as e:print(i,type(e).__name__,e)
