import sys
from PIL import Image,ImageDraw,ImageFont
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',30)
a,c=int(sys.argv[1]),sys.argv[2]
def hoja(d,tw,th,out):
    W=5*(tw+32);im=Image.new('RGB',(W,th+90),'#1B1530');dr=ImageDraw.Draw(im)
    for i,n in enumerate(range(a,a+5)):
        t=Image.open(f'{d}/nivel{n}.png').convert('RGB');print(d,n,t.size)
        x=16+i*(tw+32);im.paste(t.resize((tw,th),Image.LANCZOS),(x,16))
        dr.text((x+tw//2,th+50),f'Nivel {n}',fill='#FFE94A',font=f,anchor='mm')
    im.save(out)
hoja('fondos',384,512,f'fondos/hoja_cap{c}.png')
hoja('fondos_tv',512,288,f'fondos_tv/hoja_cap{c}_tv.png')
