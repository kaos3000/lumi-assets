"""Miniaturas 256 de la tienda + presentacion.png."""
import sys, os, math
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from lib import hx, glow, sparkle, layer, star_pts
from catalogo import SKINS, RAREZAS
from estela import draw_trail
OUT = '/workspace/lumi-art/aspectos'
G = '/usr/share/fonts/truetype/sand-box/google'
def font(kind, size):
    p, v = {'cinzel': (f'{G}/Cinzel/Cinzel-VariableFont_wght.ttf', 'Bold'), 'roboto': (f'{G}/Roboto/Roboto-VariableFont_wdth,wght.ttf', 'Bold'),
            'robotom': (f'{G}/Roboto/Roboto-VariableFont_wdth,wght.ttf', 'Medium')}[kind]
    f = ImageFont.truetype(p, size)
    try: f.set_variation_by_name(v)
    except Exception: pass
    return f

def thumb(skin):
    Z = 1024; img = Image.new('RGBA', (Z, Z), (0, 0, 0, 0))
    R = RAREZAS[skin['rareza']]; c1, c2 = hx(R['color']), hx(R['color2'])
    # fondo
    yy, xx = np.mgrid[0:Z, 0:Z].astype(np.float32)
    d = np.sqrt((xx - Z / 2) ** 2 + (yy - Z * 0.42) ** 2) / (Z * 0.75)
    base = np.array([14, 15, 30], np.float32); mid = np.array(c2[:3], np.float32) * 0.75
    col = mid * np.clip(1 - d, 0, 1)[..., None] + base * np.clip(d, 0, 1)[..., None]
    bg = np.dstack([col, np.full((Z, Z), 255, np.float32)]).astype(np.uint8)
    bgi = Image.fromarray(bg, 'RGBA')
    m = Image.new('L', (Z, Z), 0); ImageDraw.Draw(m).rounded_rectangle((8, 8, Z - 9, Z - 9), 120, fill=255)
    img.paste(bgi, (0, 0), m)
    # rayos para épico/legendario
    if skin['rareza'] in ('epico', 'legendario'):
        lay = layer(Z); dd = ImageDraw.Draw(lay)
        for i in range(16):
            a = math.tau * i / 16
            dd.polygon([(Z / 2, Z * 0.42), (Z / 2 + math.cos(a - 0.08) * Z, Z * 0.42 + math.sin(a - 0.08) * Z), (Z / 2 + math.cos(a + 0.08) * Z, Z * 0.42 + math.sin(a + 0.08) * Z)], fill=c1[:3] + (26,))
        lay.putalpha(Image.fromarray(np.minimum(np.asarray(lay.getchannel('A')), np.asarray(m)).astype(np.uint8)))
        img.alpha_composite(lay)
    # estela de muestra
    pts = [(120 + t * 784, 800 + math.sin(t * math.tau * 1.1 + 0.6) * 50) for t in np.linspace(0, 1, 60)]
    tl = layer(Z); draw_trail(tl, pts, 70, skin, 0.3)
    tl.putalpha(Image.fromarray(np.minimum(np.asarray(tl.getchannel('A')), np.asarray(m)).astype(np.uint8)))
    img.alpha_composite(tl)
    # personaje
    lob = Image.open(f"{OUT}/{skin['id']}/lobby@2x.png"); fi = 4 if skin["id"] == "arcoiris" else 0; fr = lob.crop((fi * 256, 0, fi * 256 + 256, 256))
    k = 3.2 if skin['cuerpo'] == 'luciernaga' else 3.05
    fr = fr.resize((int(256 * k), int(256 * k)), Image.LANCZOS)
    img.alpha_composite(fr, (int(Z / 2 - fr.width / 2), int(Z * 0.43 - fr.height / 2)))
    # marco
    lay = layer(Z); dd = ImageDraw.Draw(lay)
    wv = {'normal': 18, 'raro': 22, 'epico': 26, 'legendario': 30}[skin['rareza']]
    dd.rounded_rectangle((8 + wv / 2, 8 + wv / 2, Z - 9 - wv / 2, Z - 9 - wv / 2), 115, outline=c1, width=wv)
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(10)))
    img.alpha_composite(lay)
    dd = ImageDraw.Draw(img)
    dd.rounded_rectangle((8 + wv + 10, 8 + wv + 10, Z - 9 - wv - 10, Z - 9 - wv - 10), 95, outline=c2[:3] + (255,), width=5)
    if skin['rareza'] in ('epico', 'legendario'):
        dd.rounded_rectangle((8 + wv / 2, 8 + wv / 2, Z - 9 - wv / 2, Z - 9 - wv / 2), 115, outline=(255, 255, 255, 120), width=4)
    # gemas / estrellas de rareza (sin texto): 1–4 rombos abajo
    n = {'normal': 1, 'raro': 2, 'epico': 3, 'legendario': 4}[skin['rareza']]
    for i in range(n):
        x = Z / 2 + (i - (n - 1) / 2) * 70; y = Z - 8 - wv - 34
        dd.polygon([(x, y - 30), (x + 22, y), (x, y + 30), (x - 22, y)], fill=c1, outline=c2[:3] + (255,))
        dd.polygon([(x, y - 18), (x + 9, y - 2), (x, y + 2), (x - 9, y - 2)], fill=(255, 255, 255, 200))
    if skin['rareza'] == 'legendario':
        for (x, y) in ((70, 70), (Z - 70, 70), (70, Z - 70), (Z - 70, Z - 70)):
            sparkle(img, x, y, 34, '#FFF3B0', 1.0)
    return img.convert('RGBa').resize((256, 256), Image.LANCZOS).convert('RGBA')

def precio(s):
    if s['rareza'] == 'normal': return 'Gratis' if s['etapa'] == 1 else f"Etapa {s['etapa']}"
    if s['rareza'] == 'raro': return f"{s['precio']} monedas"
    if s['rareza'] == 'epico': return f"{s['precio']} monedas + {s['anuncios']} anuncios"
    return f"{s['precioReal']} · {s['paquete']}"

def presentacion(thumbs):
    COLS = 6; CW, CH = 300, 352; M = 60
    secs = [(r, [s for s in SKINS if s['rareza'] == r]) for r in ('normal', 'raro', 'epico', 'legendario')]
    H = 200 + sum(90 + CH for _ in secs) + 40
    W = M * 2 + COLS * CW
    bgp = Image.open('/workspace/lumi-art/fondos/nivel18.png').convert('RGB')
    k = max(W / bgp.width, H / bgp.height); bgp = bgp.resize((int(bgp.width * k) + 1, int(bgp.height * k) + 1), Image.LANCZOS)
    bgp = bgp.crop(((bgp.width - W) // 2, (bgp.height - H) // 2, (bgp.width - W) // 2 + W, (bgp.height - H) // 2 + H)).filter(ImageFilter.GaussianBlur(6))
    img = Image.blend(bgp, Image.new('RGB', (W, H), (10, 11, 24)), 0.78).convert('RGBA')
    d = ImageDraw.Draw(img)
    d.text((W / 2, 80), 'ASPECTOS DE LUMI', font=font('cinzel', 72), fill=(255, 236, 170), anchor='mm')
    d.text((W / 2, 140), 'Tienda · catálogo por rareza', font=font('robotom', 30), fill=(200, 205, 230), anchor='mm')
    y = 200
    for r, lst in secs:
        R = RAREZAS[r]; c = hx(R['color'])
        d.rounded_rectangle((M, y + 10, M + 26, y + 60), 6, fill=c)
        d.text((M + 44, y + 36), R['nombre'].upper(), font=font('cinzel', 46), fill=c, anchor='lm')
        tw = d.textlength(R['nombre'].upper(), font=font('cinzel', 46))
        d.text((M + 70 + tw, y + 40), R['obtener'], font=font('robotom', 26), fill=(190, 195, 220), anchor='lm')
        d.line((M, y + 78, W - M, y + 78), fill=c[:3] + (120,), width=2)
        y += 90
        x0 = M + (COLS - len(lst)) * CW / 2
        for i, s in enumerate(lst):
            x = x0 + i * CW + (CW - 256) / 2
            img.alpha_composite(thumbs[s['id']], (int(x), int(y)))
            d.text((x + 128, y + 284), s['nombre'], font=font('roboto', 26), fill=(255, 255, 255), anchor='mm')
            p = precio(s)
            fs = 22 if len(p) < 24 else 19
            d.text((x + 128, y + 320), p, font=font('robotom', fs), fill=c, anchor='mm')
        y += CH
    img.convert('RGB').save(f'{OUT}/presentacion.png', optimize=True)

if __name__ == '__main__':
    os.makedirs(f'{OUT}/miniaturas', exist_ok=True)
    th = {}
    for s in SKINS:
        th[s['id']] = thumb(s); th[s['id']].save(f"{OUT}/miniaturas/{s['id']}.png", optimize=True)
    presentacion(th)
    print('ok')
