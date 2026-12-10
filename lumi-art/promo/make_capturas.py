import sys, math
sys.path.insert(0, '/workspace/lumi-art/promo')
from lumi_sim import *
OUTD = '/workspace/lumi-art/promo'
fog = Fog()
CAPS = [
 dict(n=5, stage=4, goal=75, time0=121, score0=4870, seed=5, obstacles=[(8, 40, 4, 4)],
      enemies=[('ember', (10, 56)), ('ember', (34, 52))], keep=[(10, 56), (34, 52)], sparks=0,
      pre=[[(20, 0), (20, 34), (47, 34)]], route=[(20, 34), (20, 47), (6, 47)], stop=26, stick=(-1, 0),
      head='Encierra las sombras.\nLibera la luz.'),
 dict(n=10, stage=9, goal=77, time0=104, score0=12940, seed=10, obstacles=[(34, 50, 5, 3), (8, 50, 3, 5)],
      enemies=[('moth', (41, 38)), ('ember', (22, 54))], keep=[(41, 38), (22, 54)], sparks=1,
      pre=[[(0, 18), (47, 18)], [(0, 44), (16, 44), (16, 18)]], route=[(16, 44), (30, 44), (30, 26)], stop=26, stick=(0, -1),
      head='Cada zona que cierras\ndestapa un recuerdo.'),
 dict(n=16, stage=15, goal=78, time0=96, score0=27310, seed=16, obstacles=[(36, 34, 4, 4), (6, 34, 5, 3), (24, 50, 4, 4), (40, 54, 3, 5)],
      enemies=[('ember', (8, 46)), ('moth', (36, 50)), ('ember', (20, 58))], keep=[(8, 46), (36, 50), (20, 58)], sparks=1,
      pre=[[(47, 28), (14, 28), (14, 0)], [(0, 54), (16, 54), (16, 63)]], route=[(14, 28), (14, 40), (34, 40)], stop=24, stick=(1, 0),
      head='Cada recuerdo\nespera volver.'),
 dict(n=23, stage=22, goal=80, time0=88, score0=44120, seed=23, obstacles=[(6, 30, 4, 4), (10, 50, 4, 3), (22, 46, 5, 4), (4, 58, 4, 3), (38, 52, 4, 5)],
      enemies=[('moth', (12, 44)), ('ember', (30, 58)), ('ember', (16, 36))], keep=[(12, 44), (30, 58), (16, 36)], sparks=2,
      pre=[[(0, 22), (47, 22)], [(47, 44), (32, 44), (32, 22)]], route=[(32, 30), (20, 30), (20, 22)], stop=15, stick=(-1, 0),
      head='Esquiva las sombras.\nTraza tu camino.'),
 dict(n=27, stage=26, goal=81, time0=79, score0=63480, seed=27, obstacles=[(30, 52, 4, 4), (6, 50, 4, 4), (16, 57, 5, 3), (38, 52, 3, 5), (13, 38, 4, 3)],
      enemies=[('ember', (12, 44)), ('moth', (24, 50)), ('ember', (34, 58))], keep=[(12, 44), (24, 50), (34, 58)], sparks=2,
      pre=[[(0, 16), (47, 16)], [(47, 46), (28, 46), (28, 16)], [(0, 30), (10, 30), (10, 16)]], route=[(10, 30), (22, 30), (22, 40)], stop=18, stick=(0, 1),
      head='Una pequeña luz contra\ntodo un reino de sombras.'),
]
def headline(txt):
    def fn(img):
        d = ImageDraw.Draw(img)
        spaced(d, (W / 2, 52), 'LUMI', font('cinzel', 34), C_GOLD + (230,), track=10)
        text_glow(img, (W / 2, 178), txt, font('corm', 74), C_TEXT, glow=(255, 210, 90), blur=12, galpha=70, spacing=6)
    return fn
paths = []
for i, C in enumerate(CAPS, 1):
    C = dict(C); n = C.pop('n'); stop = C.pop('stop'); stick = C.pop('stick'); head = C.pop('head')
    sim = LevelSim(n, speed=20, **C)
    T = 7.3 + i
    while sim.idx < stop and not sim.done: sim.step(1 / 30)
    # dejar morir partículas/flash viejos pero conservar el estado
    sim.flashT = 0; sim.parts = []; sim.popups = []
    for e, k in zip(sim.enemies, C['keep']): e['x'], e['y'] = k[0] + 0.5, k[1] + 0.5
    fld = render_field(sim, fog, T)
    img = compose(fld, fog, T, sim, head=headline(head), stick=stick)
    p = f'{OUTD}/captura{i:02d}.png'
    img.convert('RGB').save(p, optimize=True); paths.append(p)
    print(p, n, '%.0f%%' % (sim.board.pct() * 100))
# hoja de capturas
th = [Image.open(p).resize((360, 640), Image.LANCZOS) for p in paths]
sheet = Image.new('RGB', (len(th) * 380 + 20, 700), (27, 21, 48))
d = ImageDraw.Draw(sheet)
for j, t in enumerate(th):
    sheet.paste(t, (20 + j * 380, 20)); d.text((20 + j * 380 + 180, 680), f'Captura {j + 1:02d}', font=font('roboto', 26), fill=(255, 233, 74), anchor='mm')
sheet.save(f'{OUTD}/hoja_capturas.png', optimize=True)
