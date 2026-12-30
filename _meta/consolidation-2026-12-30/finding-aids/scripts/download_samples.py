from concurrent.futures import ThreadPoolExecutor,as_completed
import urllib.request,os
os.makedirs('nara-samples/research-sampled',exist_ok=True)
rows=[]
for line in open('research_urls.txt',encoding='utf-16'):
 p=line.strip().split(' ',3)
 if len(p)==4: rows.append((int(p[0]),p[1],p[3]))
def one(x):
 i,name,url=x; path='nara-samples/research-sampled/'+name
 if not os.path.exists(path) or os.path.getsize(path)<200000:
  urllib.request.urlretrieve(url,path)
 return i,os.path.getsize(path)
with ThreadPoolExecutor(max_workers=5) as ex:
 for fut in as_completed([ex.submit(one,x) for x in rows]): print('DONE',fut.result())
