import sys, json, math, subprocess
sys.path.insert(0, '/workspace/lumi-art/promo')
from lumi_sim import *
from niveles_promo import LEVELS, TITLES
FPS = 30
OUT = '/workspace/lumi-art/promo/work/video.mp4'
fog = Fog(); S = sprites()
events = []        # (t, tipo) para el audio

def ease(x): x = max(0, min(1, x)); return x * x * (3 - 2 * x)

def fit_font(kind, txt, maxw, size):
    d = ImageDraw.Draw(Image.new('RGB', (1, 1)))
    while size > 20:
        f = font(kind, size)
        if d.textlength(txt, font=f) <= maxw: return f
        size -= 2
    return font(kind, size)

def head_level(n, tl):
    def fn(img):
        a = ease(tl / 0.45); dy = (1 - a) * 24
        lay = Image.new('RGBA', img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        spaced(d, (W / 2, 112 + dy), f'RECUERDO {n}', font('roboto', 34), C_CYAN + (int(255 * a),), track=9)
        img.alpha_composite(lay)
        text_glow(img, (W / 2, 196 + dy), TITLES[n], fit_font('corm', TITLES[n], 1000, 78), C_GOLD, blur=12, galpha=110, alpha=a)
    return fn

def bottom_brand(img, a=1.0):
    pass

def frame_out(proc, img):
    proc.stdin.write(img.convert('RGB').tobytes())

proc = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                         '-c:v', 'libx264', '-preset', 'slow', '-crf', '20', '-maxrate', '3500k', '-bufsize', '7000k',
                         '-pix_fmt', 'yuv420p', '-profile:v', 'high', '-level', '4.1', '-g', '60', '-movflags', '+faststart', OUT],
                        stdin=subprocess.PIPE)
T = 0.0; nframe = 0
prev = None
def emit(img, xfade_from=None, xa=0.0):
    global T, nframe
    if xfade_from is not None and xa > 0:
        img = Image.blend(img.convert('RGB'), xfade_from, xa)
    frame_out(proc, img); T += 1 / FPS; nframe += 1
    if nframe % 60 == 0: print('frame', nframe, f'{T:.1f}s', flush=True)
    return img

# ---------- 1) gancho ----------
INTRO = 3.6
f1 = font('corm', 80); f2 = font('cormi', 70)
big = S['big_normal'].resize((240, 240), Image.LANCZOS)
events.append((0.0, 'intro'))
for i in range(int(INTRO * FPS)):
    tl = i / FPS
    img = Image.fromarray(np.clip(fog.screen(T, 60), 0, 255).astype(np.uint8)).convert('RGBA')
    # viñeta
    a1 = ease(tl / 0.7) * (1 - ease((tl - 3.15) / 0.4))
    text_glow(img, (W / 2, 690), 'Las sombras borraron\nlos recuerdos del mundo.', f1, C_TEXT, glow=(120, 140, 220), blur=14, galpha=90, alpha=a1, spacing=18)
    a2 = ease((tl - 1.5) / 0.6) * (1 - ease((tl - 3.15) / 0.4))
    if a2 > 0:
        gl = glow_sprite(260 + 30 * math.sin(tl * 3), C_SPARK, ((0, 170), (0.35, 70), (1, 0)))
        lay = Image.new('RGBA', img.size, (0, 0, 0, 0))
        lay.alpha_composite(gl, (int(W / 2 - gl.width / 2), int(1130 - gl.height / 2)))
        bob = math.sin(tl * 5) * 8
        lay.alpha_composite(big, (int(W / 2 - 120), int(1130 - 120 + bob)))
        al = lay.split()[3].point(lambda v: int(v * a2)); lay.putalpha(al)
        img.alpha_composite(lay)
        text_glow(img, (W / 2, 1420), 'Pero queda una luz.', f2, C_GOLD, blur=12, galpha=130, alpha=a2)
    if tl > 1.5 and ('spark', ) not in [(e[1],) for e in events]: events.append((T, 'spark'))
    prev = emit(img).convert('RGB')

# ---------- 2) niveles ----------
order = [1, 8, 20, 28, 30]
for n in order:
    L = LEVELS[n]; sim = LevelSim(n, **L)
    lead, tail = 0.45, (0.55 if n != 30 else 0.2)
    xfade_src = prev
    t0 = T
    events.append((T, 'level'))
    nclose = 0
    def stickdir():
        if sim.done or sim.idx + 1 >= len(sim.cells): return (0, 0)
        (c0, r0), (c1, r1) = sim.cells[sim.idx], sim.cells[sim.idx + 1]
        return (c1 - c0, r1 - r0)
    total = lead + len(sim.cells) / sim.speed + tail
    k = 0
    while True:
        tl = k / FPS
        if tl >= lead: sim.step(1 / FPS)
        else: sim.t += 0; 
        while nclose < len(sim.closes):
            events.append((t0 + lead + sim.closes[nclose], 'close' if not (n == 30 and nclose == len(sim.closes) - 1 and sim.done) else 'win')); nclose += 1
        fld = render_field(sim, fog, T)
        img = compose(fld, fog, T, sim, head=head_level(n, tl), stick=stickdir())
        xa = max(0, 1 - tl / 0.3) if xfade_src is not None else 0
        prev = emit(img, xfade_src, xa).convert('RGB')
        k += 1
        if sim.done and tl >= lead + len(sim.cells) / sim.speed + tail: break
    if n == 30:
        # victoria: destello + destape completo (drawReveal) + estallido de luz desde el sol
        events.append((T, 'reveal'))
        REV = 3.4
        sunx, suny = FW * 0.5, FH * 0.43
        for i in range(int(REV * FPS)):
            tl = i / FPS
            sim.step(1 / FPS * (0.5 if tl < 0.35 else 1))
            rv = ease(tl / 0.9)
            fld = render_field(sim, fog, T, reveal=rv)
            # estallido
            g = ease(tl / 0.5) * (1 - ease((tl - 0.6) / 1.4))
            if g > 0:
                gl = glow_sprite(int(FW * (0.35 + 0.5 * ease(tl / 1.2))), (255, 240, 170), ((0, 230), (0.3, 120), (1, 0)))
                gl2 = gl.copy(); gl2.putalpha(gl.split()[3].point(lambda v: int(v * g)))
                fld.alpha_composite(gl2, (int(sunx - gl.width / 2), int(suny - gl.height / 2)))
            # banner estilo drawBanner
            ba = ease((tl - 0.7) / 0.4)
            if ba > 0:
                lay = Image.new('RGBA', fld.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
                y = FH * 0.80
                d.rounded_rectangle((40, y - 52, FW - 40, y + 52), 14, fill=(10, 12, 22, int(190 * ba)))
                d.text((FW / 2, y + 2), '¡Recuerdo recuperado!', font=font('roboto', 44), fill=(255, 220, 80, int(255 * ba)), anchor='mm')
                fld.alpha_composite(lay)
            img = compose(fld, fog, T, sim, head=head_level(n, 10), pct=sim.board.pct(), stick=(0, 0))
            prev = emit(img).convert('RGB')

# ---------- 3) cierre con logotipo ----------
events.append((T, 'end'))
END = 4.2
art = Image.open(f'{ART}/nivel30.png').convert('RGB')
bg = art.resize((1440, 1920), Image.LANCZOS)
win = S['big_win'].resize((230, 230), Image.LANCZOS)
fl = font('cinzelb', 230); ft = font('cormi', 64); fs = font('roboto', 32)
last_game = prev
for i in range(int(END * FPS)):
    tl = i / FPS
    z = 1.0 + 0.04 * tl / END
    cw, ch = int(1080 / z), int(1920 / z)
    x0 = (1440 - cw) // 2; y0 = (1920 - ch) // 2
    fr = bg.crop((x0, y0, x0 + cw, y0 + ch)).resize((W, H), Image.BILINEAR)
    arr = np.asarray(fr, np.float32)
    yy = np.linspace(0, 1, H)[:, None, None]
    dark = 0.25 + 0.55 * np.clip((yy - 0.35) / 0.45, 0, 1) * np.clip((1.0 - yy) / 0.1 + 0.6, 0, 1)
    arr = arr * (1 - dark) + np.array(C_BG, np.float32) * dark
    img = Image.fromarray(arr.astype(np.uint8)).convert('RGBA')
    a = ease((tl - 0.3) / 0.7)
    gl = glow_sprite(220, C_SPARK, ((0, 160), (0.4, 60), (1, 0)))
    lay = Image.new('RGBA', img.size, (0, 0, 0, 0))
    lay.alpha_composite(gl, (int(W / 2 - gl.width / 2), int(1020 - gl.height / 2)))
    lay.alpha_composite(win, (int(W / 2 - 115), int(1020 - 115 + math.sin(tl * 4) * 8)))
    lay.putalpha(lay.split()[3].point(lambda v: int(v * a)))
    img.alpha_composite(lay)
    text_glow(img, (W / 2, 1310), 'Lumi', fl, C_GOLD, glow=(255, 233, 74), blur=22, galpha=170, alpha=ease((tl - 0.5) / 0.7))
    text_glow(img, (W / 2, 1480), 'Devuelve la luz,\nrecuerdo a recuerdo.', ft, C_TEXT, glow=(255, 210, 90), blur=10, galpha=70, alpha=ease((tl - 1.2) / 0.7), spacing=10)
    ac = ease((tl - 1.9) / 0.6)
    if ac > 0:
        lay = Image.new('RGBA', img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        spaced(d, (W / 2, 1700), 'UN MUNDO DE RECUERDOS POR RECUPERAR', fs, C_CYAN + (int(255 * ac),), track=6)
        img.alpha_composite(lay)
    xa = max(0, 1 - tl / 0.5)
    prev = emit(img, last_game, xa).convert('RGB')

proc.stdin.close(); proc.wait()
json.dump({'dur': T, 'frames': nframe, 'events': events}, open('/workspace/lumi-art/promo/work/events.json', 'w'))
print('fin', T, nframe)
