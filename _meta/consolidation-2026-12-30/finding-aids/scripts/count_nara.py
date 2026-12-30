import json, urllib.request, urllib.parse, time
terms=['MKULTRA','MK-ULTRA','ARTICHOKE','BLUEBIRD','MKDELTA','MKNAOMI','MKOFTEN','MKCHICKWIT','MKSEARCH','CHATTER','Project ARTICHOKE','Project BLUEBIRD','Project MKULTRA','behavioral modification','human experimentation','LSD CIA']
for term in terms:
 try:
  d=json.load(urllib.request.urlopen('https://catalog.archives.gov/proxy/records/search?'+urllib.parse.urlencode({'q':term,'page':1}),timeout=60))
  total=d['body']['hits']['total']['value']; hs=d['body']['hits']['hits']
  titles=[]
  for h in hs:
   r=h['_source']['record']; titles.append(r.get('title'))
  print(json.dumps({'term':term,'total':total,'page1':len(hs),'titles':titles[:8]},ensure_ascii=False))
 except Exception as e: print(json.dumps({'term':term,'error':str(e)}))
