import json,glob,re,os
patterns=[r'RELEASED\s+WITH\s+DELETIONS',r'TOP\s+SECRET',r'RESTRICTION',r'GOTTLIEB',r'10/15/75',r'10/16/75',r'10/18/75',r'98\s+pages',r'126\s+pages',r'194\s+pages',r'REGISTER',r'IDENTIFICATION']
for na in [609243321,609243523,609243959]:
 print('\n###',na)
 for p in sorted(glob.glob(f'nara-ocr/{na}-*.json')):
  d=json.load(open(p,encoding='utf8')); t=(d['response'].get('digitalObjects') or [{}])[0].get('extractedText') or ''
  hits=[x for x in patterns if re.search(x,t,re.I)]
  if hits:
   print('\nOBJECT',d['objectId'],d['filename'],'PATTERNS',','.join(hits),'LEN',len(t))
   print(re.sub(r'\s+',' ',t)[:2500])
