import sys; from PIL import Image, ImageDraw
from catalogo import SKINS
OUT='/workspace/lumi-art/aspectos'
ids=sys.argv[1].split(','); fname=sys.argv[2]; sheet=sys.argv[3] if len(sys.argv)>3 else 'lobby'
rows=[]
for sid in ids:
    im=Image.open(f'{OUT}/{sid}/{sheet}.png'); n=im.width//im.height; h=im.height
    bg=Image.new('RGBA',im.size,(20,22,40,255))
    # mitad inferior en damero para ver el alfa
    d=ImageDraw.Draw(bg)
    for x in range(0,im.width,16):
        for y in range(h//2,h,16):
            if (x//16+y//16)%2: d.rectangle((x,y,x+15,y+15),fill=(200,200,200,255))
            else: d.rectangle((x,y,x+15,y+15),fill=(150,150,150,255))
    bg.alpha_composite(im); rows.append(bg)
W=max(r.width for r in rows); out=Image.new('RGBA',(W,sum(r.height+4 for r in rows)),(0,0,0,255)); y=0
for r in rows: out.paste(r,(0,y)); y+=r.height+4
out.save(f'{OUT}/work/{fname}.png')
