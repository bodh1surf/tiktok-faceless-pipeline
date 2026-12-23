import sys,glob
from PIL import Image
v,cols=sys.argv[1],int(sys.argv[2]); fs=sorted(glob.glob(f'/tmp/dm/{v}/prev_*.png')); ims=[Image.open(f) for f in fs]; w,h=ims[0].size; sc=480/w if w>h else 300/w
tw,th=int(w*sc),int(h*sc); rows=(len(ims)+cols-1)//cols; sh=Image.new('RGB',(tw*cols,th*rows))
for i,im in enumerate(ims): sh.paste(im.resize((tw,th)),((i%cols)*tw,(i//cols)*th))
sh.save(f'/tmp/dm/{v}_sheet.jpg',quality=80)
