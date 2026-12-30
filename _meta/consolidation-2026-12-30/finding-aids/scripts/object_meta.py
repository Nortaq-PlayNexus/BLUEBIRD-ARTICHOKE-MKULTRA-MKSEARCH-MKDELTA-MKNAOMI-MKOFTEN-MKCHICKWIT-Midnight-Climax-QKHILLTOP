import json,urllib.request,urllib.parse
for na in [609243321,609243523,609243959]:
 d=json.load(urllib.request.urlopen('https://catalog.archives.gov/proxy/records/search?'+urllib.parse.urlencode({'q':str(na),'page':1})))
 r=next(h['_source']['record'] for h in d['body']['hits']['hits'] if h['_source']['record'].get('naId')==na)
 print('\nNA',na,r['title'])
 for o in r['digitalObjects']:
  if o['objectFilename'].endswith('.pdf') or o['objectId'] in [609243388,609243442,609243512,609243538,609243580,609243582]: print(o)
