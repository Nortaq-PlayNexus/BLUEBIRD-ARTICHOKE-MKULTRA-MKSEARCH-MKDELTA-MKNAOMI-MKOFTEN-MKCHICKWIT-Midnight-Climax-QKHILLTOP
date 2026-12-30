import json, urllib.request, urllib.parse
for page in range(1,5):
    url='https://catalog.archives.gov/proxy/records/search?'+urllib.parse.urlencode({'q':'MKULTRA','page':page})
    with urllib.request.urlopen(url) as f: data=json.load(f)
    hits=data['body']['hits']['hits']
    if page==1: print('TOTAL',data['body']['hits']['total']['value'])
    print('\nPAGE',page,'N',len(hits))
    for h in hits:
        r=h['_source']['record']; ans=r.get('ancestors',[])
        print(json.dumps({
          'naId':r.get('naId'),'title':r.get('title'),'level':r.get('levelOfDescription'),
          'access':r.get('accessRestriction',{}).get('status'),
          'use':r.get('useRestriction',{}).get('status'),
          'objects':len(r.get('digitalObjects',[])),
          'ancestors':[(a.get('levelOfDescription'),a.get('naId'),a.get('title')) for a in ans]
        },ensure_ascii=False))
