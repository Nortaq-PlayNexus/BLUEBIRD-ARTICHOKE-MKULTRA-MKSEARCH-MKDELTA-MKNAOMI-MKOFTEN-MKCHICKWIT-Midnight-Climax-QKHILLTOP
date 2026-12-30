import csv,collections
c=collections.Counter()
with open('nara-ocr-hit-index.tsv',encoding='utf8') as f:
 for row in csv.DictReader(f,delimiter='\t'): c[row['naId']]+=1
print(c, sum(c.values()))
