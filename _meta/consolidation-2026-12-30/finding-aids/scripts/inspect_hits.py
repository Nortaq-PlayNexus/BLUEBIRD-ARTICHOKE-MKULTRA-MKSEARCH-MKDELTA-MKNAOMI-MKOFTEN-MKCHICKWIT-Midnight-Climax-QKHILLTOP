import json,glob,os,re
for na,oid in [(609243321,609243388),(609243321,609243442),(609243321,609243512),(609243321,609243522),(609243523,609243580),(609243523,609243582),(609243523,609243568)]:
 p=f'nara-ocr/{na}-{oid}.json'; d=json.load(open(p,encoding='utf8')); text=d['response']['digitalObjects'][0].get('extractedText') or ''
 print('\n###',na,oid,d['filename'],'len',len(text))
 for term in ['BLUEBIRD','ARTICHOKE','MKULTRA','MKNAOMI','MKDELTA']:
  pos=text.upper().find(term)
  if pos>=0: print('TERM',term,'\n',text[max(0,pos-450):pos+1100].replace('\n',' '));
