import json,glob,re,collections
terms=['MKULTRA','MK-ULTRA','ARTICHOKE','BLUEBIRD','MKDELTA','MKNAOMI','MKOFTEN','MKCHICKWIT','MKSEARCH','CHATTER']
for na in [609243321,609243523,609243959,669706668]:
 counts=collections.Counter(); frames=collections.Counter(); files=collections.Counter(); total=0; null=0; pdf=0
 for p in glob.glob(f'nara-ocr/{na}-*.json'):
  d=json.load(open(p,encoding='utf8')); fn=d['filename']; t=(d['response'].get('digitalObjects') or [{}])[0].get('extractedText') or ''
  if fn.lower().endswith('.pdf'): pdf+=1; continue
  total+=1
  if not t: null+=1
  for term in terms:
   n=len(re.findall(re.escape(term),t,re.I)); counts[term]+=n
   if n: frames[term]+=1
 print('NAID',na,'TIFF',total,'null',null,'PDFexcluded',pdf)
 print(' '.join(f'{t}={counts[t]}/{frames[t]}' for t in terms))
