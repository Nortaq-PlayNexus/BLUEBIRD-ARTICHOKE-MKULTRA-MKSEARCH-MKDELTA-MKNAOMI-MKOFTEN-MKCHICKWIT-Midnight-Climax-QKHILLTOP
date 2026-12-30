import json,urllib.request,urllib.parse
terms=['"MKOFTEN"','"MKCHICKWIT"','"MKSEARCH"','"MKDELTA"','"MKNAOMI"','"MKULTRA"','"PROJECT MKULTRA"','"PROJECT ARTICHOKE"','"PROJECT BLUEBIRD"','"PROJECT CHATTER"','"MK-ULTRA"']
for t in terms:
 d=json.load(urllib.request.urlopen('https://catalog.archives.gov/proxy/records/search?'+urllib.parse.urlencode({'q':t,'page':1})))
 hs=d['body']['hits']['hits']; print(t,d['body']['hits']['total']['value'],[h['_source']['record'].get('title') for h in hs[:5]])
