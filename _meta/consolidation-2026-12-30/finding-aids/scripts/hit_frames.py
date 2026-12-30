import json,glob,re
terms=['MKULTRA','MK-ULTRA','ARTICHOKE','BLUEBIRD','MKDELTA','MKNAOMI','MKOFTEN','MKCHICKWIT','MKSEARCH']
for na in [609243321,609243523,609243959,669706668]:
 print('\n### NAID',na)
 for p in sorted(glob.glob(f'nara-ocr/{na}-*.json')):
  d=json.load(open(p,encoding='utf8')); t=(d['response'].get('digitalObjects') or [{}])[0].get('extractedText') or ''
  found=[]
  for term in terms:
   poss=[m.start() for m in re.finditer(re.escape(term),t,re.I)]
   if poss: found.append(f'{term}:{len(poss)}')
  if found:
   print(d['objectId'],d['filename'],' '.join(found))
