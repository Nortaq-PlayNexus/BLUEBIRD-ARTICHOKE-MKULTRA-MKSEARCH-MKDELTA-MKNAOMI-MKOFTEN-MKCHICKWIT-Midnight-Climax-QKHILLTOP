import json,glob,re,os
terms=re.compile(r'(?i)\b(?:MKULTRA|MK-ULTRA|ARTICHOKE|BLUEBIRD|MKDELTA|MKNAOMI|MKOFTEN|MKCHICKWIT|MKSEARCH|CHATTER)\b')
with open('nara-ocr/hits.txt','w',encoding='utf8') as out:
 count=0
 for p in glob.glob('nara-ocr/*.json'):
  d=json.load(open(p,encoding='utf8')); resp=d['response']; ds=resp.get('digitalObjects',[])
  text=(ds[0].get('extractedText') or '') if ds else ''
  ms=list(terms.finditer(text))
  if ms:
   count+=1; na=d['naId']; oid=d['objectId']; fn=d['filename']
   out.write(f'NAID {na} OBJECT {oid} FILE {fn} MATCHES {len(ms)} URL https://catalog.archives.gov/id/{oid}\n')
   for m in ms[:5]: out.write(text[max(0,m.start()-220):min(len(text),m.end()+350)].replace('\n',' ')+'\n')
 print('matching frames',count)
