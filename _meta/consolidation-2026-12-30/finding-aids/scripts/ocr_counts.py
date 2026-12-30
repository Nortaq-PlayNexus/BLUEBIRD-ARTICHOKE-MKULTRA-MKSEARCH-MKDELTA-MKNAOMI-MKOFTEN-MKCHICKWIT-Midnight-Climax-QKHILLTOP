import json,glob,re,collections,os
terms=['MKULTRA','MK-ULTRA','ARTICHOKE','BLUEBIRD','MKDELTA','MKNAOMI','MKOFTEN','MKCHICKWIT','MKSEARCH','CHATTER']
for na in [609243321,609243523,609243959,669706668]:
 files=glob.glob(f'nara-ocr/{na}-*.json'); counts=collections.Counter(); frames=collections.Counter()
 for p in files:
  d=json.load(open(p,encoding='utf8')); ds=d['response'].get('digitalObjects',[]); text=(ds[0].get('extractedText') or '') if ds else ''
  for term in terms:
   n=len(re.findall(r'(?i)'+re.escape(term),text))
   counts[term]+=n
   if n: frames[term]+=1
 print('NAID',na,'frames',len(files))
 for t in sorted(terms,key=lambda x:(-counts[x],x)): print(t,'occurrences',counts[t],'frames',frames[t])
