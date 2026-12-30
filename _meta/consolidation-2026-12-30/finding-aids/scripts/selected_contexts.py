import json,re
ids=[
(609243321,609243388), (609243321,609243394),(609243321,609243396),(609243321,609243428),(609243321,609243454),(609243321,609243476),(609243321,609243512),
(609243523,609243580),(609243523,609243736),
(609243959,609244098),(609243959,609244116),(609243959,609244124),(609243959,609244128),(609243959,609244190),(609243959,609244200),(609243959,609244334),
(669706668,669706723),(669706668,669706727),(669706668,669706755),(669706668,669706817),(669706668,669706819),(669706668,669706821),(669706668,669706823),(669706668,669706825),(669706668,669706827)]
for na,oid in ids:
 p=f'nara-ocr/{na}-{oid}.json'; d=json.load(open(p,encoding='utf8')); t=(d['response'].get('digitalObjects') or [{}])[0].get('extractedText') or ''
 print('\n'+'='*120+'\nNAID',na,'OBJECT',oid,'FILE',d['filename'],'LEN',len(t))
 seen=[]
 for term in ['MKULTRA','MK-ULTRA','ARTICHOKE','BLUEBIRD','MKDELTA','MKNAOMI']:
  for m in re.finditer(term,t,re.I):
   ctx=re.sub(r'\s+',' ',t[max(0,m.start()-420):min(len(t),m.end()+700)]).strip()
   if ctx not in seen:
    print('\nTERM',term,'\n',ctx); seen.append(ctx)
