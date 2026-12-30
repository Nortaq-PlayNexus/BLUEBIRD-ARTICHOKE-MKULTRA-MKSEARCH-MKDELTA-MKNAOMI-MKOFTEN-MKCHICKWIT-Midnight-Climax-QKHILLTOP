import json, urllib.request, urllib.parse
queries=[
 {'ancestorNaId':609243959,'q':'MKULTRA','page':1},
 {'ancestorNaId':609243959,'q':'SUBPROJECT','page':1},
 {'ancestorNaId':609243959,'q':'LSD','page':1},
 {'ancestorNaId':609243959,'page':1},
 {'q':'MKULTRA','ancestorNaId':609243959,'page':1,'levelOfDescription':'item'},
 {'q':'MKULTRA','page':1,'size':100},
 {'q':'MKULTRA','page':1,'rows':100}
]
for p in queries:
 try:
  d=json.load(urllib.request.urlopen('https://catalog.archives.gov/proxy/records/search?'+urllib.parse.urlencode(p)))
  hs=d['body']['hits']['hits']; print('\n',p,'total',d['body']['hits']['total']['value'],'n',len(hs))
  for h in hs[:5]:
   r=h['_source']['record'];print(r.get('naId'),r.get('title'),len(r.get('digitalObjects',[])),h.keys())
 except Exception as e:print('ERR',p,e)
