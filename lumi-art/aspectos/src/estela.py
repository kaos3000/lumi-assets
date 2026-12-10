"""Dibujo de estelas (para miniaturas, presentación y vista previa). Réplica de drawTrail: 4 trazos."""
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from lib import hx, rainbow

_TEX = {}
def tex(skin):
    if skin['estela'].get('textura') and skin['id'] not in _TEX:
        _TEX[skin['id']] = Image.open(f"/workspace/lumi-art/aspectos/{skin['id']}/estela_textura.png").convert('RGBA')
    return _TEX.get(skin['id'])

def _stroke(size, pts, w, col, blur=0):
    lay = Image.new('RGBA', size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.line(pts, fill=col, width=max(1, int(w)), joint='curve')
    for p in (pts[0], pts[-1]):
        d.ellipse((p[0] - w / 2, p[1] - w / 2, p[0] + w / 2, p[1] + w / 2), fill=col)
    return lay.filter(ImageFilter.GaussianBlur(blur)) if blur else lay

def draw_trail(img, pts, cell, skin, t=0.0, color_override=None):
    """pts: polilínea; cell: px por celda."""
    if len(pts) < 2: return
    e = skin['estela']; W = e['anchosCeldas']
    shimmer = 1 + 0.12 * math.sin(t * 9)
    if color_override:
        body = glowc = color_override; core = (255, 235, 210, 255)
        cols = [(hx(glowc, 70), W['brilloExterior'] * shimmer, cell * 0.25), (hx(glowc, 110), W['brilloInterior'], cell * 0.12), (hx(body), W['cuerpo'], 0), (core[:3] + (230,), W['nucleo'], 0)]
        for c, w, b in cols: img.alpha_composite(_stroke(img.size, pts, w * cell, c, b))
        return
    if e.get('arcoiris'):
        # se dibuja por tramos con tono variable
        L = len(pts)
        for i in range(L - 1):
            c = rainbow((t * 90 / 328) + i / max(1, L) * 0.6)
            seg = [pts[i], pts[i + 1]]
            img.alpha_composite(_stroke(img.size, seg, W['brilloExterior'] * shimmer * cell, c[:3] + (70,), cell * 0.25))
        for i in range(L - 1):
            c = rainbow((t * 90 / 328) + i / max(1, L) * 0.6)
            img.alpha_composite(_stroke(img.size, [pts[i], pts[i + 1]], W['cuerpo'] * cell, c[:3] + (255,)))
        img.alpha_composite(_stroke(img.size, pts, W['nucleo'] * cell, (255, 255, 255, 230)))
        return
    img.alpha_composite(_stroke(img.size, pts, W['brilloExterior'] * shimmer * cell, hx(e['brillo'], e.get('alfaBrillo', 70)), cell * 0.25))
    img.alpha_composite(_stroke(img.size, pts, W['brilloInterior'] * cell, hx(e['brillo'], 110), cell * 0.12))
    T = tex(skin)
    if T is not None:
        _textured(img, pts, W['brilloInterior'] * cell * 1.15, T, t * e.get('texturaDesplazPxSeg', 0))
    else:
        img.alpha_composite(_stroke(img.size, pts, W['cuerpo'] * cell, hx(e['cuerpo'])))
    img.alpha_composite(_stroke(img.size, pts, W['nucleo'] * cell, hx(e['nucleo'], 230)))

def _textured(img, pts, width, T, scroll):
    """Textura a lo largo de cada tramo: recorte repetido en u y girado según la dirección."""
    th = max(2, int(width)); k = th / T.height
    tw = max(2, int(T.width * k)); Tk = T.resize((tw, th), Image.LANCZOS)
    u0 = int(scroll * k)
    acc = 0.0
    for a, b in zip(pts[:-1], pts[1:]):
        L = math.hypot(b[0] - a[0], b[1] - a[1])
        if L < 1: continue
        n = int(math.ceil(L)) + th
        strip = Image.new('RGBA', (n, th))
        off = int(acc - u0) % tw
        x = -off
        while x < n:
            strip.paste(Tk, (x, 0)); x += tw
        # extremos redondeados con máscara
        m = Image.new('L', (n, th), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, n - 1, th - 1), th // 2, fill=255)
        strip.putalpha(Image.fromarray((np.asarray(strip.getchannel('A'), np.float32) * np.asarray(m, np.float32) / 255).astype(np.uint8)))
        ang = math.degrees(math.atan2(b[1] - a[1], b[0] - a[0]))
        r = strip.rotate(-ang, Image.BICUBIC, expand=True)
        cx, cy = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
        img.alpha_composite(r, (int(cx - r.width / 2), int(cy - r.height / 2)))
        acc += L
