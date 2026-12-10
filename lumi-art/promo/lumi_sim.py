"""Simulación visual de una partida de Lumi (copia el aspecto de GameView.kt) para material promocional."""
import math, random
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 1080, 1920
COLS, ROWS = 48, 64
HEAD_H = 300                      # zona de titular (promo)
HUD_T, HUD_B = 300, 374           # barra de HUD (paintHudBar)
FX, FY = 20, 380
CELL = 1040 / COLS                # 21.667 px
FW, FH = 1040, int(round(CELL * ROWS))   # 1040 x 1387
UNIT = CELL
EMPTY, CLAIMED, TRAIL, OBST = 0, 1, 2, 3

C_GOLD = (255, 210, 90); C_CYAN = (110, 205, 230); C_TEXT = (232, 236, 248); C_MUTED = (150, 160, 190)
C_SPARK = (255, 233, 74); C_BG = (10, 13, 26); C_HUD = (14, 18, 34); C_GREEN = (130, 235, 160)

ART = '/workspace/lumi-art/fondos'
RES = '/workspace/lumi/app/src/main/res/drawable-nodpi'
G = '/usr/share/fonts/truetype/sand-box/google'

def font(kind, size):
    paths = {'cinzel': (f'{G}/Cinzel/Cinzel-VariableFont_wght.ttf', 'Bold'),
             'cinzelb': (f'{G}/Cinzel/Cinzel-VariableFont_wght.ttf', 'Black'),
             'corm': (f'{G}/Cormorant Garamond/CormorantGaramond-VariableFont_wght.ttf', 'SemiBold'),
             'cormi': (f'{G}/Cormorant Garamond/CormorantGaramond-Italic-VariableFont_wght.ttf', 'SemiBold Italic'),
             'roboto': (f'{G}/Roboto/Roboto-VariableFont_wdth,wght.ttf', 'Bold'),
             'robotom': (f'{G}/Roboto/Roboto-VariableFont_wdth,wght.ttf', 'Medium')}
    p, v = paths[kind]
    f = ImageFont.truetype(p, size)
    try: f.set_variation_by_name(v)
    except Exception: pass
    return f

# ---------- sprites ----------
def _spr(name, cells):
    im = Image.open(f'{RES}/{name}').convert('RGBA')
    s = max(8, int(round(cells * UNIT)))
    return im.resize((s, s), Image.LANCZOS)
LUMI_CELLS = 2.3
SPR = {}
def sprites():
    if not SPR:
        SPR['normal'] = _spr('lumi_normal.webp', LUMI_CELLS)
        SPR['draw'] = _spr('lumi_dibujando.webp', LUMI_CELLS)
        SPR['win'] = _spr('lumi_victoria.webp', LUMI_CELLS)
        SPR['moth'] = _spr('enemigo_polilla.webp', 2.2 * 1.12)
        SPR['ember'] = _spr('enemigo_brasa.webp', 1.6 * 1.12)
        SPR['spark'] = _spr('enemigo_chispa.webp', 1.7 * 1.12)
        SPR['big_normal'] = Image.open(f'{RES}/lumi_normal.webp').convert('RGBA')
        SPR['big_win'] = Image.open(f'{RES}/lumi_victoria.webp').convert('RGBA')
    return SPR

# ---------- niebla (drawFog / drawScreenFog) ----------
NOISE = Image.open(f'{RES}/fog_noise.png').convert('RGBA')
NOISE_RGB = np.array([176, 186, 226], np.float32)

def _grad(w, h, x1, y1):
    """LinearGradient (0,0)->(x1,y1) de #2A2F4A a #0D1B2A, CLAMP."""
    a = np.array([0x2A, 0x2F, 0x4A], np.float32); b = np.array([0x0D, 0x1B, 0x2A], np.float32)
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    L2 = x1 * x1 + y1 * y1
    t = np.clip((xx * x1 + yy * y1) / L2, 0, 1)[..., None]
    return a * (1 - t) + b * t

def _tiled_alpha(tile, w, h, angle=0):
    t = NOISE.resize((tile, tile), Image.BILINEAR).split()[3]
    if angle:
        big = int(math.hypot(w, h)) + 2 * tile
        canvas = Image.new('L', (big, big))
        for y in range(0, big, tile):
            for x in range(0, big, tile): canvas.paste(t, (x, y))
        canvas = canvas.rotate(angle, resample=Image.BILINEAR)
        cx, cy = big // 2, big // 2
        canvas = canvas.crop((cx - w // 2, cy - h // 2, cx - w // 2 + w, cy - h // 2 + h))
        return np.asarray(canvas, np.float32) / 255
    canvas = Image.new('L', (w, h))
    for y in range(0, h, tile):
        for x in range(0, w, tile): canvas.paste(t, (x, y))
    return np.asarray(canvas, np.float32) / 255

class Fog:
    def __init__(self):
        k = FW / 128 / 2.2
        self.t1 = int(round(128 * k)); self.t2 = int(round(128 * k * 1.7))
        self.base = _grad(FW, FH, FW, FH)
        self.n1 = _tiled_alpha(self.t1, FW + self.t1, FH + self.t1)
        self.m2 = 320
        self.n2 = _tiled_alpha(self.t2, FW + 2 * self.m2, FH + 2 * self.m2, angle=-35)
        ks = W / 128 / 2
        self.ts = int(round(128 * ks))
        self.sbase = _grad(W, H, W * 0.4, H)
        self.sn = _tiled_alpha(self.ts, W + self.ts, H + self.ts)
    def field(self, t):
        ox = int(self.t1 - (t * 7) % self.t1); oy = int(self.t1 - (t * 3) % self.t1)
        a1 = self.n1[oy:oy + FH, ox:ox + FW][..., None] * (70 / 255)
        f = self.base * (1 - a1) + NOISE_RGB * a1
        ox2 = int(self.m2 + (t * 5) % 300 - 150); oy2 = int(self.m2 - (t * 6) % 300 + 150)
        a2 = self.n2[oy2:oy2 + FH, ox2:ox2 + FW][..., None] * (45 / 255)
        return f * (1 - a2) + NOISE_RGB * a2
    def screen(self, t, alpha=45, y0=0, y1=H):
        ox = int(self.ts - (t * 9) % self.ts); oy = int(self.ts - (t * 4) % self.ts)
        a = self.sn[oy + y0:oy + y1, ox:ox + W][..., None] * (alpha / 255)
        return self.sbase[y0:y1] * (1 - a) + NOISE_RGB * a

# ---------- tablero ----------
DIRS = ((0, -1), (0, 1), (-1, 0), (1, 0))
class Board:
    def __init__(self, obstacles=()):
        self.g = np.zeros((ROWS, COLS), np.int8)
        self.g[0, :] = self.g[-1, :] = self.g[:, 0] = self.g[:, -1] = CLAIMED
        for (c, r, w, h) in obstacles:
            self.g[r:r + h, c:c + w] = OBST
        self.g[0, :] = self.g[-1, :] = self.g[:, 0] = self.g[:, -1] = CLAIMED
        self.trail = []
        self.total = int(((self.g[1:-1, 1:-1] != OBST)).sum())
    def pct(self):
        return float((self.g[1:-1, 1:-1] == CLAIMED).sum()) / self.total
    def close(self, keep):
        """Cierra la línea: la cola pasa a reclamada y se reclaman las regiones sin puntos 'keep'."""
        for (c, r) in self.trail: self.g[r, c] = CLAIMED
        newcells = list(self.trail)
        seen = np.zeros_like(self.g, bool)
        for r in range(ROWS):
            for c in range(COLS):
                if self.g[r, c] != EMPTY or seen[r, c]: continue
                stack = [(c, r)]; seen[r, c] = True; reg = []
                while stack:
                    x, y = stack.pop(); reg.append((x, y))
                    for dx, dy in DIRS:
                        nx, ny = x + dx, y + dy
                        if 0 <= nx < COLS and 0 <= ny < ROWS and not seen[ny, nx] and self.g[ny, nx] == EMPTY:
                            seen[ny, nx] = True; stack.append((nx, ny))
                regset = set(reg)
                if not any(k in regset for k in keep):
                    for (x, y) in reg: self.g[y, x] = CLAIMED
                    newcells += reg
        self.trail = []
        return newcells

def route_cells(wps):
    """Waypoints ortogonales -> lista de celdas."""
    out = [tuple(wps[0])]
    for (a, b) in zip(wps, wps[1:]):
        (c0, r0), (c1, r1) = a, b
        assert c0 == c1 or r0 == r1, (a, b)
        n = max(abs(c1 - c0), abs(r1 - r0))
        for i in range(1, n + 1):
            out.append((c0 + (c1 - c0) * i // n, r0 + (r1 - r0) * i // n))
    return out

def apply_route(board, wps, keep):
    for (c, r) in route_cells(wps)[1:]:
        if board.g[r, c] == EMPTY:
            board.g[r, c] = TRAIL; board.trail.append((c, r))
        elif board.g[r, c] == CLAIMED and board.trail:
            board.close(keep)

# ---------- simulación de un nivel en tiempo real ----------
class Particle:
    __slots__ = ('x', 'y', 'vx', 'vy', 'life', 'max', 'col')

class LevelSim:
    def __init__(self, num, pre=(), route=(), keep=(), obstacles=(), enemies=(), speed=22.0,
                 score0=0, time0=180, goal=74, stage=None, seed=1, art_scale=1.0, sparks=0, lives=3):
        self.num = num; self.goal = goal; self.stage = stage if stage is not None else num - 1
        self.rnd = random.Random(seed)
        self.board = Board(obstacles)
        self.keep = [tuple(k) for k in keep]
        for wps in pre: apply_route(self.board, wps, self.keep)
        self.cells = route_cells(route) if route else []
        self.speed = speed
        # región final (para limitar a los enemigos)
        fb = Board(obstacles); fb.g = self.board.g.copy()
        if route: apply_route(fb, route, self.keep)
        self.allowed = fb.g == EMPTY
        self.score = score0; self.time0 = time0; self.lives = lives
        art = Image.open(f'{ART}/nivel{num:02d}.png').convert('RGB').resize((FW, FH), Image.LANCZOS)
        self.art = np.asarray(art, np.float32)
        self.artimg = art
        self.pos = 0.0; self.idx = 0
        self.lumi = (float(self.cells[0][0]) if self.cells else 24.0, float(self.cells[0][1]) if self.cells else 0.0)
        self.flip = 1; self.drawing = False
        self.flash = []; self.flashT = 0.0
        self.parts = []; self.popups = []
        self.closes = []           # tiempos de cierre (para audio)
        self.t = 0.0
        self.enemies = []
        free = list(zip(*np.nonzero(self.allowed)))
        for kind, (c, r) in enemies:
            ang = self.rnd.uniform(0, 2 * math.pi)
            sp = 5.0 if kind == 'ember' else 3.6
            self.enemies.append({'k': kind, 'x': c + 0.5, 'y': r + 0.5, 'vx': math.cos(ang) * sp, 'vy': math.sin(ang) * sp,
                                 'h': 0.0, 'ph': self.rnd.uniform(0, 6)})
        self.sparks = [self.rnd.uniform(0, 1) for _ in range(sparks)]
        self.done = not self.cells

    def step(self, dt):
        self.t += dt
        b = self.board
        if self.flashT > 0: self.flashT -= dt
        if not self.done:
            self.pos += self.speed * dt
            while self.idx + 1 < len(self.cells) and self.pos >= self.idx + 1:
                self.idx += 1
                c, r = self.cells[self.idx]
                pc, pr = self.cells[self.idx - 1]
                if c != pc: self.flip = 1 if c > pc else -1
                if b.g[r, c] == EMPTY:
                    b.g[r, c] = TRAIL; b.trail.append((c, r))
                elif b.g[r, c] == CLAIMED and b.trail:
                    self._close()
            if self.idx + 1 >= len(self.cells):
                self.done = True; self.pos = len(self.cells) - 1
            i = min(int(self.pos), len(self.cells) - 1); f = self.pos - i
            c0, r0 = self.cells[i]; c1, r1 = self.cells[min(i + 1, len(self.cells) - 1)]
            self.lumi = (c0 + (c1 - c0) * f, r0 + (r1 - r0) * f)
        self.drawing = bool(b.trail)
        # enemigos: rebotan dentro de la región libre final
        for e in self.enemies:
            for axis in ('x', 'y'):
                v = e['v' + axis]
                nx = e['x'] + (v * dt if axis == 'x' else 0); ny = e['y'] + (v * dt if axis == 'y' else 0)
                ci, ri = int(nx), int(ny)
                if not (0 <= ci < COLS and 0 <= ri < ROWS) or not self.allowed[ri, ci] or b.g[ri, ci] != EMPTY:
                    e['v' + axis] = -v
                else:
                    e['x'], e['y'] = nx, ny
            if e['k'] == 'moth':
                tgt = math.degrees(math.atan2(e['vy'], e['vx']))
                d = (tgt - e['h'] + 180) % 360 - 180; e['h'] += d * 0.18
                if self.rnd.random() < 0.02:
                    a = math.atan2(e['vy'], e['vx']) + self.rnd.uniform(-0.8, 0.8); s = math.hypot(e['vx'], e['vy'])
                    e['vx'], e['vy'] = math.cos(a) * s, math.sin(a) * s
        for i in range(len(self.sparks)): self.sparks[i] = (self.sparks[i] + dt * 0.045) % 1.0
        for p in self.parts:
            p.x += p.vx * dt; p.y += p.vy * dt; p.vx *= 0.97; p.vy = p.vy * 0.97 + 3.0 * dt; p.life -= dt
        self.parts = [p for p in self.parts if p.life > 0]
        for p in self.popups: p['t'] -= dt; p['y'] -= 1.6 * dt
        self.popups = [p for p in self.popups if p['t'] > 0]

    def _close(self):
        b = self.board
        before = b.pct()
        cells = b.close(self.keep)
        gained = b.pct() - before
        self.flash = cells; self.flashT = 0.35
        n = len(cells)
        pts = int(round(n * 11 * (1 + gained * 4) / 10.0)) * 10
        self.score += pts
        self.popups.append({'txt': f'+{fmt(pts)}', 'x': self.lumi[0] + 0.5, 'y': self.lumi[1] + 0.5, 't': 1.2, 'col': (255, 230, 120), 's': 1.0})
        if gained >= 0.12:
            mult = 2 if gained < 0.25 else 3
            self.popups.append({'txt': f'¡Combo x{mult}!', 'x': COLS / 2, 'y': ROWS * 0.42, 't': 1.2,
                                'col': (255, 120, 200) if mult >= 3 else (120, 230, 255), 's': 1.5})
        cnt = min(120, 20 + n // 12)
        for _ in range(cnt):
            c, r = cells[self.rnd.randrange(n)]
            px = int((c + 0.5) * CELL); py = int((r + 0.5) * CELL)
            col = tuple(int(v) for v in self.art[min(py, FH - 1), min(px, FW - 1)])
            a = self.rnd.uniform(0, 2 * math.pi); sp = 2 + self.rnd.random() * 6
            p = Particle(); p.x, p.y = c + 0.5, r + 0.5; p.vx = math.cos(a) * sp; p.vy = math.sin(a) * sp - 2
            p.life = p.max = 0.5 + self.rnd.random() * 0.5; p.col = col
            self.parts.append(p)
        self.closes.append(self.t)

    def timeleft(self):
        return max(0, int(self.time0 - self.t))

def fmt(n):
    return f'{n:,}'.replace(',', '.')

# ---------- render ----------
_CI = (np.arange(FW) / CELL).astype(int).clip(0, COLS - 1)
_RI = (np.arange(FH) / CELL).astype(int).clip(0, ROWS - 1)

def cellmask(m):
    return m[_RI][:, _CI]

def _paste_sprite(img, spr, cx, cy, rot=0.0, sx=1.0, sy=1.0, alpha=1.0, flip=1):
    s = spr
    if flip < 0: s = s.transpose(Image.FLIP_LEFT_RIGHT)
    if sx != 1 or sy != 1:
        s = s.resize((max(1, int(s.width * sx)), max(1, int(s.height * sy))), Image.BILINEAR)
    if rot: s = s.rotate(-rot, resample=Image.BICUBIC, expand=True)
    if alpha < 1:
        a = s.split()[3].point(lambda v: int(v * alpha)); s = s.copy(); s.putalpha(a)
    img.alpha_composite(s, (int(cx - s.width / 2), int(cy - s.height / 2)))

_GLOW = {}
def glow_sprite(radius, col=C_SPARK, stops=((0, 150), (0.45, 60), (1, 0))):
    key = (int(radius), col, stops)
    if key not in _GLOW:
        R = int(radius); yy, xx = np.mgrid[-R:R + 1, -R:R + 1]
        d = np.sqrt(xx ** 2 + yy ** 2) / R
        a = np.interp(d, [s[0] for s in stops], [s[1] for s in stops]); a[d > 1] = 0
        arr = np.zeros((2 * R + 1, 2 * R + 1, 4), np.uint8); arr[..., :3] = col; arr[..., 3] = a.astype(np.uint8)
        _GLOW[key] = Image.fromarray(arr, 'RGBA')
    return _GLOW[key]

def draw_trail(img, pts, shimmer=1.0):
    """pts en píxeles del campo. Glow + cuerpo dorado + núcleo (drawTrail)."""
    if len(pts) < 2: return
    S = 2
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    m = UNIT * 1.5
    x0 = int(max(0, min(xs) - m)); y0 = int(max(0, min(ys) - m)); x1 = int(min(FW, max(xs) + m)); y1 = int(min(FH, max(ys) + m))
    w, h = x1 - x0, y1 - y0
    if w <= 0 or h <= 0: return
    loc = [((x - x0) * S, (y - y0) * S) for x, y in pts]
    out = Image.new('RGBA', (w * S, h * S), (0, 0, 0, 0))
    for col, wid in (((255, 233, 74, 70), UNIT * 1.3 * shimmer), ((255, 233, 74, 70), UNIT * 0.85),
                     (C_GOLD + (255,), UNIT * 0.48), ((255, 255, 235, 230), UNIT * 0.16)):
        lay = Image.new('RGBA', out.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        ww = int(round(wid * S))
        d.line(loc, fill=col, width=ww, joint='curve')
        for (x, y) in (loc[0], loc[-1]):
            d.ellipse((x - ww / 2, y - ww / 2, x + ww / 2, y + ww / 2), fill=col)
        out = Image.alpha_composite(out, lay)
    out = out.resize((w, h), Image.LANCZOS)
    img.alpha_composite(out, (x0, y0))

def draw_obstacles(img, g):
    d = ImageDraw.Draw(img)
    for r in range(ROWS):
        for c in range(COLS):
            if g[r, c] != OBST: continue
            l, t = c * CELL, r * CELL; rr, bb = l + CELL + 0.5, t + CELL + 0.5
            d.rectangle((l, t, rr, bb), fill=(74, 62, 88))
            if r == 0 or g[r - 1, c] != OBST: d.rectangle((l, t, rr, t + CELL * 0.18), fill=(112, 96, 132))
            if c == 0 or g[r, c - 1] != OBST: d.rectangle((l, t, l + CELL * 0.18, bb), fill=(112, 96, 132))
            if r == ROWS - 1 or g[r + 1, c] != OBST: d.rectangle((l, t + CELL * 0.82, rr, bb), fill=(44, 36, 54))
            if c == COLS - 1 or g[r, c + 1] != OBST: d.rectangle((l + CELL * 0.82, t, rr, bb), fill=(44, 36, 54))
            if (c * 7 + r * 3) % 5 == 0:
                cx, cy, rad = l + CELL / 2, t + CELL / 2, CELL * 0.12
                d.ellipse((cx - rad, cy - rad, cx + rad, cy + rad), fill=(44, 36, 54))

def spark_pos(u):
    """Recorre el marco exterior."""
    per = 2 * (COLS - 1) + 2 * (ROWS - 1); d = u * per
    if d < COLS - 1: return (d + 0.5, 0.5)
    d -= COLS - 1
    if d < ROWS - 1: return (COLS - 0.5, d + 0.5)
    d -= ROWS - 1
    if d < COLS - 1: return (COLS - 0.5 - d, ROWS - 0.5)
    d -= COLS - 1
    return (0.5, ROWS - 0.5 - d)

def render_field(sim, fog, T, reveal=0.0, show_actors=True):
    b = sim.board
    fogarr = fog.field(T)
    m = cellmask(b.g == CLAIMED)[..., None].astype(np.float32)
    f = fogarr * (1 - m) + sim.art * m
    if reveal > 0: f = f * (1 - reveal) + sim.art * reveal
    img = Image.fromarray(np.clip(f, 0, 255).astype(np.uint8)).convert('RGBA')
    if reveal < 1: draw_obstacles(img, b.g) if reveal == 0 else None
    if sim.flashT > 0 and sim.flash:
        fm = np.zeros((ROWS, COLS), bool)
        for (c, r) in sim.flash: fm[r, c] = True
        a = cellmask(fm)[..., None] * (180 / 255 * max(0, sim.flashT) / 0.35)
        arr = np.asarray(img, np.float32)
        arr[..., :3] = arr[..., :3] * (1 - a) + np.array([255, 255, 200], np.float32) * a
        img = Image.fromarray(arr.astype(np.uint8), 'RGBA')
    S = sprites(); t = sim.t
    if b.trail:
        tr = b.trail; fc, fr = tr[0]; sx, sy = fc + 0.5, fr + 0.5
        for dc, dr in DIRS:
            cc, rr = fc + dc, fr + dr
            if 0 <= cc < COLS and 0 <= rr < ROWS and b.g[rr, cc] == CLAIMED: sx += dc * 0.5; sy += dr * 0.5; break
        pts = [(sx * CELL, sy * CELL)] + [((c + 0.5) * CELL, (r + 0.5) * CELL) for c, r in tr]
        pts.append(((sim.lumi[0] + 0.5) * CELL, (sim.lumi[1] + 0.5) * CELL))
        draw_trail(img, pts, 1 + 0.12 * math.sin(T * 9))
    d = ImageDraw.Draw(img)
    for p in sim.parts:
        a = max(0, min(1, p.life / p.max)); rad = UNIT * (0.18 + 0.22 * a)
        lay = Image.new('RGBA', (int(rad * 2 + 4),) * 2, (0, 0, 0, 0))
        ImageDraw.Draw(lay).ellipse((2, 2, 2 + rad * 2, 2 + rad * 2), fill=p.col + (int(255 * a),))
        img.alpha_composite(lay, (int(p.x * CELL - rad - 2), int(p.y * CELL - rad - 2)))
    if show_actors and reveal < 1:
        for i, e in enumerate(sim.enemies):
            cx, cy = e['x'] * CELL, e['y'] * CELL
            if e['k'] == 'moth':
                flap = 1 - 0.2 * abs(math.sin(T * 13 + e['ph']))
                _paste_sprite(img, S['moth'], cx, cy, rot=e['h'] + 90, sx=flap)
            else:
                pulse = 1 + 0.07 * math.sin(T * 4.5 + e['ph'])
                _paste_sprite(img, S['ember'], cx, cy, rot=T * 50 + e['ph'] * 40, sx=pulse, sy=pulse)
        for u in sim.sparks:
            x, y = spark_pos(u); pulse = 0.75 + 0.25 * math.sin(T * 16.7)
            _paste_sprite(img, S['spark'], x * CELL, y * CELL, rot=T * 120, alpha=pulse)
        lx, ly = (sim.lumi[0] + 0.5) * CELL, (sim.lumi[1] + 0.5) * CELL
        bob = math.sin(T * 6) * UNIT * 0.08
        gl = glow_sprite(UNIT * 1.9 * 1.15)
        img.alpha_composite(gl, (int(lx - gl.width / 2), int(ly - gl.height / 2)))
        flutter = math.sin(T * 22)
        if sim.drawing:
            _paste_sprite(img, S['draw'], lx, ly + bob, rot=flutter * 2.5 * sim.flip, sx=1 + 0.03 * flutter, sy=1 - 0.03 * flutter, flip=sim.flip)
        else:
            _paste_sprite(img, S['normal'], lx, ly + bob, rot=flutter * 2, sx=1 + 0.035 * flutter, sy=1 - 0.035 * flutter, flip=sim.flip)
    for p in sim.popups:
        a = max(0, min(1, p['t'] / 1.2)); al = int(255 * min(1, a * 1.6))
        fnt = font('roboto', int(34 * p['s'] * 1.15))
        x = min(max(p['x'] * CELL, 140), FW - 140); y = p['y'] * CELL
        lay = Image.new('RGBA', img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
        dl.text((x, y + 2), p['txt'], font=fnt, fill=(0, 0, 0, int(al * 0.7)), anchor='ms')
        lay = lay.filter(ImageFilter.GaussianBlur(3))
        ImageDraw.Draw(lay).text((x, y), p['txt'], font=fnt, fill=p['col'] + (al,), anchor='ms')
        img.alpha_composite(lay)
    return img

def heart(d, cx, cy, s, filled):
    pts = []
    for i in range(41):
        th = i / 40 * 2 * math.pi
        x = 16 * math.sin(th) ** 3; y = -(13 * math.cos(th) - 5 * math.cos(2 * th) - 2 * math.cos(3 * th) - math.cos(4 * th))
        pts.append((cx + x * s / 14, cy + y * s / 14))
    if filled: d.polygon(pts, fill=(240, 70, 90))
    else: d.line(pts + [pts[0]], fill=(240, 70, 90, 120), width=3)

def draw_hud(img, sim, pct=None):
    d = ImageDraw.Draw(img)
    d.rectangle((0, HUD_T, W, HUD_B), fill=C_HUD)
    fnt = font('roboto', 36); y = HUD_T + (HUD_B - HUD_T) / 2 + 13
    hs = 36 * 0.36; x = 24 + hs * 1.3
    for i in range(3):
        heart(d, x, y - hs * 0.9, hs * 1.15, i < sim.lives); x += hs * 2.6
    d.text((x + 4, y), f'E{sim.stage + 1}', font=fnt, fill=C_MUTED, anchor='ls')
    d.text((W * 0.44, y), fmt(sim.score), font=fnt, fill=C_GOLD, anchor='ms')
    bx0, by0, bx1, by1 = W - 82, HUD_T + 9, W - 22, HUD_B - 9
    d.rounded_rectangle((bx0, by0, bx1, by1), 10, fill=(28, 34, 58))
    cx, cy = (bx0 + bx1) / 2, (by0 + by1) / 2; bw = (bx1 - bx0) * 0.11; bh = (by1 - by0) * 0.26
    d.rectangle((cx - bw * 2, cy - bh, cx - bw * 0.7, cy + bh), fill='white'); d.rectangle((cx + bw * 0.7, cy - bh, cx + bw * 2, cy + bh), fill='white')
    t = sim.timeleft(); tt = f'{t // 60}:{t % 60:02d}'; tx = bx0 - 14
    d.text((tx, y), tt, font=fnt, fill=C_TEXT, anchor='rs')
    p = int((sim.board.pct() if pct is None else pct) * 100)
    d.text((tx - d.textlength(tt, font=fnt) - 22, y), f'{p}/{sim.goal}%', font=fnt, fill=C_GREEN if p >= sim.goal else C_CYAN, anchor='rs')

def draw_stick(img, cx=W / 2, cy=None, knob=(0, 0)):
    cy = cy if cy is not None else (FY + FH + 4 + H) / 2
    R = 52
    lay = Image.new('RGBA', img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.ellipse((cx - R, cy - R, cx + R, cy + R), fill=(40, 50, 70, 90), outline=(46, 196, 182, 140), width=3)
    d.ellipse((cx - R * 0.35, cy - R * 0.35, cx + R * 0.35, cy + R * 0.35), outline=(255, 255, 255, 50), width=2)
    kx, ky = cx + knob[0] * R * 0.55, cy + knob[1] * R * 0.55; kr = R * 0.45
    d.ellipse((kx - kr, ky - kr, kx + kr, ky + kr), fill=(255, 107, 53, 170), outline=(255, 220, 180, 200), width=2)
    img.alpha_composite(lay)

def compose(field_img, fog, T, sim, head=None, pct=None, stick=None, bottom=None):
    """Pantalla completa 1080x1920 estilo juego."""
    scr = np.empty((H, W, 3), np.float32); scr[:] = C_BG
    scr[0:HEAD_H] = fog.screen(T, 45, 0, HEAD_H)
    img = Image.fromarray(scr.astype(np.uint8)).convert('RGBA')
    d = ImageDraw.Draw(img)
    d.rectangle((FX - 4, FY - 4, FX + FW + 4, FY + FH + 4), outline=C_CYAN, width=3)
    img.alpha_composite(field_img, (FX, FY))
    draw_hud(img, sim, pct)
    if stick is not None: draw_stick(img, knob=stick)
    if head: head(img)
    if bottom: bottom(img)
    return img

def text_glow(img, xy, txt, fnt, fill, glow=(255, 210, 90), blur=10, galpha=150, anchor='mm', stroke=0, spacing=0, alpha=1.0):
    lay = Image.new('RGBA', img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.text(xy, txt, font=fnt, fill=glow + (int(galpha * alpha),), anchor=anchor, stroke_width=stroke + 2, align='center', spacing=spacing)
    lay = lay.filter(ImageFilter.GaussianBlur(blur))
    d = ImageDraw.Draw(lay)
    sh = Image.new('RGBA', img.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).text((xy[0], xy[1] + 3), txt, font=fnt, fill=(0, 0, 0, int(140 * alpha)), anchor=anchor, align='center', spacing=spacing)
    sh = sh.filter(ImageFilter.GaussianBlur(3))
    lay = Image.alpha_composite(sh, lay)
    ImageDraw.Draw(lay).text(xy, txt, font=fnt, fill=fill + (int(255 * alpha),), anchor=anchor, align='center', spacing=spacing)
    img.alpha_composite(lay)

def spaced(d, xy, txt, fnt, fill, track=6, anchor='mm'):
    """Texto con interletrado, centrado en xy."""
    widths = [d.textlength(ch, font=fnt) for ch in txt]
    total = sum(widths) + track * (len(txt) - 1)
    x = xy[0] - total / 2
    for ch, w_ in zip(txt, widths):
        d.text((x, xy[1]), ch, font=fnt, fill=fill, anchor='lm'); x += w_ + track
