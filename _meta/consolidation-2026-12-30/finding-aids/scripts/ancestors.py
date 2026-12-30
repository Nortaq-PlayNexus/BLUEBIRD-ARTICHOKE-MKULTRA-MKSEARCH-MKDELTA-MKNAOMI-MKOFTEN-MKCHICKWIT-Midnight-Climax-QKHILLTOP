import json, urllib.request, urllib.parse
for na in [375,472752610,645744,765,10447488]:
 for page in [1,2]:
  qs=urllib.parse.urlencode({'ancestorNaId':na,'page':page})
  try:data=json.load(urllib.request.urlopen('https://catalog.archives.gov/proxy/records/search?'+qs))
  except Exception as e: print('ERR',na,page,e); break
  hits=data['body']['hits']['hits']; total=data['body']['hits']['total']['value']
  if page==1: print('\nANCESTOR',na,'TOTAL',total)
  print('page',page,'n',len(hits))
  for h in hits[:20]:
   r=h['_source']['record']
   print(r.get('naId'),r.get('levelOfDescription'),r.get('title'),r.get('accessRestriction',{}).get('status'),r.get('useRestriction',{}).get('status'),len(r.get('digitalObjects',[])))
