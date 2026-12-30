import json,urllib.parse
from urllib.request import Request,urlopen
queries=['title:%22ARTICHOKE,%20PROPOSED%20RESEARCH%22','title:%22MEETING%20ON%20PROJECT%20BLUEBIRD%22','title:%22CIA%20INTEREST%20IN%20PROJECT%20BLUEBIRD%22','title:%22PROJECT%20BLUEBIRD%22','title:%22DESCRIPTION%20OF%20NEWLY%20DISCOVERED%20PROJECT%20ARTICHOKE%22']
for q in queries:
 u='https://archive.org/advancedsearch.php?'+urllib.parse.urlencode({'q':q,'fl[]':['identifier','title'],'rows':50,'output':'json'},doseq=True)
 try:
  with urlopen(Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=45) as r:j=json.load(r)
  print('\n',q,j['response']['numFound'])
  for d in j['response']['docs'][:20]:print(d)
 except Exception as e:print(type(e).__name__,str(e))
