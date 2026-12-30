from PIL import Image,ImageOps,ImageEnhance,ImageFilter
import os
for base in ['f3-0001','f4-0001','f6-0001']:
 f='nara-samples/'+base+'.tif'; im=Image.open(f).convert('L')
 # crops are document info block roughly y 650-3000? keep whole threshold
 for name, crop in [('full',im),('mid',im.crop((0,900,im.width,3000))),('top',im.crop((0,0,im.width,2600)))]:
  crop=ImageOps.autocontrast(crop)
  crop=crop.point(lambda p: 255 if p>190 else 0)
  out='nara-samples/'+base+'-'+name+'.png'; crop.save(out)
