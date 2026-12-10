"""vista_direcciones.mp4: dragón nuevo + criaturas moviéndose en las 4 direcciones (regla de transición del LEEME)."""
import sys, os, math, subprocess
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
from PIL import Image, ImageDraw
from multiprocessing import Pool
from lib import hx, glow, layer
from catalogo import SKINS, RAREZAS
from estela import draw_trail
from gen_tienda import font, precio
from gen_preview import load_bg, paste_c
OUT = '/workspace/lumi-art/aspectos'; W, H = 1280, 720; FPS = 25
BY = {s['id']: s for s in SKINS}
BG = load_bg()
_SH = {}
def sheet(sid, name):
    k = (sid, name)
    if k not in _SH:
        p = f'{OUT}/{sid}/{name}.png'
        if not os.path.exists(p): _SH[k] = None
        else:
            im = Image.open(p).convert('RGBA'); h = im.height; _SH[k] = [im.crop((i * h, 0, i * h + h, h)) for i in range(im.width // h)]
    return _SH[k]

def draw_actor(img, sid, x, y, size, d, facing_left, t, alpha=1.0):
    """d: 'r','l','u','d'. Aplica la regla: hojas4 para criaturas, rotar ±30° para luciérnagas."""
    s = BY[sid]
    if s['cuerpo'] == 'luciernaga' or d in ('r', 'l'):
        fr = sheet(sid, 'movimiento'); f = fr[int(t * 12) % len(fr)]
        ang = 0
        if s['cuerpo'] == 'luciernaga' and d in ('u', 'd'): ang = -30 if d == 'u' else 30
    else:
        fr = sheet(sid, 'movimiento_arriba' if d == 'u' else 'movimiento_abajo'); f = fr[int(t * 12) % len(fr)]; ang = 0
    if facing_left: f = f.transpose(Image.FLIP_LEFT_RIGHT); ang = -ang
    f = f.resize((int(size), int(size)), Image.LANCZOS)
    if ang: f = f.rotate(-ang, Image.BICUBIC)
    if alpha < 0.999: f.putalpha(f.getchannel('A').point(lambda v: int(v * alpha)))
    img.alpha_composite(f, (int(x - f.width / 2), int(y - f.height / 2)))

# --------- recorrido cuadrado: derecha, abajo, izquierda, arriba (periodo P)
P = 4.0
def square_state(t, cx, cy, half):
    u = (t % P) / P * 4; side = int(u); f = u - side
    corners = [(cx - half, cy - half), (cx + half, cy - half), (cx + half, cy + half), (cx - half, cy + half)]
    a, b = corners[side], corners[(side + 1) % 4]
    pos = (a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f)
    d = 'rdlu'[side]
    return pos, d, f, side

def trail_points(t, cx, cy, half, span=1.4):
    pts = []
    for k in np.linspace(max(0, t - span), t, 40):
        pts.append(square_state(k, cx, cy, half)[0])
    return pts

def facing_at(t):
    # última dirección horizontal: derecha en el lado 0 y 1 (abajo tras ir a la derecha), izquierda en 2 y 3
    side = int((t % P) / P * 4)
    return side in (2, 3)

CELL = 26
def actor_cell(img, sid, cx, cy, t, label=True):
    s = BY[sid]; half = 62
    d0 = ImageDraw.Draw(img)
    if label:
        d0.text((cx, cy - 128), s['nombre'], font=font('roboto', 18), fill=(255, 255, 255), anchor='mm')
        o = 'rotar ±30°' if s['cuerpo'] == 'luciernaga' else 'hojas4'
        d0.text((cx, cy + 128), o, font=font('robotom', 14), fill=hx(RAREZAS[s['rareza']]['color']), anchor='mm')
    lay = layer(1).resize((W, H)); draw_trail(lay, trail_points(t, cx, cy, half), CELL * 0.7, s, t); img.alpha_composite(lay)
    pos, d, f, side = square_state(t, cx, cy, half)
    # regla de transición: fundido de 80 ms al cambiar de hoja en la esquina
    seg_t = f * P / 4
    left = facing_at(t)
    if seg_t < 0.08 and t > 0.08:
        pd = 'rdlu'[(side - 1) % 4]; pl = facing_at(t - seg_t - 0.001); a = seg_t / 0.08
        draw_actor(img, sid, pos[0], pos[1], CELL * 3.2, pd, pl, t, 1 - a)
        draw_actor(img, sid, pos[0], pos[1], CELL * 3.2, d, left, t, a)
    else:
        draw_actor(img, sid, pos[0], pos[1], CELL * 3.2, d, left, t)

T1, T2, T3 = 6.0, 14.0, 6.0
GRID = ['dragon_luz', 'fenix_alba', 'ciervo_estelar', 'colibri', 'estrella_fugaz', 'mariposa_vitral', 'medusa', 'brote']

def scene1(t, img):
    d = ImageDraw.Draw(img)
    d.text((W / 2, 44), 'DRAGÓN DE LUZ · NUEVO', font=font('cinzel', 36), fill=(255, 220, 120), anchor='mm')
    k = int(((t - 0.5) % 3.0) * 24)
    cf = sheet('dragon_luz', 'captura')
    if k < len(cf) and t > 0.5: paste_c(img, cf[k], 640, 370, 560)   # la captura queda detrás del lobby
    # lobby @2x grande en el centro; fénix y mariposa a la misma escala para comparar
    for sid, x, sz in (('fenix_alba', 230, 300), ('dragon_luz', 640, 440), ('mariposa_vitral', 1050, 300)):
        fr = sheet(sid, 'lobby@2x'); f = fr[int(t * 10) % len(fr)]
        glow(img, x, 370, sz * 0.55, hx(RAREZAS[BY[sid]['rareza']]['color']), 60, 20)
        paste_c(img, f, x, 370, sz)
        d.text((x, 370 + sz / 2 + 18), BY[sid]['nombre'], font=font('roboto', 20 if sid != 'dragon_luz' else 26), fill=(255, 255, 255), anchor='mm')
    return img

def scene2(t, img):
    d = ImageDraw.Draw(img)
    d.text((W / 2, 36), 'CUATRO DIRECCIONES', font=font('cinzel', 32), fill=(230, 235, 255), anchor='mm')
    d.text((W / 2, 70), 'Derecha · abajo · izquierda (volteo) · arriba, con fundido de 80 ms en cada giro', font=font('robotom', 18), fill=(190, 195, 220), anchor='mm')
    for i, sid in enumerate(GRID):
        cx = 170 + (i % 4) * 313; cy = 245 + (i // 4) * 300
        actor_cell(img, sid, cx, cy, t)
    return img

def scene3(t, img):
    d = ImageDraw.Draw(img)
    d.text((W / 2, 44), 'DRAGÓN DE LUZ · HOJAS DE MOVIMIENTO', font=font('cinzel', 30), fill=(255, 220, 120), anchor='mm')
    for i, (dd, lbl) in enumerate((('r', 'Derecha: movimiento'), ('l', 'Izquierda: volteo'), ('u', 'Arriba: movimiento_arriba'), ('d', 'Abajo: movimiento_abajo'))):
        x = 170 + i * 313
        glow(img, x, 380, 160, '#FFF0A0', 50, 15)
        draw_actor(img, 'dragon_luz', x, 380, 280, dd, dd == 'l', t)
        d.text((x, 560), lbl, font=font('roboto', 20), fill=(255, 255, 255), anchor='mm')
    return img

TOTAL = T1 + T2 + T3
def frame(i):
    t = i / FPS; img = BG.copy()
    if t < T1: img = scene1(t, img); loc, dur = t, T1
    elif t < T1 + T2: loc = t - T1; img = scene2(loc, img); dur = T2
    else: loc = t - T1 - T2; img = scene3(loc, img); dur = T3
    k = min(1, loc / 0.3, (dur - loc) / 0.3)
    if k < 1: img = Image.blend(Image.new('RGBA', (W, H), (0, 0, 0, 255)), img, max(0, k))
    return img.convert('RGB').tobytes()

if __name__ == '__main__':
    N = int(TOTAL * FPS)
    ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                           '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '20', '-preset', 'medium', '-movflags', '+faststart', f'{OUT}/vista_direcciones.mp4'], stdin=subprocess.PIPE)
    with Pool(8) as p:
        for b in p.imap(frame, range(N), chunksize=4): ff.stdin.write(b)
    ff.stdin.close(); ff.wait(); print('ok', N)
