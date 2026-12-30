import json,urllib.request,urllib.parse
for na in [609243959,609243321,609243523,669706324,669706927]:
 data=json.load(urllib.request.urlopen('https://catalog.archives.gov/proxy/records/search?'+urllib.parse.urlencode({'q':str(na),'page':1})))
 hs=data['body']['hits']['hits']
 print('QUERY',na,'total',data['body']['hits']['total']['value'])
 for h in hs:
  r=h['_source']['record']
  if r.get('naId')==na:
   print('title',r.get('title'),'objects',len(r.get('digitalObjects',[])))
   print(json.dumps(r.get('digitalObjects',[])[:3],ensure_ascii=False,indent=2))
