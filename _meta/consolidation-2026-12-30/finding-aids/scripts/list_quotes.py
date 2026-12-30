import json,urllib.request,urllib.parse
terms=['"MKULTRA"','"PROJECT MKULTRA"','"MK-ULTRA"','"PROJECT ARTICHOKE"','"PROJECT BLUEBIRD"','"MKDELTA"','"MKNAOMI"','"MKSEARCH"','"MKOFTEN"','"MKCHICKWIT"','"PROJECT CHATTER"']
for t in terms:
 d=json.load(urllib.request.urlopen('https://catalog.archives.gov/proxy/records/search?'+urllib.parse.urlencode({'q':t,'page':1})))
 print('\nTERM',t,'TOTAL',d['body']['hits']['total']['value'])
 for h in d['body']['hits']['hits']:
  r=h['_source']['record'];print(r.get('naId'),r.get('title'),'|',r.get('levelOfDescription'),'|',r.get('accessRestriction',{}).get('status'),'|',r.get('useRestriction',{}).get('status'),'| objects',len(r.get('digitalObjects',[])))
