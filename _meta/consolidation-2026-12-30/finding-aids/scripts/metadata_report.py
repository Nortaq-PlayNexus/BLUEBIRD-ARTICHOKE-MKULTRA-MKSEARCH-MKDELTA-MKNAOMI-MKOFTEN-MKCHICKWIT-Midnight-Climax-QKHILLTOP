import json,urllib.request,urllib.parse
ids=[375,472752610,609242837,609243183,609243321,609243523,609243779,609243959,609244349,669706668,669706324,835400,835723,833702,823421]
for na in ids:
 try:
  d=json.load(urllib.request.urlopen('https://catalog.archives.gov/proxy/records/search?'+urllib.parse.urlencode({'q':str(na),'page':1}),timeout=60))
  r=next((h['_source']['record'] for h in d['body']['hits']['hits'] if h['_source']['record'].get('naId')==na),None)
 except Exception as e:
  print('ERR',na,e); continue
 print('\n###',na)
 if not r: print('NOT FOUND'); continue
 for k in ['title','levelOfDescription','recordType','generalRecordsTypes','inclusiveStartDate','inclusiveEndDate','accessRestriction','useRestriction','scopeAndContentNote','extent','dataControlGroup','physicalLocation','digitalObjectCount']:
  if k in r: print(k, json.dumps(r[k],ensure_ascii=False))
 print('digitalObjects',len(r.get('digitalObjects',[])))
 for o in r.get('digitalObjects',[])[:3]: print(' obj',json.dumps({k:o.get(k) for k in ['objectId','objectFilename','objectType','objectUrl','objectFileSize','objectCreatedDate','ocrCompletedDate']},ensure_ascii=False))
 print('ancestors')
 for a in r.get('ancestors',[]): print(' ',json.dumps({k:a.get(k) for k in ['distance','levelOfDescription','naId','title','recordGroupNumber','seriesIdentifier']},ensure_ascii=False))
