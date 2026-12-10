"""Máscara del vientre-farol de Lumi (para teñirlo por aspecto)."""
import numpy as np
from PIL import Image, ImageFilter
RES = '/workspace/lumi/app/src/main/res/drawable-nodpi'
def hsv(arr):
    r, g, b = arr[..., 0], arr[..., 1], arr[..., 2]
    mx = arr.max(2); mn = arr.min(2); d = mx - mn + 1e-6
    h = np.where(mx == r, ((g - b) / d) % 6, np.where(mx == g, (b - r) / d + 2, (r - g) / d + 4)) * 60
    return h, (mx - mn) / (mx + 1e-6), mx
def belly_mask(name):
    im = Image.open(f'{RES}/{name}').convert('RGBA'); a = np.asarray(im).astype(np.float32) / 255
    h, s, v = hsv(a[..., :3])
    seed = (a[..., 3] > 0.5) & (h < 60.8) & (h > 45) & (s > 0.35) & (v > 0.8)
    ys, xs = np.nonzero(seed)
    # el vientre está a la izquierda: componente con x pequeña
    from collections import deque
    lab = np.zeros(seed.shape, np.int32); best = None; n = 0
    for y0, x0 in zip(ys[::50], xs[::50]):
        if lab[y0, x0]: continue
        n += 1; q = deque([(y0, x0)]); lab[y0, x0] = n; pts = []
        while q:
            y, x = q.popleft(); pts.append((y, x))
            for dy, dx in ((1,0),(-1,0),(0,1),(0,-1)):
                yy, xx = y+dy, x+dx
                if 0 <= yy < seed.shape[0] and 0 <= xx < seed.shape[1] and seed[yy, xx] and not lab[yy, xx]:
                    lab[yy, xx] = n; q.append((yy, xx))
        if best is None or len(pts) > len(best): best = pts
    p = np.array(best); cy, cx = p.mean(0); rad = np.sqrt(((p - [cy, cx]) ** 2).sum(1)).max() * 1.02
    yy, xx = np.mgrid[0:a.shape[0], 0:a.shape[1]]
    circ = ((yy - cy) ** 2 + (xx - cx) ** 2) <= rad ** 2
    if name.startswith('lumi_normal'):
        hc = ((yy - 215) ** 2 + (xx - 268) ** 2) <= 100 ** 2
        m = circ & ~hc & (a[..., 3] > 0.5) & (v > 0.42) & (s > 0.2)
    else:
        m = circ & (a[..., 3] > 0.3) & (h < 61.8) & (s > 0.25) & (v > 0.5)
    mi = Image.fromarray((m * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1.2))
    return im, mi, (cx, cy, rad)
if __name__ == '__main__':
    for n in ['lumi_normal.webp', 'lumi_dibujando.webp']:
        im, m, c = belly_mask(n); print(n, c)
        m.save(f'/tmp/belly_{n[:-5]}.png')
