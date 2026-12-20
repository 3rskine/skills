"""Make a same-version contact sheet from actual rendered slides."""
from pathlib import Path
from PIL import Image, ImageOps, ImageDraw
D=Path(__file__).parent
w,h=560,315; gap=16; label=30
im=Image.new('RGB',(gap+2*(w+gap),gap+5*(h+label+gap)), '#E5E9E2');draw=ImageDraw.Draw(im)
for i in range(10):
    img=Image.open(D/'render-final'/f'slide-{i+1}.png').convert('RGB');img=ImageOps.contain(img,(w,h));x=gap+i%2*(w+gap);y=gap+i//2*(h+label+gap);im.paste(img,(x,y));draw.text((x,y+h+5),f'S{i+1:02}',fill='#15332D')
im.save(D/'Preview.png',optimize=True)
