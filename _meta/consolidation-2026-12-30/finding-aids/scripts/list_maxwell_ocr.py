import json,glob,collections
hits=[]
for p in glob.glob('nara-ocr/*.json'):
    try:
        d=json.load(open(p,encoding='utf8'))
        text=((d.get('response',{}).get('digitalObjects') or [{}])[0].get('extractedText') or '')
    except Exception:
        continue
    if 'maxwell' in text.lower():
        hits.append((d.get('naId'),d.get('objectId'),d.get('filename'),text.lower().count('maxwell')))
print('count',len(hits),'occurrences',sum(x[3] for x in hits))
for row in hits:
    print(*row,sep='\t')
