from urllib.request import Request,urlopen
urls=['https://everydayconcerned.net/wp-content/uploads/2024/01/02-A-0846_Experimentation_Programs.pdf','https://www.chemtrailplanet.com/PDF/General%20Counsel%20of%20the%20Dept%20of%20Defense-WashingtonDC_Sept_20th_1977_CIA_non_consentual_HUMAN_EXPERIMENTATION.pdf','http://www.jar2.com/files/lulzsec/06_military_dod_nasa_misc_projects/memorandum_for_sec_defense_1977.pdf']
for u in urls:
 try:
  with urlopen(Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=45) as r:
   b=r.read(32);print(r.status,r.headers.get('Content-Type'),r.headers.get('Content-Length'),b[:16],r.geturl())
 except Exception as e: print(type(e).__name__,str(e),u)
