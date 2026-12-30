from concurrent.futures import ThreadPoolExecutor,as_completed
import subprocess,glob,os,re
files=glob.glob('nara-samples/research-sampled/*.tif')
def one(f):
 out=f[:-4]
 p=subprocess.run(['tesseract',f,out,'--psm','6'],capture_output=True,text=True,timeout=180)
 return os.path.basename(f),p.returncode
with ThreadPoolExecutor(max_workers=3) as ex:
 for fut in as_completed([ex.submit(one,f) for f in files]): print('OCR',fut.result())
