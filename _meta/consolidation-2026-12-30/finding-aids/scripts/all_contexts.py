import json,glob,re,os
terms=['MKULTRA','MK-ULTRA','ARTICHOKE','BLUEBIRD','MKDELTA','MKNAOMI','MKOFTEN','MKCHICKWIT','MKSEARCH']
for na in [609243321,609243523,609243959,669706668]:
 print('\n### NAID',na)
 for p in sorted(glob.glob(f'nara-ocr/{na}-*.json')):
  d=json.load(open(p,encoding='utf8')); text=(d['response'].get('digitalObjects',[{}])[0].get('extractedText') or '')
  ms=[]
  for term in terms:
   m=re.search(r'(?i)'+re.escape(term),text)
   if m: ms.append((term,re.sub(r'\s+',' ',text[max(0,m.start()-100):m.end()+230]).strip()))
  if ms:
   print(d['objectId'],d['filename'])
   for term,ctx in ms: print(' ',term,ctx)
