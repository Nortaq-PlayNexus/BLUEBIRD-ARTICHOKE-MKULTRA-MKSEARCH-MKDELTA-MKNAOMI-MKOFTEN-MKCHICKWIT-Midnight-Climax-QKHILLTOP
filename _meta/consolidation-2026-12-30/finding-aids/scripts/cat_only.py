import json,urllib.request,urllib.parse
ids=[835400,835723,833702,823421,645728,645734,645633,645595]
for na in ids:
 d=json.load(urllib.request.urlopen('https://catalog.archives.gov/proxy/records/search?'+urllib.parse.urlencode({'q':str(na),'page':1})))
 hs=d['body']['hits']['hits']; r=next((h['_source']['record'] for h in hs if h['_source']['record'].get('naId')==na),None)
 print('\n',na, json.dumps(r,ensure_ascii=False,indent=2)[:7000] if r else 'none')
