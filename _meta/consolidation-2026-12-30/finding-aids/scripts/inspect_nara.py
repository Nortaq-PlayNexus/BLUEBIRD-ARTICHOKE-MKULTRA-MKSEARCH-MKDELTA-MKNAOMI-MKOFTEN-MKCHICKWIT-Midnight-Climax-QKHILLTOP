import json, urllib.request, urllib.parse
u='https://catalog.archives.gov/proxy/records/search?'+urllib.parse.urlencode({'q':'MKULTRA','page':1})
data=json.load(urllib.request.urlopen(u))
for h in data['body']['hits']['hits']:
 r=h['_source']['record']
 if r.get('naId') in [609243959,609243321,609243523,835400,835723,833702,823421,669706324,669706668]:
  print('\nNAID',r.get('naId'))
  print('hit keys',h.keys())
  print('record keys',sorted(r.keys()))
  print(json.dumps({k:v for k,v in h.items() if k!='_source'},ensure_ascii=False,indent=2)[:12000])
  print('record no objects',json.dumps({k:v for k,v in r.items() if k!='digitalObjects'},ensure_ascii=False,indent=2)[:12000])
