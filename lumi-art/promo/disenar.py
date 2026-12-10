import sys; sys.path.insert(0, '/workspace/lumi-art/promo')
from lumi_sim import *
from niveles_promo import LEVELS
fog = Fog()
ims = []
for n, L in LEVELS.items():
    s = LevelSim(n, **L)
    p0 = s.board.pct()
    frames = 0
    while not s.done: s.step(1/30); frames += 1
    for _ in range(10): s.step(1/30)
    print(n, 'pre %.0f%% -> fin %.0f%%' % (p0*100, s.board.pct()*100), 'ruta %d celdas %.1fs' % (len(s.cells), frames/30), 'cierres', ['%.2f' % c for c in s.closes])
    im = render_field(s, fog, s.t).convert('RGB').resize((260, 347)); ims.append(im)
sheet = Image.new('RGB', (len(ims)*270, 357), (20, 20, 30))
for i, im in enumerate(ims): sheet.paste(im, (5 + i*270, 5))
sheet.save('/tmp/diseno.png')
