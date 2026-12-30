from PIL import Image
for f in ['nara-samples/f3-0001.tif','nara-samples/f4-0001.tif','nara-samples/f6-0001.tif']:
 im=Image.open(f)
 print(f, im.size, im.mode, im.info)
