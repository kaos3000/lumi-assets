import sys; sys.path.insert(0,'.')
from criaturas import *; from catalogo import SKINS
from lib import down
ids = sys.argv[1].split(',')
cells=[]
for s in SKINS:
    if s['id'] not in ids: continue
    for mode in ('idle','move','lobby'):
        cells.append(down(draw(s, mode, 0.15), 192))
W=len(cells)*196
sheet=Image.new('RGBA',(W,196),(24,26,44,255))
for i,c in enumerate(cells): sheet.alpha_composite(c,(2+i*196,2))
sheet.save(('/workspace/lumi-art/aspectos/work/'+sys.argv[2]+'.png'))
