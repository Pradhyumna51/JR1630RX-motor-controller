from pathlib import Path
import pillow_heif, hashlib
from PIL import Image,ImageDraw,ImageOps
pillow_heif.register_heif_opener()
d=Path('research/extracted')
sheet=Image.new('RGB',(1320,1200))
with open('research/new_photos.tsv','w') as out:
 for i,p in enumerate(sorted(Path('evidence').glob('*.HEIC'))[13:]):
  im=ImageOps.exif_transpose(Image.open(p)); n=p.stem[-2:]
  print(p,im.size,hashlib.sha256(p.read_bytes()).hexdigest(),sep='\t',file=out)
  im.save(d/(n+'.jpeg'),quality=98,subsampling=0)
  im.thumbnail((310,275));x=i%4*330;y=i//4*300;sheet.paste(im,(x,y));ImageDraw.Draw(sheet).text((x,y+276),n,fill='white')
sheet.save(d/'new_index.jpeg',quality=92)

