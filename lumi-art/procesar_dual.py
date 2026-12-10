#!/usr/bin/env python3
# Doble formato: python3 procesar_dual.py NN:x ...  (raw/nivelNN_raw.jpg 1280x720)
# vertical: ventana 540x720 en x -> Real-ESRGAN x4plus -> Lanczos 1536x2048 -> fondos/
# horizontal: 1280x720 completo -> x4plus -> Lanczos 2560x1440 -> fondos_tv/
import sys,subprocess,os
from PIL import Image,ImageFilter
ESR='/workspace/tools/realesrgan/realesrgan-ncnn-vulkan'
def up(src,dst,size):
    o='/tmp/up_'+os.path.basename(dst)+'.png'
    r=subprocess.run([ESR,'-i',src,'-o',o,'-n','realesrgan-x4plus','-s','4','-m','/workspace/tools/realesrgan/models'],capture_output=True)
    im=Image.open(o if r.returncode==0 and os.path.exists(o) else src).convert('RGB')
    print(dst,'ESRGAN' if r.returncode==0 else 'FALLO->Lanczos',im.size,flush=True)
    im=im.resize(size,Image.LANCZOS).filter(ImageFilter.UnsharpMask(0.8,35,2))
    im.save(dst+'.png',optimize=True); im.save(dst+'.webp','WEBP',quality=85,method=6)
for s in sys.argv[1:]:
    n,x=s.split(':'); x=int(x); src=f'raw/nivel{n}_raw.jpg'
    w=f'/tmp/win{n}.png'; Image.open(src).crop((x,0,x+540,720)).save(w)
    up(w,f'fondos/nivel{n}',(1536,2048))
    up(src,f'fondos_tv/nivel{n}',(2560,1440))
