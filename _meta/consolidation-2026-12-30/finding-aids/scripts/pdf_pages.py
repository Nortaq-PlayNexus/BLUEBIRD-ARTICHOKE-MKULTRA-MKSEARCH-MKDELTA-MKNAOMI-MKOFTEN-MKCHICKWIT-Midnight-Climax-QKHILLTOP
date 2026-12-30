import subprocess
for p in [9,10,11,12,13,14,15,16,17,18,19,20,21,22]:
 r=subprocess.run(['pdftotext','-f',str(p),'-l',str(p),'-layout','cia-senate-mkultra.pdf','-'],capture_output=True,text=True,encoding='utf8',errors='replace')
 s=' '.join(r.stdout.split())
 print(p,s[:170])
