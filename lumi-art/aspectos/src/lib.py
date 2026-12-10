"""Primitivas de dibujo con supersampling (lienzo 4x) y utilidades RGBA."""
import math, colorsys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageChops

SS = 4  # supersampling

def hx(c, a=255):
    return (int(c[1:3], 16), int(c[3:5], 16), int(c[5:7], 16), a)

def hsv2rgb(h, s, v, a=255):
    r, g, b = colorsys.hsv_to_rgb((h % 360) / 360, s, v)
    return (int(r * 255), int(g * 255), int(b * 255), a)

def rainbow(u, s=0.65, v=1.0, a=255):
    """u en [0,1): tono que salta la franja naranja reservada 12–40° (44°→360°→12°)."""
    return hsv2rgb((44 + (u % 1.0) * 328) % 360, s, v, a)

def layer(sz):
    return Image.new('RGBA', (sz, sz), (0, 0, 0, 0))

def down(img, size):
    """Reducción con alfa premultiplicado (bordes limpios)."""
    return img.convert('RGBa').resize((size, size), Image.LANCZOS).convert('RGBA')

def with_alpha(img, k):
    if k >= 0.999: return img
    im = img.copy(); im.putalpha(im.getchannel('A').point(lambda v: int(v * max(0, k))))
    return im

def glow(img, cx, cy, r, col, a0=150, a1=60, mid=0.45):
    """Gradiente radial como paintGlow (150 → 60 a 0.45 → 0)."""
    R = int(r)
    if R < 2: return
    yy, xx = np.mgrid[-R:R + 1, -R:R + 1].astype(np.float32)
    d = np.sqrt(xx * xx + yy * yy) / R
    al = np.interp(d, [0, mid, 1], [a0, a1, 0]); al[d > 1] = 0
    arr = np.zeros((2 * R + 1, 2 * R + 1, 4), np.uint8); arr[..., :3] = hx(col)[:3] if isinstance(col, str) else col[:3]
    arr[..., 3] = al.astype(np.uint8)
    img.alpha_composite(Image.fromarray(arr, 'RGBA'), (int(cx - R), int(cy - R)))

def soft(img, drawfn, blur, col, alpha=1.0):
    """Dibuja una forma en una máscara, la difumina y la tiñe (halos)."""
    m = Image.new('L', img.size, 0); drawfn(ImageDraw.Draw(m))
    if blur: m = m.filter(ImageFilter.GaussianBlur(blur))
    c = hx(col) if isinstance(col, str) else col
    lay = Image.new('RGBA', img.size, c[:3] + (0,)); lay.putalpha(m.point(lambda v: int(v * alpha * c[3] / 255)))
    img.alpha_composite(lay)

def shape(img, drawfn, fill, outline=None, width=0):
    lay = layer(img.size[0]); d = ImageDraw.Draw(lay); drawfn(d, fill, outline, width); img.alpha_composite(lay)

def grad_fill(img, mask, c0, c1, p0, p1, alpha=1.0):
    """Rellena la máscara (L) con un degradado lineal p0->p1."""
    w, h = img.size
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    vx, vy = p1[0] - p0[0], p1[1] - p0[1]; L2 = vx * vx + vy * vy + 1e-6
    t = np.clip(((xx - p0[0]) * vx + (yy - p0[1]) * vy) / L2, 0, 1)[..., None]
    a = np.array(hx(c0) if isinstance(c0, str) else c0, np.float32); b = np.array(hx(c1) if isinstance(c1, str) else c1, np.float32)
    col = a * (1 - t) + b * t
    m = np.asarray(mask, np.float32)[..., None] / 255
    col[..., 3:4] = col[..., 3:4] * m * alpha
    img.alpha_composite(Image.fromarray(col.astype(np.uint8), 'RGBA'))

def radial_fill(img, mask, c0, c1, center, radius, alpha=1.0):
    w, h = img.size
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    t = np.clip(np.sqrt((xx - center[0]) ** 2 + (yy - center[1]) ** 2) / radius, 0, 1)[..., None]
    a = np.array(hx(c0) if isinstance(c0, str) else c0, np.float32); b = np.array(hx(c1) if isinstance(c1, str) else c1, np.float32)
    col = a * (1 - t) + b * t
    m = np.asarray(mask, np.float32)[..., None] / 255
    col[..., 3:4] = col[..., 3:4] * m * alpha
    img.alpha_composite(Image.fromarray(col.astype(np.uint8), 'RGBA'))

def mask_of(sz, fn):
    m = Image.new('L', (sz, sz), 0); fn(ImageDraw.Draw(m)); return m

def star_pts(cx, cy, r_out, r_in, n=5, rot=-90):
    pts = []
    for i in range(2 * n):
        r = r_out if i % 2 == 0 else r_in
        a = math.radians(rot + i * 180 / n)
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return pts

def sparkle(img, cx, cy, r, col, alpha=1.0, rot=0):
    """Destello de 4 puntas con halo."""
    c = hx(col) if isinstance(col, str) else col
    glow(img, cx, cy, r * 1.6, c, int(110 * alpha), int(35 * alpha))
    pts = star_pts(cx, cy, r, r * 0.22, 4, rot)
    lay = layer(img.size[0]); ImageDraw.Draw(lay).polygon(pts, fill=c[:3] + (int(255 * alpha),))
    img.alpha_composite(lay)
    lay = layer(img.size[0]); rr = r * 0.25; ImageDraw.Draw(lay).ellipse((cx - rr, cy - rr, cx + rr, cy + rr), fill=(255, 255, 255, int(255 * alpha)))
    img.alpha_composite(lay)

def bezier(p0, p1, p2, p3, n=40):
    out = []
    for i in range(n + 1):
        t = i / n; u = 1 - t
        out.append((u ** 3 * p0[0] + 3 * u * u * t * p1[0] + 3 * u * t * t * p2[0] + t ** 3 * p3[0],
                    u ** 3 * p0[1] + 3 * u * u * t * p1[1] + 3 * u * t * t * p2[1] + t ** 3 * p3[1]))
    return out

def thick_line(d, pts, w, fill):
    d.line(pts, fill=fill, width=int(w), joint='curve')
    for p in (pts[0], pts[-1]):
        d.ellipse((p[0] - w / 2, p[1] - w / 2, p[0] + w / 2, p[1] + w / 2), fill=fill)

def tapered(d, pts, w0, w1, fill):
    """Trazo que se afina de w0 a w1 (polígono)."""
    n = len(pts); left = []; right = []
    for i, p in enumerate(pts):
        q = pts[min(i + 1, n - 1)]; o = pts[max(i - 1, 0)]
        dx, dy = q[0] - o[0], q[1] - o[1]; L = math.hypot(dx, dy) + 1e-6
        nx, ny = -dy / L, dx / L; w = (w0 + (w1 - w0) * i / (n - 1)) / 2
        left.append((p[0] + nx * w, p[1] + ny * w)); right.append((p[0] - nx * w, p[1] - ny * w))
    d.polygon(left + right[::-1], fill=fill)

def leaf(d, cx, cy, L, W, ang, fill):
    a = math.radians(ang); ca, sa = math.cos(a), math.sin(a)
    pts = []
    for i in range(21):
        t = i / 20; x = (t - 0.5) * L; y = math.sin(math.pi * t) * W / 2
        pts.append((x, y))
    pts += [(x, -y) for (x, y) in pts[::-1]]
    d.polygon([(cx + x * ca - y * sa, cy + x * sa + y * ca) for x, y in pts], fill=fill)

def rot_pts(pts, cx, cy, ang):
    a = math.radians(ang); ca, sa = math.cos(a), math.sin(a)
    return [(cx + (x - cx) * ca - (y - cy) * sa, cy + (x - cx) * sa + (y - cy) * ca) for x, y in pts]

def eyes(img, x, y, s, look=(0, 0), blink=0.0):
    """Ojos tiernos al estilo Lumi (negro + brillos)."""
    lay = layer(img.size[0]); d = ImageDraw.Draw(lay)
    for ex in (x - s * 1.1, x + s * 1.1):
        h = s * (1 - 0.9 * blink)
        d.ellipse((ex - s * 0.8, y - h, ex + s * 0.8, y + h), fill=(22, 18, 30, 255))
        if blink < 0.5:
            d.ellipse((ex - s * 0.55 + look[0], y - s * 0.75 + look[1], ex - s * 0.05 + look[0], y - s * 0.2 + look[1]), fill=(255, 255, 255, 255))
            d.ellipse((ex + s * 0.15, y + s * 0.2, ex + s * 0.45, y + s * 0.5), fill=(255, 255, 255, 200))
    d.arc((x - s * 0.45, y + s * 0.55, x + s * 0.45, y + s * 1.25), 20, 160, fill=(40, 30, 50, 255), width=max(2, int(s * 0.16)))
    img.alpha_composite(lay)

def strip(frames, size=128):
    out = Image.new('RGBA', (size * len(frames), size), (0, 0, 0, 0))
    for i, f in enumerate(frames): out.paste(f, (i * size, 0))
    return out
