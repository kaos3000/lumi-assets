"""Genera, por aspecto: idle.png, movimiento.png, lobby.png, lobby@2x.png, estela_textura.png, captura.png."""
import sys, os, math, random, json
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from multiprocessing import Pool
from lib import *
from criaturas import draw, particle, S, C, TAU, _vitral_wing
from catalogo import SKINS

OUT = '/workspace/lumi-art/aspectos'
SPEC = dict(idle=(8, 10), movimiento=(8, 12), lobby=(12, 10))
SPEC_V = dict(movimiento_arriba=(8, 12), movimiento_abajo=(8, 12))     # solo criaturas (hojas4)
MODE = dict(idle='idle', movimiento='move', lobby='lobby', movimiento_arriba='move_up', movimiento_abajo='move_down')

def sheets(skin):
    d = f"{OUT}/{skin['id']}"; os.makedirs(d, exist_ok=True)
    spec = dict(SPEC, **(SPEC_V if skin['cuerpo'] != 'luciernaga' else {}))
    for name, (n, fps) in spec.items():
        big = [draw(skin, MODE[name], i / n) for i in range(n)]
        strip([down(f, 128) for f in big], 128).save(f'{d}/{name}.png', optimize=True)
        if name == 'lobby':
            if skin['cuerpo'] == 'dragon':   # @2x con más detalle: se renderiza a 1024 (4x de 256)
                from dragon2 import dragon_frame
                big = [dragon_frame('idle', i / n, 1024, lobby=True) for i in range(n)]
                strip([down(f, 256) for f in big], 256).save(f'{d}/lobby@2x.png', optimize=True)
            else:
                strip([down(f, 256) for f in big], 256).save(f'{d}/lobby@2x.png', optimize=True)
    return skin['id']

# ------------------------------------------------------------- texturas de estela (256x64, repetible en u)
TW, TH = 256, 64
def _vgrad(col_edge, col_mid, core):
    yy = np.linspace(-1, 1, TH * 4)[:, None]
    a = np.clip(1 - np.abs(yy) ** 1.6, 0, 1)
    return a

def _tile(fn):
    """fn dibuja sobre un lienzo 3x de ancho; se recorta el centro -> repetición perfecta."""
    big = Image.new('RGBA', (TW * 4 * 3, TH * 4), (0, 0, 0, 0))
    fn(big, TW * 4, TH * 4)
    crop = big.crop((TW * 4, 0, TW * 8, TH * 4))
    # sumar las copias vecinas para que lo que cruza el borde reaparezca del otro lado
    return crop.convert('RGBa').resize((TW, TH), Image.LANCZOS).convert('RGBA')

def _base_band(img, W, H, c_body, c_glow, c_core):
    w3 = img.size[0]
    yy = np.linspace(-1, 1, H)[:, None].repeat(w3, 1)
    def band(col, width, alpha):
        a = np.clip(1 - (np.abs(yy) / width) ** 2, 0, 1) * alpha
        arr = np.zeros((H, w3, 4), np.uint8); arr[..., :3] = hx(col)[:3]; arr[..., 3] = (a * 255).astype(np.uint8)
        img.alpha_composite(Image.fromarray(arr, 'RGBA'))
    band(c_glow, 1.0, 0.35); band(c_body, 0.55, 0.85); band(c_core, 0.16, 0.95)

def tex_motif(skin):
    sid = skin['id']; e = skin['estela']; pal = skin['paleta']
    rnd = random.Random(sid)
    def fn(img, W, H):
        _base_band(img, W, H, e['cuerpo'], e['brillo'], e['nucleo'])
        mot = Image.new('RGBA', img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(mot)
        for rep in range(3):
            ox = rep * W
            if sid == 'brasa_azul':
                for i in range(6):
                    x = ox + i * W / 6 + W / 12
                    pts = [(x - 40, H * 0.5), (x - 10, H * 0.18 + rnd.random() * 20), (x + 25, H * 0.5), (x - 10, H * 0.82 - rnd.random() * 20)]
                    d.polygon(pts, fill=hx('#9CC4FF', 200))
                rr = random.Random(1)
                for i in range(14):
                    x = ox + rr.random() * W; y = H * (0.25 + 0.5 * rr.random()); r = 6 + rr.random() * 8
                    d.ellipse((x - r, y - r, x + r, y + r), fill=hx('#E8F1FF', 220))
            elif sid == 'estrella_fugaz':
                rr = random.Random(2)
                for i in range(8):
                    x = ox + i * W / 8 + rr.random() * 40; y = H * (0.3 + 0.4 * rr.random())
                    lay = Image.new('RGBA', img.size, (0, 0, 0, 0))
                    ImageDraw.Draw(lay).polygon(star_pts(x, y, 30 + rr.random() * 18, 12, 5, -90 + rr.random() * 60), fill=hx('#FFF6B0' if i % 2 else '#FFFFFF', 235))
                    img.alpha_composite(lay)
                for i in range(5):
                    y = H * (0.35 + 0.3 * rr.random()); d.line((ox, y, ox + W, y), fill=(255, 255, 255, 90), width=4)
            elif sid == 'colibri':
                for i in range(8):
                    x = ox + i * W / 8
                    for sgn in (-1, 1):
                        leaf(d, x + 40, H / 2 + sgn * H * 0.18, 110, 34, sgn * 25, hx(['#2EE6C5', '#3FD17A', '#FF4FA3'][(i + (sgn > 0)) % 3], 210))
            elif sid == 'mariposa_vitral':
                # vitral repetible: semillas periódicas
                rr = np.random.default_rng(5); n = 16
                sx = rr.uniform(0, W, n); sy = rr.uniform(0.15 * H, 0.85 * H, n)
                yy, xx = np.mgrid[0:H, 0:img.size[0]].astype(np.float32)
                ds = []
                for k in range(n):
                    for o in (-W, 0, W, 2 * W, 3 * W):
                        ds.append((xx - (sx[k] + o)) ** 2 + (yy - sy[k]) ** 2)
                ds = np.stack(ds); o2 = np.sort(ds, 0); idx = np.argmin(ds, 0) // 5
                edge = (np.sqrt(o2[1]) - np.sqrt(o2[0])) < 9
                cols = np.array([hx(c) for c in ('#3D7BFF', '#8E5BFF', '#2ED3C6', '#FFE94A', '#5A8CFF', '#B48CFF')], np.float32)
                arr = cols[idx % len(cols)]
                vv = np.clip(1 - (np.abs(yy / H * 2 - 1)) ** 2.5, 0, 1)
                arr[..., 3] = 220 * vv; arr[edge] = [27, 21, 48, 255 * 0.9]; arr[edge, 3] *= vv[edge]
                img.alpha_composite(Image.fromarray(arr.astype(np.uint8), 'RGBA')); break
            elif sid == 'medusa':
                for j, col in enumerate(('#6EF2FF', '#FF8AD8', '#B9A6FF')):
                    pts = [(ox + t, H / 2 + math.sin(TAU * (t / W * 2 + j / 3)) * H * 0.22) for t in np.linspace(0, W, 80)]
                    d.line(pts, fill=hx(col, 220), width=10)
                rr = random.Random(3)
                for i in range(10):
                    x = ox + rr.random() * W; y = H * (0.2 + 0.6 * rr.random()); r = 8 + rr.random() * 12
                    d.ellipse((x - r, y - r, x + r, y + r), outline=(255, 255, 255, 200), width=4)
            elif sid == 'fenix_alba':
                for i in range(7):
                    x = ox + i * W / 7
                    for sgn in (-1, 1):
                        leaf(d, x + 60, H / 2 + sgn * H * 0.14, 150, 40, sgn * 18, hx(['#FFF3B0', '#FF8FC7', '#C9A2FF'][(i + (sgn > 0)) % 3], 225))
            elif sid == 'dragon_luz':
                r = H * 0.17
                for row in range(-2, 3):
                    for i in range(16):
                        x = ox + i * W / 16 + (row % 2) * W / 32; y = H / 2 + row * r * 0.9
                        gold = abs(row) <= 0 or (row == -1)
                        fill = hx('#FFCF3F' if row == 0 else '#FFE27A' if row == -1 else '#55DDFF' if row == 1 else '#7FE7FF', 235)
                        d.pieslice((x - r, y - r, x + r, y + r), 0, 180, fill=fill, outline=hx('#16509A', 255), width=5)
                        d.arc((x - r * 0.6, y - r * 0.6, x + r * 0.6, y + r * 0.6), 20, 160, fill=(255, 255, 240, 220), width=4)
                pts = [(ox + t_, H / 2 + math.sin(TAU * t_ / W * 2) * H * 0.3) for t_ in np.linspace(0, W, 90)]
                d.line(pts, fill=hx('#BFF3FF', 230), width=8)
                for i in range(4):
                    x = ox + i * W / 4 + W / 8
                    d.ellipse((x - 14, H / 2 - 14, x + 14, H / 2 + 14), fill=hx('#FFE94A', 255))
            elif sid == 'ciervo_estelar':
                rr = random.Random(7); ptsl = []
                for i in range(9):
                    ptsl.append((ox + i * W / 9 + rr.random() * 50, H * (0.25 + 0.5 * rr.random())))
                d.line(ptsl + [(ptsl[0][0] + W, ptsl[0][1])], fill=(200, 220, 255, 200), width=5)
                for x, y in ptsl:
                    d.ellipse((x - 20, y - 20, x + 20, y + 20), fill=(159, 194, 255, 90))
                    d.ellipse((x - 9, y - 9, x + 9, y + 9), fill=(255, 255, 255, 255))
        img.alpha_composite(mot)
    return _tile(fn)

# ------------------------------------------------------------- capturas (12 x 256, una sola vez a 24 fps)
CS = 1024  # 4x de 256
def capture_frame(skin, t):
    sid = skin['id']; pal = skin['paleta']; flash = skin['captura'].get('destello', '#FFFFFF')
    img = Image.new('RGBA', (CS, CS), (0, 0, 0, 0)); c = CS / 2
    ease = 1 - (1 - t) ** 3
    fade = 1 - t ** 1.5
    rnd = random.Random(sid)
    # destello central
    glow(img, c, c, 140 + 300 * ease, flash, int(220 * (1 - t) ** 2), int(90 * (1 - t) ** 2))
    # onda expansiva
    R = 80 + 400 * ease
    lay = Image.new('RGBA', img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.ellipse((c - R, c - R, c + R, c + R), outline=hx(pal[0], int(230 * fade)), width=int(6 + 30 * (1 - t)))
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(4)))
    shape_of = dict(estrella_fugaz='estrella', colibri='pluma', mariposa_vitral='esquirla', medusa='burbuja', fenix_alba='pluma', dragon_luz='escama', ciervo_estelar='estrella')[sid]
    N = 22
    for i in range(N):
        a = TAU * i / N + rnd.random() * 0.3; sp = 0.6 + 0.4 * rnd.random()
        rr = 60 + 430 * ease * sp
        x, y = c + math.cos(a) * rr, c + math.sin(a) * rr + (60 * t * t if shape_of in ('pluma', 'escama') else -40 * t * t if shape_of == 'burbuja' else 0)
        sz = (34 + 20 * rnd.random()) * (1 - 0.5 * t)
        col = pal[i % min(4, len(pal))]
        particle_big(img, shape_of, x, y, sz, col, fade, math.degrees(a) + t * 300)
    # motivo propio
    if sid == 'estrella_fugaz':
        for k in range(5):
            a = TAU * k / 5 - math.pi / 2 + t * 1.2
            L = 100 + 380 * ease
            lay = Image.new('RGBA', img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
            tapered(d, [(c, c), (c + math.cos(a) * L, c + math.sin(a) * L)], 40 * (1 - t) + 4, 2, hx('#FFFFFF', int(230 * fade)))
            img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(3)))
        lay = Image.new('RGBA', img.size, (0, 0, 0, 0))
        ImageDraw.Draw(lay).polygon(star_pts(c, c, 200 * (1 - t) + 20, 90 * (1 - t) + 8, 5, -90 + t * 90), fill=hx('#FFF6B0', int(255 * (1 - t))))
        img.alpha_composite(lay)
    elif sid == 'colibri':
        lay = Image.new('RGBA', img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        for arm in range(3):
            pts = [(c + math.cos(TAU * (arm / 3) + s * 4 + t * 3) * s * 420 * ease, c + math.sin(TAU * (arm / 3) + s * 4 + t * 3) * s * 420 * ease) for s in np.linspace(0.05, 1, 40)]
            tapered(d, pts, 4, 34 * fade + 2, hx(['#2EE6C5', '#FF4FA3', '#3FD17A'][arm], int(220 * fade)))
        img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(2)))
    elif sid == 'mariposa_vitral':
        w = _vitral_wing().resize((int(CS * 0.8 * (0.5 + 0.45 * ease)),) * 2, Image.LANCZOS)
        w = with_alpha(w, fade)
        img.alpha_composite(w, (int(c - w.width / 2), int(c - w.height / 2)))
        img.alpha_composite(w.transpose(Image.FLIP_LEFT_RIGHT), (int(c - w.width / 2), int(c - w.height / 2)))
    elif sid == 'medusa':
        for k in range(3):
            tk = max(0, min(1, t * 1.4 - k * 0.2)); rk = 60 + 420 * (1 - (1 - tk) ** 2)
            lay = Image.new('RGBA', img.size, (0, 0, 0, 0))
            ImageDraw.Draw(lay).ellipse((c - rk, c - rk * 0.8, c + rk, c + rk * 0.8), outline=hx(['#FF8AD8', '#6EF2FF', '#B9A6FF'][k], int(220 * (1 - tk))), width=18)
            img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(5)))
    elif sid == 'fenix_alba':
        lay = Image.new('RGBA', img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        for sgn in (-1, 1):
            for i in range(9):
                tt = i / 8; ang = math.radians(-90 + sgn * (25 + 90 * tt)); L = (180 + 250 * math.sin(math.pi * (0.3 + 0.6 * tt))) * (0.5 + 0.7 * ease)
                leaf(d, c + sgn * 20 + math.cos(ang) * L / 2, c + 60 + math.sin(ang) * L / 2 - 120 * ease, L, 70, math.degrees(ang),
                     hx(['#FFFFFF', '#FFF3B0', '#FFE94A', '#FF8FC7', '#C9A2FF'][i % 5], int(200 * fade)))
        img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(2)))
    elif sid == 'dragon_luz':
        # el dragón v2 se enrosca alrededor del punto de captura persiguiéndose la cola, y el sol de su frente estalla
        from dragon2 import draw_dragon
        Rr = 150 + 230 * ease; a0 = t * TAU * 0.85 - math.pi / 2
        path = [(c + math.cos(a0 - s_ * TAU * 0.78) * Rr * (1 - 0.12 * s_), c + math.sin(a0 - s_ * TAU * 0.78) * Rr * (1 - 0.12 * s_)) for s_ in np.linspace(0, 1, 160)]
        dl = Image.new('RGBA', img.size, (0, 0, 0, 0))
        draw_dragon(dl, path, t, R=52 * (1 - 0.25 * t))
        img.alpha_composite(with_alpha(dl, min(1.0, 1.6 * (1 - t) + 0.1)))
        glow(img, c, c, 300 * (1 - t) + 40, '#FFE94A', int(240 * (1 - t)), int(110 * (1 - t)))
        sparkle_big(img, c, c, 90 * (1 - t) + 10, '#FFFFFF', 1 - t)
    elif sid == 'ciervo_estelar':
        rr = random.Random(11); pts = [(c + math.cos(TAU * k / 9 + 0.3) * (220 + rr.random() * 180), c + math.sin(TAU * k / 9 + 0.3) * (220 + rr.random() * 180)) for k in range(9)]
        lay = Image.new('RGBA', img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        drawn = min(9, int(t * 2.2 * 9) + 1)
        for k in range(drawn):
            d.line((pts[k], pts[(k + 1) % 9]), fill=(200, 220, 255, int(230 * fade)), width=8)
            d.line((pts[k], (c, c)), fill=(159, 194, 255, int(120 * fade)), width=4)
        img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(1.5)))
        for k in range(drawn): sparkle_big(img, pts[k][0], pts[k][1], 36, '#FFFFFF', fade)
    return img.convert('RGBa').resize((256, 256), Image.LANCZOS).convert('RGBA')

def particle_big(img, shape, x, y, r, col, alpha, ang):
    # reutiliza particle() (pensada para 512) dibujando en un sublienzo
    sub = Image.new('RGBA', (512, 512), (0, 0, 0, 0))
    particle(sub, shape, 256, 256, r, col, alpha, ang)
    img.alpha_composite(sub, (int(x - 256), int(y - 256)))

def sparkle_big(img, x, y, r, col, alpha):
    sub = Image.new('RGBA', (512, 512), (0, 0, 0, 0)); sparkle(sub, 256, 256, r, col, alpha)
    img.alpha_composite(sub, (int(x - 256), int(y - 256)))

def extras(skin):
    d = f"{OUT}/{skin['id']}"; os.makedirs(d, exist_ok=True)
    if skin['estela'].get('textura'):
        tex_motif(skin).save(f'{d}/estela_textura.png', optimize=True)
    if skin['captura']['tipo'] == 'sprite':
        strip([capture_frame(skin, i / 11) for i in range(12)], 256).save(f'{d}/captura.png', optimize=True)
    return skin['id']

def job(skin):
    sheets(skin); extras(skin); return skin['id']

if __name__ == '__main__':
    ids = sys.argv[1].split(',') if len(sys.argv) > 1 else None
    todo = [s for s in SKINS if ids is None or s['id'] in ids]
    with Pool(min(8, os.cpu_count() or 2)) as p:
        for r in p.imap_unordered(job, todo): print('ok', r, flush=True)
