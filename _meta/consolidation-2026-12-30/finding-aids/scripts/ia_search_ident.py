import json,urllib.parse
from urllib.request import Request,urlopen
queries=['identifier:CIA-RDP83-01042R000800010003-1','title:%22PROJECT%20BLUEBIRD%22%20AND%20identifier:cia-readingroom-document-00144900','identifier:CIA-RDP81-00261R000300050005-3']
for q in queries:
 u='https://archive.org/advancedsearch.php?'+urllib.parse.urlencode({'q':q,'fl[]':['identifier','title'],'rows':20,'output':'json'},doseq=True)
 with urlopen(Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=45) as r:j=json.load(r)
 print(q,j['response']['numFound'],j['response']['docs'][:20])
