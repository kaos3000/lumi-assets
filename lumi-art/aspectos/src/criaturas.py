"""Dibujo de cada aspecto a 512 px (4x de 128). draw(skin, modo, fase) -> RGBA 512x512, ancla en el centro."""
import math, random, colorsys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from lib import *
from mascara import belly_mask, hsv, RES

S = 512; C = S / 2
BODY = 320            # el cuerpo ocupa 80 px de los 128 del fotograma (2 celdas en partida)
TAU = 2 * math.pi

# ---------------------------------------------------------------- luciérnaga base
_BASE = {}
def _base(name):
    if name not in _BASE:
        im, m, circ = belly_mask(name)
        a = np.asarray(im).astype(np.float32) / 255
        h, s, v = hsv(a[..., :3])
        yy, xx = np.mgrid[0:a.shape[0], 0:a.shape[1]]
        bm = np.asarray(m, np.float32) / 255
        if name.startswith('lumi_dibujando'):
            flame = (xx < 222) & (yy > 205) & (yy < 300) & (a[..., 3] > 0.03) & ((h < 66) | (h > 280)) & (bm < 0.2)
            tips = (yy < 112) & (h > 42) & (h < 66) & (v > 0.7) & (s > 0.4)
        else:
            flame = np.zeros_like(bm, bool); tips = np.zeros_like(bm, bool)
        fl = Image.fromarray((flame * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.0))
        tp = Image.fromarray((tips * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.GaussianBlur(1.0))
        _BASE[name] = (a, h, s, v, bm, np.asarray(fl, np.float32) / 255, np.asarray(tp, np.float32) / 255, xx)
    return _BASE[name]

def _rgb2hsv_hex(c):
    r, g, b = [int(c[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    return colorsys.rgb_to_hsv(r, g, b)

def _recolor(a, h, s, v, mask, target, vk=1.0):
    """Cambia tono/saturación de los píxeles de la máscara conservando el sombreado."""
    if mask.max() <= 0: return a
    if isinstance(target, tuple):
        th, ts, tv = target
    else:
        th, ts, tv = _rgb2hsv_hex(target)
    ns = np.clip(s * (ts / 0.82), 0, 1); nv = np.clip(v * (0.62 + 0.38 * tv) * vk, 0, 1)
    hh = (th * 6.0) % 6; i = np.floor(hh); f = hh - i
    p = nv * (1 - ns); q = nv * (1 - ns * f); t = nv * (1 - ns * (1 - f))
    i = int(i)
    r, g, b = [(nv, t, p), (q, nv, p), (p, nv, t), (p, q, nv), (t, p, nv), (nv, p, q)][i % 6]
    out = a.copy(); m = mask[..., None]
    out[..., :3] = a[..., :3] * (1 - m) + np.stack([r, g, b], -1) * m
    return out

def firefly_sprite(skin, mode, phase):
    name = 'lumi_dibujando.webp' if mode == 'move' else 'lumi_normal.webp'
    a, h, s, v, bm, fl, tp, xx = _base(name)
    belly = skin['vientre']
    if skin['id'] != 'clasico':
        if belly == 'arcoiris':
            r, g, b, _ = rainbow(phase); bt = colorsys.rgb_to_hsv(r / 255, g / 255, b / 255)
        else:
            bt = belly
        a = _recolor(a, h, s, v, bm, bt, 1.05)
        e = skin['estela']
        if fl.max() > 0:
            # llama de propulsión: mitad cola (brillo) mitad cerca del cuerpo (cuerpo de la estela)
            c1 = e['brillo'] if e['brillo'] != 'arcoiris' else '#%02X%02X%02X' % rainbow(phase + 0.3)[:3]
            a = _recolor(a, h, s, v, fl, c1, 1.0)
        if tp.max() > 0:
            a = _recolor(a, h, s, v, tp, belly if belly != 'arcoiris' else '#%02X%02X%02X' % rainbow(phase + 0.5)[:3], 1.05)
    im = Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8), 'RGBA')
    return im

def place_firefly(img, spr, cx, cy, size, rot=0, sx=1, sy=1, flip=1):
    k = size / spr.width
    w, hh = max(1, int(spr.width * k * sx)), max(1, int(spr.height * k * sy))
    t = spr.resize((w, hh), Image.LANCZOS)
    if flip < 0: t = t.transpose(Image.FLIP_LEFT_RIGHT)
    if rot: t = t.rotate(-rot, Image.BICUBIC, expand=True)
    img.alpha_composite(t, (int(cx - t.width / 2), int(cy - t.height / 2)))

# coordenadas del sprite (384) -> lienzo
def mp(x, y, cx, cy, size=BODY):
    k = size / 384; return (cx + (x - 192) * k, cy + (y - 192) * k)

# ---------------------------------------------------------------- accesorios procedurales
def acc_back(img, skin, mode, ph, cx, cy, size):
    """Lo que va detrás del cuerpo."""
    k = size / BODY; acc = skin.get('accesorio')
    if acc == 'luna':
        mx, my = cx - 70 * k, cy - 95 * k; R = 95 * k
        glow(img, mx, my, R * 1.8, '#AABEFF', 90, 30)
        m = mask_of(S, lambda d: d.ellipse((mx - R, my - R, mx + R, my + R), fill=255))
        m2 = mask_of(S, lambda d: d.ellipse((mx - R + 42 * k, my - R - 20 * k, mx + R + 42 * k, my + R - 20 * k), fill=255))
        m = Image.fromarray(np.clip(np.asarray(m, np.int16) - np.asarray(m2, np.int16), 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.5))
        radial_fill(img, m, '#FFFFFF', '#B8C8F5', (mx - 40 * k, my), R * 1.3)
    if acc == 'aurora':
        for j, (c0, amp, off) in enumerate((('#50EBBE', 26, 0), ('#5ADCFF', 20, 0.33))):
            pts = []
            for i in range(60):
                t = i / 59; x = cx - 190 * k + t * 380 * k
                y = cy - 150 * k + math.sin(TAU * (t * 1.2 + ph + off)) * amp * k - math.sin(math.pi * t) * 40 * k
                pts.append((x, y))
            soft(img, lambda d: thick_line(d, pts, 34 * k, 255), 10 * k, c0, 0.75)
            soft(img, lambda d: thick_line(d, pts, 10 * k, 255), 2, '#E6FFFA', 0.6)
    if acc == 'diente_leon':
        hx0, hy0 = cx + 52 * k, cy - 70 * k; R = 150 * k
        lay = layer(S); d = ImageDraw.Draw(lay)
        rnd = random.Random(4)
        for i in range(56):
            a0 = TAU * i / 56 + 0.05 * math.sin(TAU * ph + i)
            rr = R * (0.85 + 0.15 * rnd.random())
            x1, y1 = hx0 + math.cos(a0) * rr, hy0 + math.sin(a0) * rr
            d.line((hx0, hy0, x1, y1), fill=(255, 255, 250, 120), width=max(1, int(3 * k)))
            for jj in range(5):
                b0 = a0 + (jj - 2) * 0.28
                d.line((x1, y1, x1 + math.cos(b0) * 22 * k, y1 + math.sin(b0) * 22 * k), fill=(255, 255, 255, 170), width=max(1, int(2 * k)))
        glow(img, hx0, hy0, R * 1.2, '#FFFFFF', 60, 20)
        img.alpha_composite(lay)
    if acc == 'brasa_azul':
        _flame(img, cx - 30 * k, cy - 10 * k, 230 * k, 300 * k, ph, ['#2340B8', '#4F8BFF', '#9CC4FF', '#E8F1FF'])
    if acc == 'burbuja':
        pass

def _flame(img, cx, cy, w, h, ph, cols, lobes=3):
    for li, col in enumerate(cols):
        sc = 1 - li * 0.22
        pts = []
        for i in range(80):
            t = i / 79; ang = TAU * t
            # contorno de llama: base redonda, punta que ondula
            r = 0.5 * (1 + 0.0)
            x = math.sin(ang) * w / 2 * sc
            y = -math.cos(ang) * h / 2 * sc
            if y < 0:
                y *= 1.0 + 0.35 * (math.sin(TAU * (ph * 2 + t * lobes)) * 0.5 + 0.5)
                x *= 1 - 0.55 * (-y / (h / 2 * sc + 1e-6)) ** 1.4
                x += math.sin(TAU * (ph * 2) + y / h * 6) * w * 0.08 * (-y / h)
            else:
                y *= 0.55
            pts.append((cx + x, cy + y))
        soft(img, lambda d: d.polygon(pts, fill=255), 6, col, 0.85 if li == 0 else 0.95)

def acc_front(img, skin, mode, ph, cx, cy, size, flip=1):
    k = size / BODY; acc = skin.get('accesorio')
    if acc == 'brote':
        if mode == 'move': bx, by = mp(300, 98, cx, cy, size)
        else: bx, by = mp(258, 105, cx, cy, size)
        sw = math.sin(TAU * ph) * 10
        top = (bx + sw * k, by - 70 * k)
        lay = layer(S); d = ImageDraw.Draw(lay)
        thick_line(d, bezier((bx, by + 6 * k), (bx - 6 * k, by - 25 * k), (top[0] + 4 * k, top[1] + 30 * k), top, 20), 9 * k, (63, 166, 90, 255))
        leaf(d, top[0] - 26 * k, top[1] + 4 * k, 58 * k, 30 * k, -20 + sw, (92, 196, 107, 255))
        leaf(d, top[0] + 26 * k, top[1] - 2 * k, 62 * k, 32 * k, 200 + sw, (127, 224, 138, 255))
        img.alpha_composite(lay)
        soft(img, lambda dd: leaf(dd, top[0] + 26 * k, top[1] - 6 * k, 30 * k, 8 * k, 200 + sw, 255), 2, '#F4FFE8', 0.5)
    if acc == 'farol':
        if mode == 'move': bc, R = mp(257, 275, cx, cy, size), 50 * k
        else: bc, R = mp(103, 250, cx, cy, size), 80 * k
        lay = layer(S); d = ImageDraw.Draw(lay)
        col = (122, 82, 51, 200)
        for j in (-0.55, 0, 0.55):
            d.arc((bc[0] - R * abs(j) - 2, bc[1] - R, bc[0] + R * abs(j) + 2, bc[1] + R), 270 if j <= 0 else 90 - 180, 90 if j <= 0 else 270 - 180, fill=col, width=max(2, int(5 * k))) if j != 0 else d.line((bc[0], bc[1] - R, bc[0], bc[1] + R), fill=col, width=max(2, int(5 * k)))
        d.rounded_rectangle((bc[0] - R * 0.45, bc[1] - R - 12 * k, bc[0] + R * 0.45, bc[1] - R + 6 * k), 4 * k, fill=(122, 82, 51, 255))
        d.rounded_rectangle((bc[0] - R * 0.38, bc[1] + R - 6 * k, bc[0] + R * 0.38, bc[1] + R + 10 * k), 4 * k, fill=(122, 82, 51, 255))
        sw = math.sin(TAU * ph) * 8 * k
        d.line((bc[0], bc[1] + R + 10 * k, bc[0] + sw, bc[1] + R + 42 * k), fill=(255, 120, 150, 255), width=max(2, int(6 * k)))
        d.ellipse((bc[0] + sw - 7 * k, bc[1] + R + 36 * k, bc[0] + sw + 7 * k, bc[1] + R + 50 * k), fill=(255, 120, 150, 255))
        img.alpha_composite(lay)
    if acc == 'rocio':
        pts = [(258, 52), (318, 50)] if mode != 'move' else [(205, 68), (312, 66)]
        for i, (x, y) in enumerate(pts):
            px, py = mp(x, y, cx, cy, size)
            dy = (math.sin(TAU * (ph + i * 0.5)) * 0.5 + 0.5) * 6 * k
            m = mask_of(S, lambda d: d.polygon([(px, py - 24 * k + dy)] + [(px + math.sin(a) * 14 * k, py + dy + 4 * k - math.cos(a) * 14 * k) for a in np.linspace(math.pi * 0.35, math.pi * 1.65, 20)], fill=255))
            radial_fill(img, m.filter(ImageFilter.GaussianBlur(1)), '#FFFFFF', '#7FD0F0', (px - 4 * k, py + dy - 2 * k), 22 * k)
            sparkle(img, px - 4 * k, py + dy - 2 * k, 7 * k, '#FFFFFF', 0.9)
    if acc == 'burbuja':
        R = 205 * k * (1 + 0.025 * math.sin(TAU * ph)); Ry = R * (1 - 0.025 * math.sin(TAU * ph))
        lay = layer(S); d = ImageDraw.Draw(lay)
        for i in range(72):
            a0 = 360 * i / 72; col = rainbow(i / 72 + ph * 0.5, 0.45, 1.0, 150)
            d.arc((cx - R, cy - Ry, cx + R, cy + Ry), a0, a0 + 6, fill=col, width=max(2, int(9 * k)))
        img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(1.5)))
        soft(img, lambda dd: dd.ellipse((cx - R, cy - Ry, cx + R, cy + Ry), fill=255), 0, (230, 220, 255, 40))
        soft(img, lambda dd: dd.arc((cx - R * 0.8, cy - Ry * 0.8, cx + R * 0.8, cy + Ry * 0.8), 200, 250, fill=255, width=int(14 * k)), 3, '#FFFFFF', 0.85)
        sparkle(img, cx - R * 0.55, cy - Ry * 0.62, 12 * k, '#FFFFFF', 0.9)

def orbit_fx(img, skin, mode, ph, cx, cy, size, lobby=False):
    """Partículas en órbita / alrededor (en bucle perfecto)."""
    k = size / BODY; acc = skin.get('accesorio'); n = 0
    rnd = random.Random(skin['id'])
    if acc == 'rosa':
        for i in range(6 if lobby else 4):
            a = TAU * (i / (6 if lobby else 4) + ph)
            x, y = cx + math.cos(a) * 190 * k, cy + math.sin(a) * 70 * k + 20 * k
            if math.sin(a) < 0 and not lobby: continue
            lay = layer(S); leaf(ImageDraw.Draw(lay), x, y, 40 * k, 24 * k, math.degrees(a) * 2, (255, 160, 215, 235)); img.alpha_composite(lay)
    if acc == 'violeta':
        for i in range(10):
            a = TAU * (i / 10 + ph)
            x, y = cx + math.cos(a) * 200 * k, cy + math.sin(a) * 60 * k + 40 * k
            sparkle(img, x, y, (10 + 6 * (math.sin(a) * 0.5 + 0.5)) * k, '#E2CCFF', 0.6 + 0.4 * (math.sin(a) * 0.5 + 0.5))
    if acc == 'luna' or acc == 'clasico' and lobby:
        for i in range(5):
            x = cx + (rnd.random() - 0.5) * 380 * k; y = cy + (rnd.random() - 0.5) * 360 * k
            tw = 0.5 + 0.5 * math.sin(TAU * (ph + rnd.random()))
            sparkle(img, x, y, (6 + 7 * tw) * k, '#FFFFFF' if acc == 'luna' else '#FFF3A0', tw)
    if acc is None and skin['id'] == 'clasico' and lobby:
        for i in range(6):
            a = TAU * (i / 6 + ph); x, y = cx + math.cos(a) * 200 * k, cy + math.sin(a) * 200 * k
            sparkle(img, x, y, 9 * k, '#FFE94A', 0.8)
    if acc == 'arcoiris':
        for i in range(8):
            a = TAU * (i / 8 + ph)
            sparkle(img, cx + math.cos(a) * 195 * k, cy + math.sin(a) * 195 * k, 10 * k, rainbow(i / 8 + ph), 0.9)
    if acc in ('brote', 'diente_leon', 'rocio', 'burbuja', 'brasa_azul', 'aurora', 'farol') and lobby:
        shapes = dict(brote='hoja', diente_leon='semilla', rocio='gota', burbuja='burbuja', brasa_azul='brasa', aurora='chispa', farol='chispa')[acc]
        cols = skin['estela']['particulas']['colores']
        for i in range(7):
            u = (ph + i / 7) % 1.0
            x0 = (rnd.random() - 0.5) * 360 * k; sw = math.sin(TAU * (u + i * 0.3)) * 25 * k
            y = cy + 190 * k - u * 380 * k if shapes in ('brasa', 'burbuja', 'semilla', 'chispa') else cy - 190 * k + u * 380 * k
            al = math.sin(math.pi * u)
            particle(img, shapes, cx + x0 + sw, y, 16 * k, cols[i % len(cols)], al, u * 360)

def particle(img, shape, x, y, r, col, alpha=1.0, ang=0):
    c = hx(col) if isinstance(col, str) else col
    if alpha <= 0.02: return
    lay = layer(S); d = ImageDraw.Draw(lay); a8 = int(255 * alpha)
    if shape == 'hoja': leaf(d, x, y, r * 2.4, r * 1.2, ang, c[:3] + (a8,))
    elif shape == 'petalo': leaf(d, x, y, r * 2.2, r * 1.4, ang, c[:3] + (a8,))
    elif shape == 'gota':
        d.polygon([(x, y - r * 1.5)] + [(x + math.sin(a) * r, y - math.cos(a) * r) for a in np.linspace(math.pi * 0.35, math.pi * 1.65, 16)], fill=c[:3] + (a8,))
    elif shape == 'burbuja':
        d.ellipse((x - r, y - r, x + r, y + r), outline=c[:3] + (a8,), width=max(2, int(r * 0.22)))
        d.ellipse((x - r * 0.5, y - r * 0.6, x - r * 0.1, y - r * 0.2), fill=(255, 255, 255, a8))
    elif shape == 'semilla':
        d.line((x, y, x, y + r * 1.6), fill=c[:3] + (a8,), width=max(1, int(r * 0.12)))
        for j in range(7):
            b = math.radians(-90 + (j - 3) * 25); d.line((x, y, x + math.cos(b) * r, y + math.sin(b) * r), fill=c[:3] + (a8,), width=max(1, int(r * 0.1)))
    elif shape == 'brasa':
        glow(img, x, y, r * 1.8, c, int(140 * alpha), int(50 * alpha)); d.ellipse((x - r * 0.4, y - r * 0.4, x + r * 0.4, y + r * 0.4), fill=(255, 255, 255, a8))
    elif shape in ('estrella', 'chispa'):
        img.alpha_composite(lay); sparkle(img, x, y, r, c, alpha, ang); return
    elif shape == 'farolillo':
        glow(img, x, y, r * 2.2, c, int(150 * alpha), int(50 * alpha))
        d.rounded_rectangle((x - r * 0.6, y - r * 0.8, x + r * 0.6, y + r * 0.8), r * 0.45, fill=c[:3] + (a8,))
        d.rectangle((x - r * 0.3, y - r * 0.95, x + r * 0.3, y - r * 0.75), fill=(122, 82, 51, a8)); d.rectangle((x - r * 0.3, y + r * 0.75, x + r * 0.3, y + r * 0.95), fill=(122, 82, 51, a8))
        for k in (-0.3, 0, 0.3): d.line((x + k * r, y - r * 0.75, x + k * r, y + r * 0.75), fill=(200, 160, 100, a8 // 2), width=max(1, int(r * 0.08)))
    elif shape == 'pluma':
        leaf(d, x, y, r * 2.8, r * 0.9, ang, c[:3] + (a8,))
        d.line((x - math.cos(math.radians(ang)) * r * 1.4, y - math.sin(math.radians(ang)) * r * 1.4, x + math.cos(math.radians(ang)) * r * 1.4, y + math.sin(math.radians(ang)) * r * 1.4), fill=(255, 255, 255, a8 // 2), width=max(1, int(r * 0.12)))
    elif shape == 'esquirla':
        pts = rot_pts([(x - r, y - r * 0.4), (x + r * 0.9, y - r * 0.7), (x + r * 0.5, y + r * 0.8)], x, y, ang)
        d.polygon(pts, fill=c[:3] + (a8,), outline=(27, 21, 48, a8), width=max(1, int(r * 0.15)))
    elif shape == 'escama':
        d.pieslice((x - r, y - r, x + r, y + r), 0, 180, fill=c[:3] + (a8,)); d.arc((x - r, y - r, x + r, y + r), 0, 180, fill=(255, 255, 255, a8), width=max(1, int(r * 0.15)))
    else:
        d.ellipse((x - r, y - r, x + r, y + r), fill=c[:3] + (a8,))
    img.alpha_composite(lay)

def draw_firefly(skin, mode, ph, lobby=False):
    img = layer(S)
    size = BODY * (1.0 if not lobby else 1.0)
    bob = math.sin(TAU * ph) * (14 if mode == 'idle' else 6 if mode == 'move' else 18)
    fl = math.sin(TAU * ph * 4)
    cx, cy = C, C + bob
    glow(img, cx, cy, 250 if lobby else 200, skin['glow'] if skin['glow'] != 'arcoiris' else '#FFFFFF', 95 if lobby else 70, 28)
    acc_back(img, skin, mode, ph, cx, cy, size)
    if skin.get('accesorio') in ('rosa', 'violeta'):
        # mitad trasera de la órbita detrás
        pass
    spr = firefly_sprite(skin, mode, ph)
    if mode == 'move':
        place_firefly(img, spr, cx, cy, size, rot=fl * 2.5, sx=1 + 0.03 * fl, sy=1 - 0.03 * fl)
        # chispitas que salen de la llama
        cols = skin['estela']['particulas']['colores'] if skin['estela']['particulas'] else [skin['estela']['brillo']]
        for i in range(6):
            u = (ph * 2 + i / 6) % 1.0
            x = cx - 120 - u * 120; y = cy + 50 + math.sin(TAU * (u + i / 3)) * 14
            c = cols[i % len(cols)]; c = rainbow(u + ph) if c == 'arcoiris' else c
            sparkle(img, x, y, 10 * (1 - u) + 3, c, 1 - u)
    else:
        place_firefly(img, spr, cx, cy, size, rot=fl * 2, sx=1 + 0.035 * fl, sy=1 - 0.035 * fl)
    acc_front(img, skin, mode, ph, cx, cy, size)
    orbit_fx(img, skin, mode, ph, cx, cy, size, lobby=lobby)
    return img

# ---------------------------------------------------------------- direcciones
MOVES = ('move', 'move_up', 'move_down')
BACK = {'move': (-1.0, 0.0), 'move_up': (-0.26, 0.966), 'move_down': (-0.26, -0.966)}   # hacia dónde queda la estela (las verticales "miran" un poco a la derecha)

def back_pos(cx, cy, mode, d, side):
    bk = BACK[mode]; nx, ny = -bk[1], bk[0]
    return cx + bk[0] * d + nx * side, cy + bk[1] * d + ny * side

# ---------------------------------------------------------------- ÉPICOS / LEGENDARIOS
def draw_estrella(skin, mode, ph, lobby=False):
    img = layer(S)
    mv = mode in MOVES
    bk = BACK.get(mode, (-0.82, 0.57))
    bob = math.sin(TAU * ph) * (12 if not mv else 5)
    cx, cy = C - bk[0] * (20 if mv else 0), C + bob - bk[1] * (20 if mv else 0)
    spin = {'move': 12, 'move_up': -18, 'move_down': 30}.get(mode, 0)
    rot = math.sin(TAU * ph) * 8 + spin + (ph * 72 if lobby else 0)
    glow(img, cx, cy, 240, '#CFE6FF', 110, 40)
    if mv or lobby:
        L = 290 if mv else 170
        nx, ny = -bk[1], bk[0]
        for j, (w, col, dy) in enumerate(((70, '#7FB8FF', 0), (44, '#CFE6FF', -16), (40, '#FFF6B0', 18))):
            pts = [(cx + bk[0] * t * L + nx * (dy * t + math.sin(TAU * (ph * 2 + t)) * 10 * t), cy + bk[1] * t * L + ny * (dy * t + math.sin(TAU * (ph * 2 + t)) * 10 * t)) for t in np.linspace(0, 1, 30)]
            soft(img, lambda d: tapered(d, pts, w, 2, 255), 10, col, 0.75)
        for i in range(7):
            u = (ph * 2 + i / 7) % 1; dd = 60 + u * (L - 40); o = math.sin(TAU * (u * 2 + i)) * 40
            sparkle(img, cx + bk[0] * dd + nx * o, cy + bk[1] * dd + ny * o, 14 * (1 - u) + 4, '#FFFFFF' if i % 2 else '#FFF6B0', 1 - u)
    pts = star_pts(cx, cy, 150, 70, 5, -90 + rot)
    m = mask_of(S, lambda d: d.polygon(pts, fill=255)).filter(ImageFilter.GaussianBlur(9)).point(lambda v: 255 if v > 110 else int(v * 255 / 110))
    soft(img, lambda d: d.polygon(star_pts(cx, cy, 165, 80, 5, -90 + rot), fill=255), 14, '#7FB8FF', 0.9)
    radial_fill(img, m, '#FFFFFF', '#9FCBFF', (cx - 20, cy - 30), 170)
    inner = mask_of(S, lambda d: d.polygon(star_pts(cx, cy, 95, 46, 5, -90 + rot), fill=255)).filter(ImageFilter.GaussianBlur(14))
    radial_fill(img, inner, '#FFFFFF', '#FFF6B0', (cx, cy), 90, 0.7)
    blink = 1.0 if (ph * 8) % 8 > 7.3 and not mv else 0.0
    lk = (-bk[0] * 5, -bk[1] * 5) if mv else (0, 0)
    eyes(img, cx + lk[0] * 2.4, cy + 6 + lk[1] * 2.4, 17, look=lk, blink=blink)
    for i in range(4 if not lobby else 7):
        a = TAU * (i / (4 if not lobby else 7) + ph)
        tw = 0.5 + 0.5 * math.sin(TAU * (ph * 2 + i * 0.37))
        sparkle(img, cx + math.cos(a) * 205, cy + math.sin(a) * 190, 8 + 10 * tw, '#FFFFFF', 0.4 + 0.6 * tw, 45 * tw)
    return img

def draw_colibri(skin, mode, ph, lobby=False):
    img = layer(S)
    bob = math.sin(TAU * ph) * (12 if mode == 'idle' else 6)
    tilt = {'move': -12, 'move_up': -50, 'move_down': 40}.get(mode, math.sin(TAU * ph) * 4)
    cx, cy = C - 10, C + bob
    glow(img, cx, cy, 230, '#7FFFE6', 100, 35)
    k = 1.0
    def R(pts): return rot_pts(pts, cx, cy, tilt)
    # cola
    tail = R([(cx - 70, cy + 10), (cx - 190, cy + 70), (cx - 175, cy + 105), (cx - 150, cy + 85), (cx - 120, cy + 110), (cx - 60, cy + 40)])
    m = mask_of(S, lambda d: d.polygon(tail, fill=255)).filter(ImageFilter.GaussianBlur(3))
    grad_fill(img, m, '#3FD17A', '#2EE6C5', (cx - 60, cy), (cx - 180, cy + 100))
    # ala trasera (batiendo)
    flap = math.sin(TAU * ph * (4 if mode != 'lobby' else 3))
    def wing(alpha, ang_off):
        a0 = -70 + flap * 55 + ang_off
        base = (cx - 10, cy - 30)
        pts = [base]
        for t in np.linspace(0, 1, 18):
            ang = math.radians(a0 - 25 + 50 * t); rr = 210 * (0.55 + 0.45 * math.sin(math.pi * t))
            pts.append((base[0] + math.cos(ang) * rr * 0.55 - 40, base[1] + math.sin(ang) * rr))
        pts = R(pts)
        mm = mask_of(S, lambda d: d.polygon(pts, fill=255)).filter(ImageFilter.GaussianBlur(4))
        grad_fill(img, mm, (184, 255, 240, 230), (46, 230, 197, 120), pts[0], pts[len(pts) // 2], alpha)
    wing(0.35, -18); wing(0.55, 0)
    # cuerpo
    body = R([(cx + 25 + 120 * math.cos(t) * (0.9 if math.cos(t) > 0 else 1.25), cy + 10 + 62 * math.sin(t)) for t in np.linspace(0, TAU, 60)])
    m = mask_of(S, lambda d: d.polygon(body, fill=255)).filter(ImageFilter.GaussianBlur(2))
    grad_fill(img, m, '#2EE6C5', '#3FD17A', (cx + 60, cy - 40), (cx - 40, cy + 70))
    # garganta magenta
    thr = R([(cx + 95 + 40 * math.cos(t), cy + 25 + 30 * math.sin(t)) for t in np.linspace(0, TAU, 30)])
    m = mask_of(S, lambda d: d.polygon(thr, fill=255)).filter(ImageFilter.GaussianBlur(6))
    radial_fill(img, m, '#FF8AC8', '#FF4FA3', (cx + 100, cy + 20), 50)
    # cabeza + pico
    hc = R([(cx + 120, cy - 25)])[0]
    m = mask_of(S, lambda d: d.ellipse((hc[0] - 58, hc[1] - 55, hc[0] + 58, hc[1] + 55), fill=255)).filter(ImageFilter.GaussianBlur(2))
    radial_fill(img, m, '#B8FFF0', '#2EE6C5', (hc[0] - 10, hc[1] - 20), 80)
    beak = R([(cx + 165, cy - 30), (cx + 255, cy - 18), (cx + 165, cy - 10)])
    shape(img, lambda d, f, o, w: d.polygon(beak, fill=f), (60, 40, 80, 255))
    # ojo
    ex, ey = R([(cx + 135, cy - 38)])[0]
    shape(img, lambda d, f, o, w: d.ellipse((ex - 14, ey - 15, ex + 14, ey + 15), fill=f), (22, 18, 30, 255))
    shape(img, lambda d, f, o, w: d.ellipse((ex - 8, ey - 10, ex, ey - 2), fill=f), (255, 255, 255, 255))
    # corazón de luz (la chispa)
    glow(img, cx + 10, cy + 20, 70, '#FFE94A', 170, 60)
    sparkle(img, cx + 10, cy + 20, 18, '#FFFFFF', 0.95)
    wing(0.85, 12)
    if mode in MOVES or lobby:
        for i in range(5):
            u = (ph * 2 + i / 5) % 1
            px_, py_ = back_pos(cx, cy + 20, mode if mode in MOVES else 'move', 150 + u * 100, math.sin(TAU * (u + i * 0.3)) * 30)
            particle(img, 'pluma', px_, py_, 14, ['#2EE6C5', '#FF4FA3', '#B8FFF0'][i % 3], 1 - u, 200 + u * 90)
    return img

_WING = {}
def _vitral_wing():
    if 'w' in _WING: return _WING['w']
    W = S
    yy, xx = np.mgrid[0:W, 0:W].astype(np.float32)
    def wing_poly(up):
        if up:
            p = [(C + 4, C - 18), (C + 50, C - 140), (C + 120, C - 215), (C + 200, C - 228), (C + 240, C - 190), (C + 238, C - 110), (C + 200, C - 45), (C + 120, C - 8), (C + 4, C + 6)]
        else:
            p = [(C + 4, C + 2), (C + 130, C + 8), (C + 200, C + 60), (C + 212, C + 140), (C + 165, C + 205), (C + 95, C + 215), (C + 40, C + 150), (C + 4, C + 40)]
        return p
    m = Image.new('L', (W, W), 0); d = ImageDraw.Draw(m)
    d.polygon(wing_poly(True), fill=255); d.polygon(wing_poly(False), fill=255)
    m = m.filter(ImageFilter.GaussianBlur(14)).point(lambda v: 255 if v > 128 else 0)
    ma = np.asarray(m) > 0
    rnd = np.random.default_rng(9)
    seeds = []
    while len(seeds) < 26:
        x, y = rnd.uniform(C, C + 240), rnd.uniform(C - 240, C + 200)
        if ma[int(y), int(x)]: seeds.append((x, y))
    seeds = np.array(seeds, np.float32)
    dd = np.stack([(xx - sx) ** 2 + (yy - sy) ** 2 for sx, sy in seeds], 0)
    order = np.sort(dd, 0); idx = np.argmin(dd, 0)
    edge = (np.sqrt(order[1]) - np.sqrt(order[0])) < 7
    pal = [hx(c) for c in ('#3D7BFF', '#8E5BFF', '#2ED3C6', '#FFE94A', '#5A8CFF', '#B48CFF', '#45E0D0')]
    cell_col = np.array([pal[(i * 5 + 3) % len(pal)] for i in range(len(seeds))], np.float32)
    col = cell_col[idx]
    # brillo interior por celda (más claro en el centro de la celda)
    lit = np.clip(1.25 - np.sqrt(order[0]) / 55, 0.75, 1.25)[..., None]
    col[..., :3] = np.clip(col[..., :3] * lit + 30 * (lit - 0.75), 0, 255)
    col[..., 3] = 235
    lead = np.array([27, 21, 48, 255], np.float32)
    col[edge] = lead
    # contorno
    border = np.asarray(m.filter(ImageFilter.MinFilter(9))) == 0
    col[border & ma] = lead
    col[~ma] = 0
    wing = Image.fromarray(col.astype(np.uint8), 'RGBA').filter(ImageFilter.GaussianBlur(0.8))
    _WING['w'] = wing
    return wing

def draw_mariposa(skin, mode, ph, lobby=False):
    img = layer(S)
    bob = math.sin(TAU * ph) * (10 if mode not in MOVES else 5)
    cx, cy = C, C + bob
    glow(img, cx, cy, 245, '#9FB8FF', 100, 35)
    wing = _vitral_wing()
    flap = math.cos(TAU * ph * {'idle': 2, 'move': 2, 'move_up': 2, 'move_down': 1}.get(mode, 2))
    open_ = 0.45 + 0.55 * (flap * 0.5 + 0.5)
    if mode == 'move_up': open_ = 0.3 + 0.7 * (flap * 0.5 + 0.5)      # aleteo fuerte para subir
    if mode == 'move_down': open_ = 0.86 + 0.14 * (flap * 0.5 + 0.5)  # planea con las alas abiertas
    halfw = int(S / 2 * open_)
    right = wing.crop((int(C), 0, S, S)).resize((max(2, halfw), S), Image.LANCZOS)
    left = right.transpose(Image.FLIP_LEFT_RIGHT)
    tilt = {'move': 10, 'move_up': -6, 'move_down': 16}.get(mode, 0)
    lay = layer(S)
    lay.alpha_composite(right, (int(cx), int(bob)))
    lay.alpha_composite(left, (int(cx) - halfw, int(bob)))
    if tilt: lay = lay.rotate(-tilt, Image.BICUBIC, center=(cx, cy))
    soft(img, lambda d: None, 0, '#000000', 0)
    # halo de color de las alas
    halo = lay.filter(ImageFilter.GaussianBlur(14)); img.alpha_composite(with_alpha(halo, 0.6))
    img.alpha_composite(lay)
    # cuerpo
    body = mask_of(S, lambda d: d.rounded_rectangle((cx - 16, cy - 120, cx + 16, cy + 120), 16, fill=255))
    if tilt: body = body.rotate(-tilt, Image.BICUBIC, center=(cx, cy))
    grad_fill(img, body.filter(ImageFilter.GaussianBlur(1.5)), '#3B2E6E', '#1B1530', (cx, cy - 120), (cx, cy + 120))
    lay2 = layer(S); d = ImageDraw.Draw(lay2)
    for sgn in (-1, 1):
        pts = bezier((cx + sgn * 5, cy - 115), (cx + sgn * 20, cy - 170), (cx + sgn * 50, cy - 190), (cx + sgn * 70, cy - 200), 20)
        d.line(pts, fill=(59, 46, 110, 255), width=6)
        d.ellipse((pts[-1][0] - 10, pts[-1][1] - 10, pts[-1][0] + 10, pts[-1][1] + 10), fill=(255, 233, 74, 255))
    if tilt: lay2 = lay2.rotate(-tilt, Image.BICUBIC, center=(cx, cy))
    img.alpha_composite(lay2)
    glow(img, cx, cy - 20, 60, '#FFE94A', 190, 70)
    sparkle(img, cx, cy - 20, 16, '#FFFFFF', 1.0)
    hm = mask_of(S, lambda d: d.ellipse((cx - 34, cy - 160, cx + 34, cy - 96), fill=255)).filter(ImageFilter.GaussianBlur(1.5))
    radial_fill(img, hm, '#5A4C9A', '#1B1530', (cx - 8, cy - 140), 50)
    eyes(img, cx, cy - 130, 10, blink=1.0 if (ph * 8) % 8 > 7.3 and mode not in MOVES else 0.0)
    if mode in MOVES or lobby:
        for i in range(6):
            u = (ph * 2 + i / 6) % 1
            if mode in MOVES: px_, py_ = back_pos(cx, cy + (60 if mode == 'move' else 0), mode, 140 + u * 110, math.sin(TAU * (u + i * 0.4)) * 50)
            else: px_, py_ = cx + math.cos(TAU * (i / 6 + ph)) * 215, cy + math.sin(TAU * (i / 6 + ph)) * 215
            particle(img, 'esquirla', px_, py_, 13, ['#3D7BFF', '#8E5BFF', '#2ED3C6', '#FFE94A'][i % 4], (1 - u) if mode in MOVES else 0.9, i * 60 + ph * 360)
    return img

def draw_medusa(skin, mode, ph, lobby=False):
    img = layer(S)
    pulse = math.sin(TAU * ph)
    bob = -pulse * {'move': 6, 'move_up': 20, 'move_down': 6}.get(mode, 14)
    tilt = {'move': 20, 'move_up': 6, 'move_down': -8}.get(mode, 0)
    lenf = {'move_up': 1.15, 'move_down': 0.72}.get(mode, 1.0)      # sube: tentáculos estirados; baja: se abren y suben
    spread = {'move_down': 0.9, 'move_up': -0.25}.get(mode, 0.0)
    cx, cy = C, C - 50 + bob
    glow(img, cx, cy + 40, 240, '#8AF4FF', 100, 35)
    lay = layer(S)
    # tentáculos
    d = ImageDraw.Draw(lay)
    for i in range(7):
        x0 = cx - 95 + i * 32
        pts = []
        for t in np.linspace(0, 1, 30):
            y = cy + 40 + t * (190 + 15 * pulse) * lenf - (45 * t * t * abs(x0 - cx) / 95 if mode == 'move_down' else 0)
            x = x0 + (x0 - cx) * spread * t + math.sin(TAU * (ph + t * 0.9 + i * 0.13)) * (8 if mode == 'move_up' else 18) * t - (60 * t * t if mode == 'move' else 0)
            pts.append((x, y))
        col = (110, 242, 255, 200) if i % 2 == 0 else (255, 138, 216, 200)
        tapered(d, pts, 11, 2, col)
    for i in range(2):
        pts = [(cx - 30 + i * 60 + math.sin(TAU * (ph + t * 0.7 + i * 0.5)) * 26 * t - (50 * t * t if mode == 'move' else 0), cy + 50 + t * 150 * lenf) for t in np.linspace(0, 1, 30)]
        tapered(d, pts, 26, 6, (255, 138, 216, 160))
    halo = lay.filter(ImageFilter.GaussianBlur(8)); img.alpha_composite(with_alpha(halo, 0.8)); img.alpha_composite(lay)
    # campana
    w = 150 * (1 + 0.06 * pulse); h = 125 * (1 - 0.08 * pulse)
    bell = [(cx + math.cos(a) * w, cy - math.sin(a) * h) for a in np.linspace(0, math.pi, 40)]
    sc = [(cx - w + (2 * w) * t, cy + 22 + math.sin(TAU * t * 5) * 9 * (1 - 0.0)) for t in np.linspace(0, 1, 40)]
    m = mask_of(S, lambda d: d.polygon(bell[::-1] + [bell[0]] + sc[::-1], fill=255)).filter(ImageFilter.GaussianBlur(2))
    soft(img, lambda d: d.polygon(bell[::-1] + sc[::-1], fill=255), 16, '#6EF2FF', 0.7)
    radial_fill(img, m, (240, 255, 255, 235), (185, 166, 255, 200), (cx - 30, cy - 70), 200)
    for j in range(5):
        a = math.pi * (0.2 + 0.15 * j); spot = (cx + math.cos(a) * w * 0.62, cy - math.sin(a) * h * 0.55)
        glow(img, spot[0], spot[1], 22, '#FFFFFF', 160, 60)
    soft(img, lambda d: d.arc((cx - w * 0.75, cy - h * 0.85, cx + w * 0.75, cy + h * 0.5), 200, 260, fill=255, width=12), 3, '#FFFFFF', 0.8)
    blink = 1.0 if (ph * 8) % 8 > 7.3 else 0.0
    eyes(img, cx, cy - 25, 16, blink=blink)
    glow(img, cx, cy + 30, 50, '#FFE94A', 160, 50)
    if tilt: img = img.rotate(-tilt, Image.BICUBIC, center=(C, C))
    if mode in MOVES or lobby:
        for i in range(6):
            u = (ph + i / 6) % 1
            particle(img, 'burbuja', C - 120 - u * 100 + (0 if mode in MOVES else 200 * math.cos(TAU * i / 6)), C + 150 - u * 300, 12 + 6 * (i % 2), ['#6EF2FF', '#FF8AD8', '#FFFFFF'][i % 3], math.sin(math.pi * u))
    return img

def draw_fenix(skin, mode, ph, lobby=False):
    img = layer(S)
    flap = math.sin(TAU * ph * {'move': 3, 'move_up': 3}.get(mode, 2))
    if mode == 'move_up': flap *= 1.35                       # aletazos amplios para subir
    if mode == 'move_down': flap = 0.95 + 0.12 * math.sin(TAU * ph * 2)    # desciende planeando con las alas alzadas
    bob = -flap * 10
    tilt = {'move': 15, 'move_up': -8, 'move_down': 28}.get(mode, 0)
    cx, cy = C, C + bob
    glow(img, cx, cy, 250, '#FFE0F0', 110, 40)
    lay = layer(S)
    # cola de plumas
    for j, col in enumerate(('#C9A2FF', '#FF8FC7', '#FFF3B0')):
        for sgn in (-1, 0, 1):
            pts = [(cx + sgn * (30 + j * 8) * t + math.sin(TAU * (ph + t * 0.8 + j * 0.2)) * 22 * t, cy + 60 + t * 190) for t in np.linspace(0, 1, 28)]
            dd = ImageDraw.Draw(lay); tapered(dd, pts, 34 - j * 8, 3, hx(col, 220))
            tip = pts[-1]; dd.ellipse((tip[0] - 14, tip[1] - 14, tip[0] + 14, tip[1] + 14), fill=hx(col, 230))
    # alas
    for sgn in (-1, 1):
        for i in range(9):
            t = i / 8
            ang = math.radians(-90 + sgn * (30 + 85 * t) - sgn * flap * 28 * (0.4 + t))
            base = (cx + sgn * 30, cy - 20)
            L = 120 + 110 * math.sin(math.pi * (0.3 + 0.6 * t))
            tip = (base[0] + math.cos(ang) * L, base[1] + math.sin(ang) * L)
            c0 = ['#FFFFFF', '#FFF3B0', '#FFE94A', '#FFB8DD', '#FF8FC7', '#E6A8F0', '#C9A2FF', '#C9A2FF', '#B48CFF'][i]
            dd = ImageDraw.Draw(lay)
            leaf(dd, (base[0] + tip[0]) / 2, (base[1] + tip[1]) / 2, L, 38, math.degrees(ang), hx(c0, 235))
    halo = lay.filter(ImageFilter.GaussianBlur(10)); img.alpha_composite(with_alpha(halo, 0.9)); img.alpha_composite(lay)
    # cuerpo y cabeza
    m = mask_of(S, lambda d: d.ellipse((cx - 50, cy - 70, cx + 50, cy + 90), fill=255)).filter(ImageFilter.GaussianBlur(2))
    radial_fill(img, m, '#FFFFFF', '#FFE94A', (cx, cy - 20), 120)
    hc = (cx, cy - 95)
    m = mask_of(S, lambda d: d.ellipse((hc[0] - 44, hc[1] - 42, hc[0] + 44, hc[1] + 42), fill=255)).filter(ImageFilter.GaussianBlur(2))
    radial_fill(img, m, '#FFFFFF', '#FFF3B0', (hc[0] - 10, hc[1] - 15), 60)
    lay = layer(S); dd = ImageDraw.Draw(lay)
    for j, a in enumerate((-30, 0, 30)):
        pts = bezier((hc[0], hc[1] - 30), (hc[0] + a * 0.6, hc[1] - 70), (hc[0] + a * 1.5, hc[1] - 90), (hc[0] + a * 2.0 + math.sin(TAU * ph + j) * 8, hc[1] - 115), 20)
        tapered(dd, pts, 14, 3, hx(['#FF8FC7', '#FFE94A', '#C9A2FF'][j], 255))
        dd.ellipse((pts[-1][0] - 9, pts[-1][1] - 9, pts[-1][0] + 9, pts[-1][1] + 9), fill=hx(['#FF8FC7', '#FFE94A', '#C9A2FF'][j]))
    dd.polygon([(hc[0] - 9, hc[1] + 8), (hc[0] + 9, hc[1] + 8), (hc[0], hc[1] + 30)], fill=(255, 143, 199, 255))
    img.alpha_composite(lay)
    blink = 1.0 if (ph * 8) % 8 > 7.3 else 0.0
    eyes(img, hc[0], hc[1] - 6, 11, blink=blink)
    glow(img, cx, cy + 10, 60, '#FFE94A', 190, 70); sparkle(img, cx, cy + 10, 18, '#FFFFFF', 1)
    if tilt: img = img.rotate(-tilt, Image.BICUBIC, center=(C, C))
    if mode in MOVES or lobby:
        for i in range(6):
            u = (ph + i / 6) % 1
            if mode in ('move_up', 'move_down'): px_, py_ = back_pos(C, C, mode, 120 + u * 130, math.sin(TAU * (u + i / 3)) * 60)
            else: px_, py_ = C - 100 - u * 130 + (0 if mode == 'move' else 220 * math.cos(TAU * i / 6)), C + 60 + u * 140
            particle(img, 'pluma', px_, py_, 14, ['#FFF3B0', '#FF8FC7', '#C9A2FF'][i % 3], math.sin(math.pi * u), 100 + u * 200)
    return img

def draw_dragon(skin, mode, ph, lobby=False):
    img = layer(S)
    glow(img, C, C, 250, '#FFF0A0', 95, 35)
    n = 34
    pts = []
    amp = 70 if mode != 'move' else 45
    for i in range(n):
        t = i / (n - 1)
        x = C + 170 - t * 360
        y = C + 10 + math.sin(TAU * (t * 1.3 - ph)) * amp * (0.35 + 0.65 * t) + (math.sin(TAU * ph) * 8)
        pts.append((x, y))
    if mode == 'idle' or lobby:
        pts = [(C + 125 - 270 * t, C - 70 + 170 * t + math.sin(TAU * (t * 1.4 - ph)) * 55 * (0.3 + 0.7 * t) + math.sin(TAU * ph) * 8) for t in np.linspace(0, 1, n)]
    lay = layer(S); d = ImageDraw.Draw(lay)
    # aleta dorsal
    for i in range(1, n - 3, 2):
        x, y = pts[i]; x2, y2 = pts[i + 1]
        ang = math.atan2(y2 - y, x2 - x) - math.pi / 2
        r = 30 * (1 - i / n) + 8
        d.polygon([(x, y), (x2, y2), ((x + x2) / 2 + math.cos(ang) * r * 1.6, (y + y2) / 2 + math.sin(ang) * r * 1.6)], fill=(127, 231, 255, 220))
    for i in range(n - 1, -1, -1):
        t = i / (n - 1); r = 40 * (1 - t) + 9
        c0 = np.array(hx('#FFD95A'), float) * (1 - t) + np.array(hx('#7FE7FF'), float) * t
        x, y = pts[i]
        d.ellipse((x - r, y - r, x + r, y + r), fill=tuple(int(v) for v in c0[:3]) + (255,))
        d.arc((x - r * 0.8, y - r * 0.9, x + r * 0.8, y + r * 0.5), 200, 340, fill=(255, 246, 200, 255), width=max(2, int(r * 0.18)))
    halo = lay.filter(ImageFilter.GaussianBlur(12)); img.alpha_composite(with_alpha(halo, 0.8)); img.alpha_composite(lay)
    # cabeza
    hx0, hy0 = pts[0]; nx, ny = pts[2]
    ang = math.degrees(math.atan2(hy0 - ny, hx0 - nx))
    lay = layer(S); d = ImageDraw.Draw(lay)
    head = rot_pts([(hx0 - 35, hy0 - 40), (hx0 + 45, hy0 - 32), (hx0 + 95, hy0 - 6), (hx0 + 95, hy0 + 14), (hx0 + 40, hy0 + 34), (hx0 - 35, hy0 + 40)], hx0, hy0, ang)
    d.polygon(head, fill=(255, 217, 90, 255))
    for sgn in (-1, 1):
        o = 0 if sgn < 0 else 22
        horn = rot_pts(bezier((hx0 - 10 + o, hy0 - 30), (hx0 - 35 + o, hy0 - 75), (hx0 - 70 + o, hy0 - 85), (hx0 - 95 + o * 0.5, hy0 - 105 + o), 16), hx0, hy0, ang)
        tapered(d, horn, 14, 3, (255, 246, 200, 255))
        wh = rot_pts([(hx0 + 80, hy0 + sgn * 8)] + [(hx0 + 80 - t * 120, hy0 + sgn * (14 + t * 30) + math.sin(TAU * (ph + t)) * 14) for t in np.linspace(0.05, 1, 16)], hx0, hy0, ang)
        tapered(d, wh, 6, 1, (127, 231, 255, 230))
    img.alpha_composite(lay)
    e = rot_pts([(hx0 + 22, hy0 - 12)], hx0, hy0, ang)[0]
    shape(img, lambda dd, f, o, w: dd.ellipse((e[0] - 11, e[1] - 11, e[0] + 11, e[1] + 11), fill=f), (22, 18, 30, 255))
    shape(img, lambda dd, f, o, w: dd.ellipse((e[0] - 6, e[1] - 7, e[0], e[1] - 1), fill=f), (255, 255, 255, 255))
    f = rot_pts([(hx0 - 8, hy0 - 22)], hx0, hy0, ang)[0]
    glow(img, f[0], f[1], 55, '#FFE94A', 200, 80); sparkle(img, f[0], f[1], 16, '#FFFFFF', 1)
    if mode == 'move' or lobby:
        for i in range(6):
            u = (ph + i / 6) % 1
            tx, ty = pts[-1]
            particle(img, 'escama', tx - u * 80 + (0 if mode == 'move' else 0), ty + math.sin(TAU * (u + i * 0.3)) * 30 - u * 40, 12, ['#FFD95A', '#7FE7FF', '#FFF6C8'][i % 3], 1 - u)
    return img

def draw_ciervo(skin, mode, ph, lobby=False):
    img = layer(S)
    bob = math.sin(TAU * ph) * (8 if mode not in MOVES else 4)
    cx, cy = C, C + bob
    step = math.sin(TAU * ph * (2 if mode == 'move' else 1))
    if mode == 'move_up': step = 0.9 + 0.1 * math.sin(TAU * ph); cy -= 10 * math.sin(TAU * ph)     # salto: patas recogidas
    if mode == 'move_down': step = -0.9 + 0.1 * math.sin(TAU * ph)
    glow(img, cx, cy, 250, '#9FC2FF', 100, 35)
    # silueta-nebulosa de un ciervo de perfil (mirando a la derecha)
    head = (cx + 105, cy - 85)
    body = [(cx - 120, cy - 20), (cx - 60, cy - 45), (cx + 50, cy - 45), (cx + 85, cy - 70), head, (cx + 150, cy - 70), (cx + 140, cy - 50), (cx + 100, cy - 40), (cx + 85, cy + 10),
            (cx + 80, cy + 30)]
    legs = [((cx + 70, cy + 30), (cx + 85 + step * 18, cy + 150)), ((cx + 40, cy + 30), (cx + 30 - step * 18, cy + 150)),
            ((cx - 85, cy + 25), (cx - 95 + step * 18, cy + 150)), ((cx - 115, cy + 15), (cx - 130 - step * 18, cy + 145))]
    sil = [(cx - 130, cy - 10), (cx - 60, cy - 50), (cx + 50, cy - 48), (cx + 85, cy - 75), (cx + 100, cy - 105), (cx + 125, cy - 108), (cx + 160, cy - 75), (cx + 150, cy - 62),
           (cx + 110, cy - 50), (cx + 95, cy + 30), (cx - 115, cy + 30)]
    m = mask_of(S, lambda d: (d.polygon(sil, fill=255), [d.line((a, b), fill=255, width=26) for a, b in legs])).filter(ImageFilter.GaussianBlur(10))
    grad_fill(img, m, (59, 107, 255, 170), (15, 30, 90, 200), (cx, cy - 100), (cx, cy + 150))
    # nebulosa: puntitos
    rnd = random.Random(19); mm = np.asarray(m)
    for i in range(70):
        x, y = rnd.uniform(cx - 140, cx + 170), rnd.uniform(cy - 120, cy + 150); off = rnd.random()
        if mm[int(min(S - 1, y)), int(min(S - 1, x))] > 80:
            tw = 0.5 + 0.5 * math.sin(TAU * (ph * 2 + off))
            glow(img, x, y, 6 + 4 * tw, '#FFFFFF', int(150 * tw), int(60 * tw))
    # astas (ramificadas) y líneas de constelación
    lay = layer(S); d = ImageDraw.Draw(lay)
    nodes = []
    def antler(x, y, ang, L, depth):
        x2, y2 = x + math.cos(ang) * L, y + math.sin(ang) * L
        d.line((x, y, x2, y2), fill=(159, 194, 255, 230), width=5)
        nodes.append((x2, y2))
        if depth > 0:
            antler(x2, y2, ang - 0.45, L * 0.68, depth - 1); antler(x2, y2, ang + 0.4, L * 0.62, depth - 1)
    antler(head[0] - 4, head[1] - 10, math.radians(-120), 62, 2)
    antler(head[0] + 14, head[1] - 12, math.radians(-75), 58, 2)
    key = [(cx - 120, cy - 15), (cx - 60, cy - 45), (cx + 50, cy - 45), (cx + 90, cy - 72), head, (cx + 150, cy - 70),
           (cx + 85, cy + 20), legs[0][1], legs[1][1], (cx - 85, cy + 20), legs[2][1], legs[3][1]]
    links = [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (2, 6), (6, 7), (6, 8), (1, 9), (9, 10), (9, 11), (0, 9)]
    for a, b in links: d.line((key[a], key[b]), fill=(200, 220, 255, 200), width=4)
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(1)))
    for i, (x, y) in enumerate(key + nodes):
        tw = 0.6 + 0.4 * math.sin(TAU * (ph * 2 + i * 0.29))
        sparkle(img, x, y, (9 if i < len(key) else 7) * (0.8 + 0.4 * tw), '#FFFFFF', tw, 45 * (i % 2))
    e = (head[0] + 18, head[1] + 2)
    glow(img, e[0], e[1], 14, '#FFFFFF', 220, 80)
    glow(img, cx + 60, cy - 15, 55, '#FFE94A', 190, 70); sparkle(img, cx + 60, cy - 15, 16, '#FFF6B0', 1)
    if mode == 'move_up': img = img.rotate(28, Image.BICUBIC, center=(C, C))      # se encabrita y salta hacia arriba
    if mode == 'move_down': img = img.rotate(-24, Image.BICUBIC, center=(C, C))   # aterriza con las patas delanteras estiradas
    if mode in MOVES or lobby:
        for i in range(6):
            u = (ph + i / 6) % 1
            if mode in MOVES: px_, py_ = back_pos(cx, cy, mode, 150 + u * 90, math.sin(TAU * (u + i * 0.3)) * 60)
            else: px_, py_ = cx + math.cos(TAU * (i / 6 + ph)) * 220, cy + math.sin(TAU * (i / 6 + ph)) * 210
            sparkle(img, px_, py_, 10, '#FFFFFF' if i % 2 else '#FFE94A', 1 - u if mode in MOVES else 0.8)
    return img

def draw_dragon_v2(skin, mode, ph, lobby=False):
    from dragon2 import dragon_frame
    return dragon_frame('idle' if lobby else mode, ph, S, lobby=lobby)

DRAW = dict(luciernaga=draw_firefly, estrella=draw_estrella, colibri=draw_colibri, mariposa=draw_mariposa, medusa=draw_medusa,
            fenix=draw_fenix, dragon=draw_dragon_v2, ciervo=draw_ciervo)

FIT = 0.84  # las criaturas grandes se reducen para no tocar el borde del fotograma

def draw(skin, mode, ph):
    fn = DRAW[skin['cuerpo']]
    im = fn(skin, 'idle', ph, lobby=True) if mode == 'lobby' else fn(skin, mode, ph)
    if skin['cuerpo'] not in ('luciernaga', 'dragon'):   # el dragón v2 ya está encajado a 512 y usa casi todo el fotograma
        k = int(S * FIT); sm = im.convert('RGBa').resize((k, k), Image.LANCZOS).convert('RGBA')
        im = layer(S); im.alpha_composite(sm, ((S - k) // 2, (S - k) // 2))
    return im
