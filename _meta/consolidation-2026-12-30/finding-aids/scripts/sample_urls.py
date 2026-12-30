import json,urllib.request,urllib.parse,os
na=669706668
d=json.load(urllib.request.urlopen('https://catalog.archives.gov/proxy/records/search?'+urllib.parse.urlencode({'q':str(na),'page':1})))
r=next(h['_source']['record'] for h in d['body']['hits']['hits'] if h['_source']['record'].get('naId')==na)
os.makedirs('nara-samples/research-sampled',exist_ok=True)
idxs=[1,10,20,30,40,50,60,70,80,90,100,110,120,130,140,150,160,162]
for i in idxs:
 o=r['digitalObjects'][i-1]
 print(i,o['objectFilename'],o['objectFileSize'],o['objectUrl'])
