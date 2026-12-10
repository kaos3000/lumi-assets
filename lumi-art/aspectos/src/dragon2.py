"""Dragón de luz v2: serpiente oriental de luz. Dibujo a 512 px (o cualquier lienzo) a partir de una línea central."""
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from lib import hx, glow, sparkle, layer, tapered, rot_pts, with_alpha, soft, bezier

TAU = 2 * math.pi
GOLD, GOLD_L, GOLD_D = '#FFCF3F', '#FFF3B8', '#D9A21F'
CYAN, CYAN_D, BLUE = '#55DDFF', '#2F96F0', '#16509A'
SUN = '#FFE94A'

def catmull(pts, n=200):
    P = [pts[0]] + list(pts) + [pts[-1]]; out = []
    seg = len(pts) - 1
    for i in range(n):
        u = i / (n - 1) * seg; k = min(int(u), seg - 1); t = u - k
        p0, p1, p2, p3 = P[k], P[k + 1], P[k + 2], P[k + 3]
        t2, t3 = t * t, t * t * t
        out.append(tuple(0.5 * ((2 * p1[j]) + (-p0[j] + p2[j]) * t + (2 * p0[j] - 5 * p1[j] + 4 * p2[j] - p3[j]) * t2 + (-p0[j] + 3 * p1[j] - 3 * p2[j] + p3[j]) * t3) for j in (0, 1)))
    return out

def resample(pts, n):
    p = np.array(pts, float); d = np.r_[0, np.cumsum(np.hypot(*np.diff(p, axis=0).T))]
    s = np.linspace(0, d[-1], n)
    return list(zip(np.interp(s, d, p[:, 0]), np.interp(s, d, p[:, 1]))), d[-1]

def lerpc(a, b, t):
    a, b = np.array(hx(a), float), np.array(hx(b), float); return tuple(int(v) for v in a + (b - a) * t)

def radius(t, R):
    # cuello fino -> cuerpo -> cola afilada
    if t < 0.06: return R * (0.62 + 0.38 * t / 0.06)
    if t < 0.3: return R
    return R * max(0.3, 1 - (t - 0.3) / 0.7 * 0.7)

def draw_dragon(img, center, ph, R=34, lobby=False, detail=1.0):
    """center: línea central de cabeza a cola (coordenadas del lienzo). R: radio del cuerpo."""
    W = img.size[0]
    pts, L = resample(center, 90)
    n = len(pts)
    P = np.array(pts)
    F = np.zeros_like(P); F[1:-1] = P[:-2] - P[2:]; F[0] = P[0] - P[1]; F[-1] = P[-2] - P[-1]   # hacia la cabeza
    F /= (np.hypot(F[:, 0], F[:, 1])[:, None] + 1e-6)
    hf = F[0]
    # normal "arriba" del lomo: la que apunta hacia -y en un dragón mirando a la derecha; se fija con la cabeza para que no gire
    N = np.stack([F[:, 1], -F[:, 0]], 1)
    if hf[0] < -0.2: N = -N            # (por si la cabeza mira a la izquierda)
    rr = [radius(i / (n - 1), R) for i in range(n)]
    hx0, hy0 = pts[0]
    head_ang = math.degrees(math.atan2(hf[1], hf[0]))

    # ---- aura
    glow(img, P[:, 0].mean(), P[:, 1].mean(), R * 7.5, '#FFF0A0', 80, 30)

    # ---- cola en llama de luz (detrás): lenguas que ondulan
    tx, ty = pts[-1]; tf = -F[-1]; tn = N[-1]
    for li, (col, w, Ls) in enumerate((('#3FA9FF', 1.0, 1.0), ('#7FE7FF', 0.8, 0.9), (GOLD_L, 0.55, 0.72), ('#FFFFFF', 0.3, 0.5))):
        lay = layer(W); d = ImageDraw.Draw(lay)
        for k5 in range(5):
            off = (k5 - 2) / 2
            fl = 1 + 0.18 * math.sin(TAU * (ph * 2 + k5 * 0.37 + li * 0.2))
            Lf = R * 3.7 * Ls * fl * (1 - 0.22 * abs(off))
            sway = math.sin(TAU * (ph * 2 - k5 * 0.2)) * R * 0.7
            ex = tx + tf[0] * Lf + tn[0] * (off * R * 1.3 + sway); ey = ty + tf[1] * Lf + tn[1] * (off * R * 1.3 + sway)
            c = bezier((tx, ty), (tx + tf[0] * Lf * 0.35 + tn[0] * off * R * 0.9, ty + tf[1] * Lf * 0.35 + tn[1] * off * R * 0.9),
                       (ex - tf[0] * Lf * 0.3 - tn[0] * sway * 0.5, ey - tf[1] * Lf * 0.3 - tn[1] * sway * 0.5), (ex, ey), 24)
            tapered(d, c, R * 1.25 * w, 1.5, hx(col, 255))
        img.alpha_composite(with_alpha(lay.filter(ImageFilter.GaussianBlur(R * 0.3)), 0.9))
        img.alpha_composite(with_alpha(lay.filter(ImageFilter.GaussianBlur(R * 0.06)), 0.8 if li < 3 else 1.0))

    # ---- melena (detrás de la cabeza y el cuello)
    lay = layer(W); d = ImageDraw.Draw(lay)
    for k in range(13 if detail >= 1 else 9):
        u = k / 12
        i0 = int(1 + u * 9)
        bx, by = pts[i0]
        f = F[i0]; nn = N[i0]
        Lm = R * (2.2 + 1.2 * math.sin(math.pi * u))
        wav = math.sin(TAU * (ph + u * 0.7)) * R * 0.5
        c = bezier((bx + nn[0] * rr[i0] * 0.6, by + nn[1] * rr[i0] * 0.6),
                   (bx + nn[0] * Lm * 0.6 - f[0] * Lm * 0.3, by + nn[1] * Lm * 0.6 - f[1] * Lm * 0.3),
                   (bx + nn[0] * Lm * 0.8 - f[0] * Lm * 0.8 + wav * nn[0], by + nn[1] * Lm * 0.8 - f[1] * Lm * 0.8 + wav * nn[1]),
                   (bx + nn[0] * Lm * 0.5 - f[0] * Lm * 1.3 + wav, by + nn[1] * Lm * 0.5 - f[1] * Lm * 1.3 + wav * 0.5), 20)
        col = ['#BFF3FF', '#7FE7FF', '#FFFFFF', '#9FE0FF'][k % 4]
        tapered(d, c, R * 0.55, 1.5, hx(col, 235))
    img.alpha_composite(with_alpha(lay.filter(ImageFilter.GaussianBlur(R * 0.35)), 0.9)); img.alpha_composite(lay)

    # ---- cuerpo: contorno azul, base con degradado oro->cian, vientre crema, escamas
    rim = layer(W); base = layer(W); belly = layer(W)
    dr, db, dbe = ImageDraw.Draw(rim), ImageDraw.Draw(base), ImageDraw.Draw(belly)
    leg_at = (0.2, 0.5)
    legs = []
    for i in range(n - 1, -1, -1):
        t = i / (n - 1); x, y = pts[i]; r = rr[i]
        dr.ellipse((x - r - 3, y - r - 3, x + r + 3, y + r + 3), fill=hx(BLUE, 255))
        c = lerpc(GOLD, CYAN, min(1, max(0, (t - 0.25) / 0.65)))
        db.ellipse((x - r, y - r, x + r, y + r), fill=c)
        bx, by = x - N[i][0] * r * 0.5, y - N[i][1] * r * 0.5; br = r * 0.36
        dbe.ellipse((bx - br, by - br, bx + br, by + br), fill=lerpc(GOLD_L, '#E6FBFF', min(1, t * 1.4)))
    # patas (detrás del vientre, sobre el contorno)
    lay = layer(W); d = ImageDraw.Draw(lay)
    for la in leg_at:
        i = int(la * (n - 1)); x, y = pts[i]; f = F[i]; nn = N[i]; r = rr[i]
        sw = math.sin(TAU * (ph * 2 + la))
        k1 = (x - nn[0] * r * 0.8, y - nn[1] * r * 0.8)
        kn = (k1[0] - nn[0] * R * 0.9 + f[0] * R * 0.5 * sw, k1[1] - nn[1] * R * 0.9 + f[1] * R * 0.5 * sw)
        ft = (kn[0] - f[0] * R * 0.7 + (-nn[0]) * R * 0.25, kn[1] - f[1] * R * 0.7 + (-nn[1]) * R * 0.25)
        tapered(d, [k1, kn, ft], R * 0.62, R * 0.36, hx(BLUE, 255)); tapered(d, [k1, kn, ft], R * 0.48, R * 0.26, hx(GOLD, 255))
        for cc in (-0.5, 0, 0.5):
            tip = (ft[0] - f[0] * R * 0.35 + nn[0] * cc * R * 0.4 - nn[0] * R * 0.15, ft[1] - f[1] * R * 0.35 + nn[1] * cc * R * 0.4 - nn[1] * R * 0.15)
            tapered(d, [ft, tip], R * 0.16, 1, hx('#FFFFFF', 255))
    img.alpha_composite(with_alpha(base.filter(ImageFilter.GaussianBlur(R * 0.6)), 0.85))
    img.alpha_composite(rim.filter(ImageFilter.GaussianBlur(1)))
    img.alpha_composite(lay)
    img.alpha_composite(base)
    # sombreado del lomo (banda más clara arriba)
    hi = layer(W); dh = ImageDraw.Draw(hi)
    for i in range(n - 1, -1, -1):
        x, y = pts[i]; r = rr[i]
        hx_, hy_ = x + N[i][0] * r * 0.5, y + N[i][1] * r * 0.5; hr = r * 0.28
        dh.ellipse((hx_ - hr, hy_ - hr, hx_ + hr, hy_ + hr), fill=(255, 255, 235, 70))
    img.alpha_composite(hi.filter(ImageFilter.GaussianBlur(R * 0.2)))
    img.alpha_composite(with_alpha(belly.filter(ImageFilter.GaussianBlur(1)), 0.95))
    # escamas: filas de arcos en U abiertos hacia la cabeza
    sc = layer(W); ds = ImageDraw.Draw(sc)
    step = max(2, int(R * 0.42 / max(1e-6, L / n)))
    for i in range(3, n - 3, step):
        t = i / (n - 1); x, y = pts[i]; f = F[i]; nn = N[i]; r = rr[i]
        s = r * 0.33
        for row in (-0.05, 0.42, 0.85):
            if row < 0.1 and t > 0.7: continue
            off = ((i // step) % 2) * 0.0
            cx, cy = x + nn[0] * r * (row - 0.15), y + nn[1] * r * (row - 0.15)
            arc = [(cx + s * (math.cos(a) * nn[0] - math.sin(a) * f[0] * -1 * -1), cy + s * (math.cos(a) * nn[1] - math.sin(a) * f[1])) for a in np.linspace(-math.pi / 2, math.pi / 2, 9)]
            arc = [(cx + s * (math.sin(a) * nn[0] - math.cos(a) * f[0]), cy + s * (math.sin(a) * nn[1] - math.cos(a) * f[1])) for a in np.linspace(-math.pi / 2, math.pi / 2, 9)]
            c = (201, 140, 20, 230) if t < 0.45 else (25, 120, 200, 220)
            ds.line(arc, fill=c, width=max(1, int(R * 0.08)))
    img.alpha_composite(sc)
    # destellos que recorren las escamas (brillo)
    for k in range(4 if not lobby else 7):
        u = (ph + k / (4 if not lobby else 7)) % 1
        i = int(0.08 * n + u * 0.8 * n); x, y = pts[i]; r = rr[i]
        sparkle(img, x + N[i][0] * r * 0.4, y + N[i][1] * r * 0.4, R * 0.42 * math.sin(math.pi * u) + 2, '#FFFFFF', math.sin(math.pi * u))
    # aleta dorsal de luz
    fin = layer(W); dfn = ImageDraw.Draw(fin)
    for i in range(6, int(n * 0.85), max(2, step)):
        t = i / (n - 1); x, y = pts[i]; f = F[i]; nn = N[i]; r = rr[i]
        hgt = R * (0.6 - 0.35 * t) * (1 + 0.15 * math.sin(TAU * (ph * 2 - t * 3)))
        base0 = (x + nn[0] * r * 0.85 + f[0] * r * 0.3, y + nn[1] * r * 0.85 + f[1] * r * 0.3)
        base1 = (x + nn[0] * r * 0.85 - f[0] * r * 0.5, y + nn[1] * r * 0.85 - f[1] * r * 0.5)
        tip = (x + nn[0] * (r + hgt) - f[0] * r * 0.6, y + nn[1] * (r + hgt) - f[1] * r * 0.6)
        dfn.polygon([base0, tip, base1], fill=hx('#BFF3FF', 230))
    img.alpha_composite(with_alpha(fin.filter(ImageFilter.GaussianBlur(R * 0.2)), 0.8)); img.alpha_composite(fin)

    # ---- cabeza (en local mirando a +x, luego se gira)
    k = R / 25.0
    HS = int(R * 9)
    hl = Image.new('RGBA', (HS, HS), (0, 0, 0, 0)); c0 = HS / 2
    d = ImageDraw.Draw(hl)
    def Q(pts_): return [(c0 + (x if x < 20 else 20 + (x - 20) * 0.72) * k * 1.12, c0 + y * k * 1.12) for x, y in pts_]
    jaw = math.sin(TAU * ph) * 3
    # cuernos (detrás): astas ramificadas
    for side, dy in ((-1, -1.0), (1, -0.7)):
        ox = -6 if side < 0 else 6
        main = bezier((ox - 10, -24), (ox - 30, -60), (ox - 62, -78), (ox - 98, -84 + 14 * (side > 0)), 20)
        tapered(d, Q(main), 13 * k, 3 * k, hx(GOLD_L, 255))
        br = main[9]; tapered(d, Q([br, (br[0] + 4, br[1] - 30)]), 8 * k, 2 * k, hx(GOLD_L, 255))
        br = main[15]; tapered(d, Q([br, (br[0] - 2, br[1] - 22)]), 6 * k, 2 * k, hx(GOLD_L, 255))
    # crin/papada bajo la mandíbula
    for j in range(4):
        tapered(d, Q(bezier((-4 + j * 8, 18), (-14 + j * 6, 36), (-30 + j * 4, 44), (-46 + j * 2, 52 + 4 * math.sin(TAU * ph + j)), 12)), 9 * k, 2 * k, hx('#BFF3FF', 240))
    # cabeza redondeada: cráneo + hocico + mandíbula (estilo dragón oriental tierno)
    def blob(fn, fill):
        fn(d, fill)
    out_pts = [(-34, -10), (-26, -32), (0, -40), (26, -34), (46, -24), (74, -20), (88, -12), (90, 2), (80, 10), (50, 10)]
    jw = [(50, 10), (76, 14 + jaw), (84, 22 + jaw), (60, 28 + jaw), (24, 30), (-12, 28), (-32, 14)]
    big = [(x * 1.07, y * 1.09) for x, y in out_pts + jw]
    d.polygon(Q(big), fill=hx(BLUE, 255))
    d.polygon(Q(out_pts + jw), fill=hx(GOLD, 255))
    d.ellipse(Q([(78, -16), (96, 4)]), fill=hx(GOLD, 255))                                   # nariz bulbosa
    d.polygon(Q([(-24, 12), (50, 14), (78, 18 + jaw), (60, 26 + jaw), (20, 28), (-14, 26)]), fill=hx(GOLD_L, 255))
    d.polygon(Q([(-18, -30), (10, -36), (40, -24), (14, -18), (-12, -18)]), fill=hx('#FFF0A0', 255))   # brillo
    for j in range(3):                                                                       # escamas de la frente
        d.arc(Q([(-20 + j * 12, -22), (-8 + j * 12, -10)]), 0, 180, fill=hx(GOLD_D, 255), width=max(1, int(2.5 * k)))
    d.polygon(Q([(4, -24), (36, -26), (46, -16), (16, -16)]), fill=hx(GOLD_D, 255))              # ceja
    d.ellipse(Q([(10, -18), (36, 4)]), fill=(255, 255, 255, 255))                               # ojo grande
    d.ellipse(Q([(18, -16), (36, 2)]), fill=(20, 28, 60, 255))
    d.ellipse(Q([(26, -13), (32, -7)]), fill=(255, 255, 255, 255))
    d.ellipse(Q([(20, -4), (23, -1)]), fill=(255, 255, 255, 220))
    d.ellipse(Q([(86, -10), (91, -5)]), fill=(30, 60, 110, 255))                                # orificio nasal
    for tx_ in (60, 70):
        d.polygon(Q([(tx_, 11), (tx_ + 4, 11), (tx_ + 2, 17)]), fill=(255, 255, 255, 255))
    # bigotes de luz (largos, ondulantes, hacia atrás)
    wl = layer(HS); dw = ImageDraw.Draw(wl)
    for side, y0 in ((-1, -4), (1, 6)):
        pts_w = [(88, y0)]
        for j in range(1, 24):
            u = j / 23
            pts_w.append((88 - u * 200, y0 + side * u * 40 + math.sin(TAU * (ph - u * 1.2)) * 16 * u))
        tapered(dw, Q(pts_w), 6 * k, 1.2 * k, hx('#BFF3FF', 255))
    hl.alpha_composite(with_alpha(wl.filter(ImageFilter.GaussianBlur(3 * k)), 1.0)); hl.alpha_composite(wl)
    # sol en la frente
    sx, sy = c0 + 6 * k, c0 - 30 * k
    glow(hl, sx, sy, 60 * k, SUN, 240, 120)
    ImageDraw.Draw(hl).ellipse((sx - 9 * k, sy - 9 * k, sx + 9 * k, sy + 9 * k), fill=hx(SUN, 255))
    sparkle(hl, sx, sy, 20 * k, '#FFFFFF', 1.0, ph * 90)
    for j in range(8):
        a = TAU * j / 8 + ph * TAU / 4
        L1, L2 = 13 * k, (27 + 6 * math.sin(TAU * (ph * 2 + j / 2))) * k
        ImageDraw.Draw(hl).line((sx + math.cos(a) * L1, sy + math.sin(a) * L1, sx + math.cos(a) * L2, sy + math.sin(a) * L2), fill=hx(SUN, 230), width=max(1, int(3 * k)))
    flipv = abs(head_ang) > 90
    if flipv: hl = hl.transpose(Image.FLIP_TOP_BOTTOM)
    hr_ = hl.rotate(-head_ang, Image.BICUBIC)
    img.alpha_composite(hr_, (int(hx0 - HS / 2), int(hy0 - HS / 2)))

    # ---- motas de luz sueltas
    if lobby:
        for j in range(10):
            a = TAU * (j / 10 + ph); rr_ = R * 6.2 + R * 0.4 * math.sin(TAU * (ph * 2 + j / 5))
            sparkle(img, W / 2 + math.cos(a) * rr_, W / 2 + math.sin(a) * rr_ * 0.9, R * 0.28, '#FFF6C8' if j % 2 else '#BFF3FF', 0.85)
    return img

# ---------------------------------------------------------------- poses
def path_idle(ph, S=512, wave=10):
    ctrl = [(352, 128), (280, 146), (196, 196), (160, 278), (236, 328), (336, 330), (384, 392), (330, 452), (240, 462), (150, 446)]
    ctrl = [(x * S / 512, y * S / 512) for x, y in ctrl]
    c = catmull(ctrl, 260); P = np.array(c)
    F = np.gradient(P, axis=0); F /= np.hypot(F[:, 0], F[:, 1])[:, None] + 1e-6
    Nn = np.stack([-F[:, 1], F[:, 0]], 1)
    t = np.linspace(0, 1, len(c))
    amp = wave * S / 512 * (0.25 + 0.75 * t)
    off = np.sin(TAU * (t * 3 - ph))[:, None] * amp[:, None]
    P = P + Nn * off
    P[:, 1] += math.sin(TAU * ph) * 6 * S / 512
    return [tuple(p) for p in P]

def path_wave(ph, head, direction, length, amp, S=512, lean=0.0):
    """direction: vector unitario de avance (la cabeza va delante). El cuerpo ondula en perpendicular."""
    dx, dy = direction; nx, ny = -dy, dx
    out = []
    for t in np.linspace(0, 1, 220):
        a = amp * min(1, t * 3.5) * math.sin(TAU * (t * 1.25 - ph))
        x = head[0] - dx * t * length + nx * a + lean * t * length
        y = head[1] - dy * t * length + ny * a
        out.append((x, y))
    return out

def dragon_frame(mode, ph, S=512, lobby=False):
    img = layer(S); k = S / 512
    if mode == 'idle':
        draw_dragon(img, path_idle(ph, S), ph, R=34 * k, lobby=lobby)
    elif mode == 'move':
        draw_dragon(img, path_wave(ph, (372 * k, 238 * k), (1, 0), 245 * k, 46 * k), ph, R=37 * k)
    elif mode == 'move_up':
        # sube ondulando, cabeza ligeramente a la derecha; la cola se queda abajo a la izquierda
        draw_dragon(img, path_wave(ph, (282 * k, 108 * k), (0.28, -0.96), 232 * k, 54 * k), ph, R=36 * k)
    elif mode == 'move_down':
        draw_dragon(img, path_wave(ph, (282 * k, 404 * k), (0.28, 0.96), 232 * k, 54 * k), ph, R=36 * k)
    # encaje fijo por pose (sin variar entre fotogramas, para no temblar): escala y desplazamiento
    sc, dx, dy = FITPOSE[mode]
    if (sc, dx, dy) != (1, 0, 0):
        w = int(S * sc); sm = img.convert('RGBa').resize((w, w), Image.LANCZOS).convert('RGBA')
        img = layer(S); img.alpha_composite(sm, (int((S - w) / 2 + dx * k), int((S - w) / 2 + dy * k)))
    return img

FITPOSE = dict(idle=(0.88, 2, 4), move=(0.93, 16, 0), move_up=(0.9, 0, 34), move_down=(0.9, 0, -34))
