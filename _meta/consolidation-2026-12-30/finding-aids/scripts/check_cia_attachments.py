from urllib.request import Request,urlopen
from urllib.error import HTTPError
import csv
with open('source-originals-manifest.tsv',encoding='utf-8') as f:
 for row in csv.DictReader(f,delimiter='\t'):
  if row['category'].startswith('CIA'):
   u=row['official_attachment_url']
   try:
    with urlopen(Request(u,headers={'User-Agent':'Mozilla/5.0 archival research'}),timeout=45) as r:
     b=r.read(16); print(row['filename'],r.status,r.headers.get('Content-Type'),len(b),b[:8],r.geturl())
   except Exception as e: print(row['filename'],type(e).__name__,str(e))
