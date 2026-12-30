import json
ids=[669706817,669706819,669706821,669706823,669706825,669706827]
for oid in ids:
 p=f'nara-ocr/669706668-{oid}.json'; d=json.load(open(p,encoding='utf8')); t=d['response']['digitalObjects'][0].get('extractedText') or ''
 print('\n'+'='*100+'\nOBJECT',oid,d['filename'],'\n'+t)
