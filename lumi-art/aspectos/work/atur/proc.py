import glob,os,colorsys
from PIL import Image
from rembg import remove,new_session
import numpy as np
A=os.environ['A'];s=new_session('isnet-general-use')
os.makedirs('para_assets/aturdido',exist_ok=True)
def fin(im,n):
  bb=im.getbbox();im=im.crop(bb);w,h=im.size;S=max(w,h)
  sq=Image.new('RGBA',(S,S));sq.paste(im,((S-w)//2,(S-h)//2))
  o=Image.new('RGBA',(384,384));t=sq.resize((378,378),Image.LANCZOS);o.paste(t,(3,3))
  o.save(f'{n}/aturdido.png');o.save(f'para_assets/aturdido/{n}.webp',quality=90,method=6)
  a=np.array(o).reshape(-1,4);a=a[a[:,3]>200][:,:3]/255.
  hs=np.array([colorsys.rgb_to_hsv(*p) for p in a[::7]]);m=(hs[:,1]>.45)&(hs[:,2]>.4)
  print(n,'naranja%%=%.1f'%(100*np.mean(m&(hs[:,0]*360>=12)&(hs[:,0]*360<=40))))
fin(Image.open('/workspace/lumi/app/src/main/res/drawable-nodpi/lumi_atrapada.webp').convert('RGBA'),'clasico')
for l in open('work/atur/map.txt'):
  n,h=l.split();f=glob.glob(f'{A}/{h}*')[0]
  im=remove(Image.open(f).convert('RGB'),session=s)
  im.save(f'work/atur/{n}_cut.png');fin(im,n)
