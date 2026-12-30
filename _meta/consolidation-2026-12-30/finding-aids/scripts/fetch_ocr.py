from concurrent.futures import ThreadPoolExecutor,as_completed
import json,urllib.request,urllib.parse,os,time,re
records=[609243321,609243523,609243959,669706668]
os.makedirs('nara-ocr',exist_ok=True)
def get_record(na):
 d=json.load(urllib.request.urlopen('https://catalog.archives.gov/proxy/records/search?'+urllib.parse.urlencode({'q':str(na),'page':1}),timeout=60))
 return next(h['_source']['record'] for h in d['body']['hits']['hits'] if h['_source']['record'].get('naId')==na)
all_tasks=[]
for na in records:
 r=get_record(na); print('RECORD',na,r['title'],'OBJECTS',len(r.get('digitalObjects',[])))
 for o in r.get('digitalObjects',[]): all_tasks.append((na,o['objectId'],o['objectFilename']))
def fetch(task):
 na,oid,fn=task; path=f'nara-ocr/{na}-{oid}.json'
 if os.path.exists(path) and os.path.getsize(path)>100:
  return task,'cached'
 url=f'https://catalog.archives.gov/proxy/extractedText/{na}?objectId={urllib.parse.quote(str(oid))}'
 err=''
 for attempt in range(3):
  try:
   req=urllib.request.Request(url,headers={'Accept':'application/json','User-Agent':'archival-research/1.0'})
   with urllib.request.urlopen(req,timeout=90) as resp: data=json.load(resp)
   with open(path,'w',encoding='utf8') as f: json.dump({'naId':na,'objectId':oid,'filename':fn,'response':data},f,ensure_ascii=False)
   return task,'ok'
  except Exception as e:
   err=str(e); time.sleep(0.5*(attempt+1))
 return task,'ERR '+err
counts={}
with ThreadPoolExecutor(max_workers=12) as ex:
 futures=[ex.submit(fetch,t) for t in all_tasks]
 for i,f in enumerate(as_completed(futures),1):
  task,status=f.result(); counts[status]=counts.get(status,0)+1
  if i%50==0 or status.startswith('ERR'): print(i,'/',len(futures),status,task)
print('DONE',counts)
# identify keyword-bearing OCR frames
terms=re.compile(r'(?i)\b(?:MKULTRA|MK-ULTRA|ARTICHOKE|BLUEBIRD|MKDELTA|MKNAOMI|MKOFTEN|MKCHICKWIT|MKSEARCH|CHATTER)\b')
with open('nara-ocr/hits.txt','w',encoding='utf8') as out:
 for na,oid,fn in all_tasks:
  p=f'nara-ocr/{na}-{oid}.json'
  if not os.path.exists(p): continue
  try:
   data=json.load(open(p,encoding='utf8'))['response']
   text=((data.get('digitalObjects') or [{}])[0].get('extractedText') or '')
  except Exception: continue
  ms=list(terms.finditer(text))
  if ms:
   out.write(f'NAID {na} OBJECT {oid} FILE {fn} MATCHES {len(ms)} URL https://catalog.archives.gov/id/{oid}\n')
   for m in ms[:5]: out.write(text[max(0,m.start()-220):min(len(text),m.end()+350)].replace('\n',' ')+'\n')
print('HITS WRITTEN')
