import json,urllib.request,urllib.parse
for na in [669706324,669706668,669706927]:
 d=json.load(urllib.request.urlopen('https://catalog.archives.gov/proxy/records/search?'+urllib.parse.urlencode({'q':str(na),'page':1})))
 r=next(h['_source']['record'] for h in d['body']['hits']['hits'] if h['_source']['record'].get('naId')==na)
 print(na,r['title'],len(r.get('digitalObjects',[])))
 for o in r.get('digitalObjects',[])[:3]:print(o['objectFilename'],o['objectUrl'],o.get('objectFileSize'))
