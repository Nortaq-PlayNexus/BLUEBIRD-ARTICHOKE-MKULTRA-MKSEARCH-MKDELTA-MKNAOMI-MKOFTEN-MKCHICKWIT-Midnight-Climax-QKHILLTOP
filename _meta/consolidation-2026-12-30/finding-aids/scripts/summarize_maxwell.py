import csv,collections
rows=[]
with open('maxwell-ocr-files.tsv',encoding='utf-16') as f:
 for line in f:
  a=line.rstrip('\n').split('\t')
  if len(a)==4 and a[0].isdigit(): rows.append(a)
print(collections.Counter(r[0] for r in rows))
print('pdfs', [r for r in rows if r[2].endswith('.pdf')])
