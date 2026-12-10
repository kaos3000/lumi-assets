"""Vista previa: vista_previa.mp4 (1280x720, 25 fps) + vista_previa.gif (bucle de lobby)."""
import sys, os, math, random, subprocess
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from multiprocessing import Pool
from lib import hx, glow, sparkle, rainbow, layer
from catalogo import SKINS, RAREZAS, RETRACT
from estela import draw_trail
from criaturas import particle
from gen_tienda import font, precio
OUT = '/workspace/lumi-art/aspectos'; W, H = 1280, 720; FPS = 25
BY = {s['id']: s for s in SKINS}

def load_bg():
    im = Image.open('/workspace/lumi-art/fondos/nivel18.png').convert('RGB')
    k = W / im.width; im = im.resize((W, int(im.height * k)), Image.LANCZOS)
    y0 = (im.height - H) // 2; im = im.crop((0, y0, W, y0 + H)).filter(ImageFilter.GaussianBlur(3))
    return Image.blend(im, Image.new('RGB', (W, H), (6, 7, 16)), 0.62).convert('RGBA')
BG = load_bg()

_SH = {}
def sheet(sid, name):
    k = (sid, name)
    if k not in _SH:
        im = Image.open(f'{OUT}/{sid}/{name}.png').convert('RGBA'); h = im.height
        _SH[k] = [im.crop((i * h, 0, i * h + h, h)) for i in range(im.width // h)]
    return _SH[k]
_PS = {}
def psprite(shape, col, ang):
    ab = int(ang % 360) // 30 * 30
    k = (shape, str(col), ab)
    if k not in _PS:
        sub = Image.new('RGBA', (512, 512), (0, 0, 0, 0))
        particle(sub, shape, 256, 256, 90, col if col != 'arcoiris' else '#FFFFFF', 1.0, ab)
        _PS[k] = sub.convert('RGBa').resize((96, 96), Image.LANCZOS).convert('RGBA')
    return _PS[k]

def paste_c(img, spr, x, y, size, alpha=1.0):
    s = spr.resize((max(1, int(size)), max(1, int(size))), Image.LANCZOS)
    if alpha < 0.999:
        s = s.copy(); s.putalpha(s.getchannel('A').point(lambda v: int(v * max(0, alpha))))
    img.alpha_composite(s, (int(x - s.width / 2), int(y - s.height / 2)))

# ---------------------------------------------------------------- escena A: rejilla de lobby
GRID_T = 6.0
def scene_grid(t, img):
    d = ImageDraw.Draw(img)
    d.text((W / 2, 46), 'ASPECTOS DE LUMI', font=font('cinzel', 40), fill=(255, 236, 170), anchor='mm')
    fi = int(t * 10)
    y = 100
    for r in ('normal', 'raro', 'epico', 'legendario'):
        lst = [s for s in SKINS if s['rareza'] == r]; c = hx(RAREZAS[r]['color'])
        d.text((40, y + 60), RAREZAS[r]['nombre'].upper(), font=font('cinzel', 22), fill=c, anchor='lm')
        x0 = 230; step = 170
        for i, s in enumerate(lst):
            fr = sheet(s['id'], 'lobby@2x'); f = fr[fi % len(fr)]
            cx = x0 + i * step + (6 - len(lst)) * step / 2
            glow(img, cx, y + 58, 70, c, 60, 20)
            paste_c(img, f, cx, y + 58, 138)
            d.text((cx, y + 128), s['nombre'], font=font('robotom', 15), fill=(235, 238, 250), anchor='mm')
        y += 150
    return img

# ---------------------------------------------------------------- escenas B: estela + captura
SCENE_T = 4.4; CELL = 26; MOVE_T = 3.0
def lane_path(y0, seed):
    rnd = random.Random(seed); pts = [(150, y0)]; x, y = 150, y0; up = True
    while x < 1080:
        x += rnd.choice((104, 130, 156)); pts.append((x, y))
        if x >= 1080: break
        y = y0 + (-1 if up else 1) * rnd.choice((26, 52)); up = not up; pts.append((x, y))
    return pts
def path_len(p): return sum(math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(p[:-1], p[1:]))
def cut(p, L):
    out = [p[0]]; acc = 0
    for a, b in zip(p[:-1], p[1:]):
        l = math.hypot(b[0] - a[0], b[1] - a[1])
        if acc + l >= L:
            k = (L - acc) / max(l, 1e-6); out.append((a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k)); return out
        out.append(b); acc += l
    return out

def emit_particles(skin, path, lane_seed):
    e = skin['estela']['particulas']
    if not e: return []
    rnd = random.Random(lane_seed); L = path_len(path); out = []
    n = int(e['porSegundo'] * MOVE_T)
    for i in range(n):
        ts = MOVE_T * (i + rnd.random()) / max(1, n)
        p = cut(path, L * ts / MOVE_T)[-1]
        life = rnd.uniform(*e['vidaSeg']); size = rnd.uniform(*e['tamCeldas']) * CELL; sp = rnd.uniform(*e['velCeldas']) * CELL
        a = rnd.uniform(0, math.tau)
        out.append(dict(t0=ts, p=p, life=life, size=size, vx=math.cos(a) * sp, vy=math.sin(a) * sp, g=e['gravedadCeldas'] * CELL,
                        col=e['colores'][i % len(e['colores'])], shape=e['forma'], spin=e['giroGradosSeg'], a0=rnd.uniform(0, 360)))
    return out

def draw_particles(img, parts, t):
    for q in parts:
        u = (t - q['t0']) / q['life']
        if u < 0 or u > 1: continue
        dt = t - q['t0']
        x = q['p'][0] + q['vx'] * dt; y = q['p'][1] + q['vy'] * dt + 0.5 * q['g'] * dt * dt
        col = q['col']
        if col == 'arcoiris': col = rainbow(q['a0'] / 360)
        paste_c(img, psprite(q['shape'], col, q['a0'] + q['spin'] * dt), x, y, q['size'] * 2.2, math.sin(math.pi * u) ** 0.7)

def capture_proc(img, skin, x, y, tt):
    """Captura procedural (normales y raros): destello + anillo + partículas extra."""
    c = skin['captura']; pe = c.get('particulasExtra') or {}
    if tt < 0 or tt > 1.0: return
    glow(img, x, y, 30 + 160 * tt, c['destello'], int(220 * (1 - tt) ** 2), int(80 * (1 - tt) ** 2))
    lay = layer(1); 
    R = 20 + 150 * (1 - (1 - tt) ** 3)
    ring = Image.new('RGBA', (int(2 * R + 20),) * 2, (0, 0, 0, 0))
    ImageDraw.Draw(ring).ellipse((10, 10, 10 + 2 * R, 10 + 2 * R), outline=hx(skin['glow'] if skin['glow'] != 'arcoiris' else '#FFFFFF', int(220 * (1 - tt))), width=max(2, int(8 * (1 - tt))))
    img.alpha_composite(ring.filter(ImageFilter.GaussianBlur(1.5)), (int(x - ring.width / 2), int(y - ring.height / 2)))
    if pe:
        rnd = random.Random(skin['id']); n = pe.get('cantidad', 20)
        for i in range(n):
            a = math.tau * i / n + rnd.random() * 0.4; sp = rnd.uniform(*pe['velCeldas']) * CELL; life = rnd.uniform(*pe['vidaSeg'])
            u = tt / life
            if u > 1: continue
            px = x + math.cos(a) * sp * tt; py = y + math.sin(a) * sp * tt + 0.5 * pe['gravedadCeldas'] * CELL * tt * tt
            col = pe['colores'][i % len(pe['colores'])]
            if col == 'arcoiris': col = rainbow(i / n)
            paste_c(img, psprite(pe['forma'], col, a * 57 + tt * pe.get('giroGradosSeg', 0)), px, py, rnd.uniform(*pe['tamCeldas']) * CELL * 2.2, 1 - u)

SCENES = [('Normales', ['clasico', 'brote', 'rocio'], 'normal'), ('Normales', ['farol', 'burbuja', 'diente_leon'], 'normal'),
          ('Raros', ['aurora', 'luna', 'rosa'], 'raro'), ('Raros', ['violeta', 'brasa_azul', 'arcoiris'], 'raro'),
          ('Épicos', ['estrella_fugaz', 'colibri', 'mariposa_vitral', 'medusa'], 'epico'),
          ('Legendarios', ['fenix_alba', 'dragon_luz', 'ciervo_estelar'], 'legendario')]
LANES = {}
for si, (_, ids, _) in enumerate(SCENES):
    n = len(ids); ys = [H / 2 + (i - (n - 1) / 2) * (150 if n == 4 else 185) + 30 for i in range(n)]
    for li, sid in enumerate(ids):
        p = lane_path(ys[li], si * 10 + li)
        LANES[(si, li)] = (p, emit_particles(BY[sid], p, si * 10 + li))

def scene_lanes(si, t, img):
    title, ids, rar = SCENES[si]; c = hx(RAREZAS[rar]['color'])
    d = ImageDraw.Draw(img)
    d.text((40, 40), title.upper(), font=font('cinzel', 34), fill=c, anchor='lm')
    d.text((40 + d.textlength(title.upper(), font=font('cinzel', 34)) + 20, 42), RAREZAS[rar]['obtener'], font=font('robotom', 18), fill=(200, 205, 230), anchor='lm')
    for li, sid in enumerate(ids):
        s = BY[sid]; path, parts = LANES[(si, li)]; L = path_len(path)
        retract = (si == 0 and li == 0)
        y0 = path[0][1]
        d.text((150, y0 - 78), s['nombre'], font=font('roboto', 20), fill=(255, 255, 255), anchor='lm')
        d.text((150 + d.textlength(s['nombre'], font=font('roboto', 20)) + 12, y0 - 77), precio(s), font=font('robotom', 16), fill=c, anchor='lm')
        lane = layer(1).resize((W, H))
        if retract:
            # avanza 2 s y luego se repliega (estela en el naranja reservado #FF963C)
            if t < 2.0: frac = t / 2.0 * 0.75; col = None
            else: frac = max(0, 0.75 - (t - 2.0) / 1.6 * 0.75); col = RETRACT
            pts = cut(path, L * frac); head = pts[-1]
            if frac > 0.002: draw_trail(lane, pts, CELL, s, t, color_override=col)
            img.alpha_composite(lane)
            if col: d.text((head[0] + 50, head[1] - 40), 'Replegando…', font=font('roboto', 18), fill=(255, 170, 80), anchor='lm')
            frames = sheet(sid, 'movimiento'); f = frames[int(t * 12 * (1.35 if col else 1)) % len(frames)]
            paste_c(img, f, head[0], head[1], CELL * 3.2)
            continue
        if t < MOVE_T:
            pts = cut(path, L * t / MOVE_T); head = pts[-1]
            draw_trail(lane, pts, CELL, s, t)
            img.alpha_composite(lane); draw_particles(img, parts, t)
            frames = sheet(sid, 'movimiento'); f = frames[int(t * 12) % len(frames)]
            paste_c(img, f, head[0], head[1], CELL * 3.2)
        else:
            tt = t - MOVE_T; head = path[-1]
            # zona capturada
            fade = max(0, 1 - tt / 1.2)
            poly = path + [(path[-1][0], y0 + 62), (path[0][0], y0 + 62)]
            zl = layer(1).resize((W, H)); gc = s['glow'] if s['glow'] != 'arcoiris' else '#FFFFFF'
            ImageDraw.Draw(zl).polygon(poly, fill=hx(gc, int(30 + 90 * fade)))
            img.alpha_composite(zl)
            if fade > 0:
                draw_trail(lane, path, CELL, s, t); lane.putalpha(lane.getchannel('A').point(lambda v: int(v * fade))); img.alpha_composite(lane)
            draw_particles(img, parts, t)
            frames = sheet(sid, 'idle'); f = frames[int(t * 10) % len(frames)]
            paste_c(img, f, head[0], head[1], CELL * 3.2)
            cx = (path[0][0] + path[-1][0]) / 2; cy = y0 + 20
            if s['captura']['tipo'] == 'sprite':
                cf = sheet(sid, 'captura'); k = int(tt * 24)
                if k < len(cf): paste_c(img, cf[k], head[0], head[1], s['captura']['tamCeldas'] * CELL * 0.75)
            else:
                capture_proc(img, s, head[0], head[1], tt)
    return img

TOTAL = GRID_T + SCENE_T * len(SCENES)
def frame(i):
    t = i / FPS; img = BG.copy()
    if t < GRID_T: img = scene_grid(t, img); local = t; dur = GRID_T
    else:
        si = int((t - GRID_T) // SCENE_T); local = (t - GRID_T) - si * SCENE_T; dur = SCENE_T
        img = scene_lanes(si, local, img)
    # fundidos
    k = min(1, local / 0.3, (dur - local) / 0.3)
    if k < 1: img = Image.blend(Image.new('RGBA', (W, H), (0, 0, 0, 255)), img, max(0, k))
    return img.convert('RGB').tobytes()

if __name__ == '__main__':
    N = int(TOTAL * FPS)
    ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                           '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '20', '-preset', 'medium', '-movflags', '+faststart', f'{OUT}/vista_previa.mp4'], stdin=subprocess.PIPE)
    with Pool(8) as p:
        for b in p.imap(frame, range(N), chunksize=4): ff.stdin.write(b)
    ff.stdin.close(); ff.wait()
    # GIF: bucle perfecto de 12 fotogramas de lobby (1,2 s a 10 fps), 640x360
    frames = []
    for j in range(12):
        im = scene_grid(j / 10, BG.copy()).convert('RGB').resize((640, 360), Image.LANCZOS)
        frames.append(im.quantize(colors=255, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.FLOYDSTEINBERG))
    frames[0].save(f'{OUT}/vista_previa.gif', save_all=True, append_images=frames[1:], duration=100, loop=0, optimize=True)
    print('ok', N)
