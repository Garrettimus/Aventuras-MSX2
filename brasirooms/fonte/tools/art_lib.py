# -*- coding: utf-8 -*-
"""Biblioteca de desenho para cenários SCREEN 5 (256 x 136, 16 cores).

Tudo em tons de cinza (8 níveis, pontilhado ordenado), com uma exceção: a luz
verde da criatura, que usa uma rampa própria de três verdes. As imagens finais
em varredura lenta (sstv4) usam a paleta PAL_SSTV, que só troca cores que a
caixa de mensagens não usa.

Regra dos cenários: nenhuma pessoa, nenhum boneco. Só lugares e objetos.
Cada cena é desenhada em ponto flutuante (0 = preto, 1 = branco) e depois
reduzida à paleta.
"""
import math, random
import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H = 256, 136
SS = 4  # superamostragem das máscaras

# Paleta MSX2 (R,G,B em 0..7)
PALETTE = [
    (0, 0, 0),  # 0  preto
    (0, 0, 0),  # 1  preto (sprites, caixas)
    (1, 1, 1),  # 2  cinza 1 / fundo da interface
    (2, 2, 2),  # 3  cinza 2
    (3, 3, 3),  # 4  cinza 3
    (5, 5, 5),  # 5  cinza 5
    (6, 6, 6),  # 6  cinza 6
    (6, 3, 3),  # 7  FICÇÃO
    (4, 4, 4),  # 8  cinza 4
    (5, 4, 1),  # 9  luz amarela (meio)
    (6, 5, 2),  # 10 DIVERG
    (7, 6, 2),  # 11 luz amarela (forte)
    (3, 4, 6),  # 12 RECONST
    (2, 2, 0),  # 13 luz amarela (fraca)
    (3, 5, 2),  # 14 FATO
    (7, 7, 7),  # 15 branco
]
GRAY = [0, 2, 3, 4, 8, 5, 6, 15]      # índices do preto ao branco
GREEN = [13, 9, 11]                   # rampa da luz

# Paleta da última imagem colorida: troca 3, 4, 6, 8, 9, 11, 13
PAL_SSTV = list(PALETTE)
for _i, _c in {3: (1, 0, 2), 4: (3, 1, 4), 6: (5, 2, 6), 8: (7, 4, 6),
               9: (6, 6, 2), 11: (4, 4, 1), 13: (4, 1, 1)}.items():
    PAL_SSTV[_i] = _c


BAYER = np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]], float)
BT = (np.tile(BAYER, (H // 4 + 1, W // 4 + 1))[:H, :W] + 0.5) / 16.0

def rgb_palette(pal=PALETTE):
    out = []
    for r, g, b in pal:
        out += [r * 255 // 7, g * 255 // 7, b * 255 // 7]
    return out + [0] * (768 - len(out))

# ------------------------------------------------------------------ ruído
def noise(seed, scale, w=W, h=H):
    rnd = np.random.RandomState(seed)
    gw, gh = max(2, int(w / scale) + 2), max(2, int(h / scale) + 2)
    g = rnd.rand(gh, gw).astype(np.float32)
    im = Image.fromarray((g * 255).astype(np.uint8)).resize((int(gw * scale), int(gh * scale)), Image.BICUBIC)
    return np.asarray(im, np.float32)[:h, :w] / 255.0

def fbm(seed, base=24.0, oct=4):
    a, s, tot = 1.0, base, 0.0
    out = np.zeros((H, W), np.float32)
    for i in range(oct):
        out += noise(seed + i * 101, max(1.0, s)) * a
        tot += a; a *= 0.5; s /= 2
    return out / tot

YY, XX = np.mgrid[0:H, 0:W].astype(np.float32)

# ------------------------------------------------------------------ tela
class Canvas:
    def __init__(self, bg=0.0):
        self.g = np.full((H, W), bg, np.float32)
        self.gr = np.zeros((H, W), np.float32)
        self.ramp = None          # cores da camada "gr" (padrão: GREEN)

    # máscaras antialias
    def _mask(self, draw_fn):
        im = Image.new("L", (W * SS, H * SS), 0)
        draw_fn(ImageDraw.Draw(im), SS)
        return np.asarray(im.resize((W, H), Image.BOX), np.float32) / 255.0

    def m_poly(self, pts):
        return self._mask(lambda d, s: d.polygon([(x * s, y * s) for x, y in pts], fill=255))
    def m_rect(self, x0, y0, x1, y1):
        return self.m_poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)])
    def m_ell(self, cx, cy, rx, ry):
        return self._mask(lambda d, s: d.ellipse(((cx - rx) * s, (cy - ry) * s, (cx + rx) * s, (cy + ry) * s), fill=255))
    def m_line(self, pts, w=1.0):
        return self._mask(lambda d, s: d.line([(x * s, y * s) for x, y in pts], fill=255, width=max(1, int(w * s))))
    def m_text(self, txt, x, y, size, font="DejaVuSans-Bold.ttf"):
        f = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/" + font, size * SS)
        return self._mask(lambda d, s: d.text((x * s, y * s), txt, font=f, fill=255))

    # pintura
    def put(self, m, v, keep_green=False):
        v = np.asarray(v, np.float32)
        self.g = self.g * (1 - m) + v * m
        if not keep_green:
            self.gr = self.gr * (1 - m)
    def poly(self, pts, v): self.put(self.m_poly(pts), v)
    def rect(self, x0, y0, x1, y1, v): self.put(self.m_rect(x0, y0, x1, y1), v)
    def ell(self, cx, cy, rx, ry, v): self.put(self.m_ell(cx, cy, rx, ry), v)
    def line(self, pts, v, w=1.0): self.put(self.m_line(pts, w), v)
    def glow(self, cx, cy, r, amt, sx=1.0, sy=1.0):
        d = np.sqrt(((XX - cx) / sx) ** 2 + ((YY - cy) / sy) ** 2)
        self.gr = np.maximum(self.gr, np.clip(1 - d / r, 0, 1) ** 1.6 * amt)
    def light(self, cx, cy, r, amt, sx=1.0, sy=1.0):
        d = np.sqrt(((XX - cx) / sx) ** 2 + ((YY - cy) / sy) ** 2)
        self.g = np.clip(self.g + np.clip(1 - d / r, 0, 1) ** 2 * amt, 0, 1)
    def darken(self, m, f):
        self.g = self.g * (1 - m * f)

    def image(self):
        q = np.clip(np.floor(np.clip(self.g, 0, 1) * 7 + BT), 0, 7).astype(int)
        idx = np.array(GRAY)[q]
        gq = np.clip(np.floor(np.clip(self.gr, 0, 1) * 3 + BT), 0, 3).astype(int)
        gidx = np.array([0] + (self.ramp or GREEN))[gq]
        idx = np.where(gq > 0, gidx, idx)
        im = Image.fromarray(idx.astype(np.uint8), "P")
        im.putpalette(rgb_palette())
        return im

def lowres(cv, noise_amt=0.06, seed=0, lines=True):
    """Imagem de varredura lenta: metade da resolução, ruído e linhas."""
    rnd = np.random.RandomState(seed)
    g = cv.g.reshape(H // 2, 2, W // 2, 2).mean(axis=(1, 3))
    g = g + rnd.randn(*g.shape) * noise_amt
    if lines:
        for _ in range(5):
            y = rnd.randint(0, g.shape[0])
            g[y] = g[y] * 0.6 + rnd.rand() * 0.4
    cv.g = np.repeat(np.repeat(g, 2, 0), 2, 1).astype(np.float32)
    gr = cv.gr.reshape(H // 2, 2, W // 2, 2).mean(axis=(1, 3))
    cv.gr = np.repeat(np.repeat(gr, 2, 0), 2, 1).astype(np.float32)
    return cv

def stamp(cv, txt, x, y, v=0.95):
    """Texto pequeno (marca da câmera), fonte bitmap."""
    im = Image.new("L", (W, H), 0)
    ImageDraw.Draw(im).text((x, y), txt, font=ImageFont.load_default(), fill=255)
    m = np.asarray(im, np.float32) / 255.0
    cv.put(m, v)

# ------------------------------------------------------------------ elementos lunares
def sky(cv, y1, stars=0, seed=1):
    cv.rect(0, 0, W, y1, 0.0)
    rnd = random.Random(seed)
    for _ in range(stars):
        x, y = rnd.randrange(W), rnd.randrange(0, max(1, int(y1) - 2))
        cv.g[y, x] = rnd.choice([0.35, 0.5, 0.75, 1.0])

def ground(cv, y0, near=0.50, far=0.28, seed=3, rough=0.18, y1=H):
    t = np.clip((YY - y0) / max(1, (y1 - y0)), 0, 1)
    base = far + (near - far) * t
    tex = fbm(seed, 18, 4) - 0.5
    fine = noise(seed + 7, 1.5) - 0.5
    v = base + tex * rough + fine * 0.10
    m = (YY >= y0).astype(np.float32)
    cv.put(m, np.clip(v, 0, 1))

def crater(cv, cx, cy, rx, ry, sun=-1, depth=0.55, rim=0.18):
    """Cratera elíptica, sol vindo de 'sun' (-1 = esquerda): a parede do lado
    do sol fica em sombra (a borda a encobre); a parede oposta, clara."""
    inside = cv.m_ell(cx, cy, rx, ry)
    base = float(np.median(cv.g[int(max(0, cy - ry)):int(min(H, cy + ry + 1)),
                                int(max(0, cx - rx)):int(min(W, cx + rx + 1))]))
    cv.put(inside, base * (1 - depth * 0.35))
    sh = inside * (1 - cv.m_ell(cx - sun * rx * 0.55, cy + ry * 0.1, rx * 0.95, ry * 0.9))
    cv.put(sh, base * (1 - depth) * 0.25)
    wall = inside * cv.m_ell(cx - sun * rx * 0.62, cy, rx * 0.5, ry * 0.8)
    cv.put(wall * 0.8, min(1, base + 0.22))
    ring = cv.m_ell(cx, cy, rx + 1.5, ry + 1.0) * (1 - inside)
    cv.put(ring * 0.7 * np.clip((XX - cx) * -sun / rx, 0, 1), min(1, base + rim))

def rock(cv, cx, cy, r, v=0.7, shadow=14, sun=-1):
    # sombra comprida para o lado oposto ao sol
    sx = cx - sun * (r + shadow / 2)
    cv.ell(sx, cy + r * 0.35, shadow / 2 + r, r * 0.35, 0.03)
    cv.ell(cx, cy, r, r * 0.7, v * 0.55)
    cv.ell(cx + sun * r * 0.35, cy - r * 0.15, r * 0.6, r * 0.45, v)

def far_rim(cv, ybase, amp, seed, v=0.42, sun=-1):
    rnd = random.Random(seed)
    pts = [(0, ybase)]
    x = 0
    while x <= W:
        pts.append((x, ybase - amp * (0.5 + 0.5 * math.sin(x / 37.0 + seed)) - rnd.random() * amp * 0.4))
        x += 8
    pts += [(W, ybase + 2), (0, ybase + 2)]
    cv.poly(pts, v)
    # terraços: faixas mais escuras
    for k in range(1, 3):
        yy = ybase - amp * 0.3 * k
        cv.line([(0, yy), (W, yy - 1)], v * 0.75, 0.6)

def lamp_beam(cv, x, y, tx, ty, spread, amt):
    """Facho de luz (farol/lanterna) de (x,y) a (tx,ty)."""
    ang = math.atan2(ty - y, tx - x)
    a = np.arctan2(YY - y, XX - x)
    da = np.abs((a - ang + np.pi) % (2 * np.pi) - np.pi)
    dist = np.sqrt((XX - x) ** 2 + (YY - y) ** 2)
    reach = math.hypot(tx - x, ty - y)
    f = np.clip(1 - da / spread, 0, 1) * np.clip(1 - dist / reach, 0, 1)
    cv.g = np.clip(cv.g * (1 + f * amt * 2.0) + f * amt * 0.25, 0, 1)

# ------------------------------------------------------------------ objetos
def module_cyl(cv, x0, x1, ytop, ybot, v=0.62, sun=-1, windows=0, lit=True):
    """Módulo cilíndrico deitado, meio enterrado (visto de lado)."""
    h = ybot - ytop
    cv.ell((x0 + x1) / 2, ybot, (x1 - x0) / 2 + 6, 3, 0.05)  # sombra rente
    cv.poly([(x0, ybot), (x0 + 4, ytop + h * 0.25), (x0 + 12, ytop), (x1 - 12, ytop),
             (x1 - 4, ytop + h * 0.25), (x1, ybot)], v)
    # faixa de luz/sombra
    cv.rect(x0 + 2, ytop + 2, x1 - 2, ytop + h * 0.35, min(1, v + 0.18))
    cv.rect(x0 + 2, ytop + h * 0.7, x1 - 2, ybot, v * 0.7)
    for k in range(1, 4):
        xx = x0 + (x1 - x0) * k / 4
        cv.line([(xx, ytop + 1), (xx, ybot)], v * 0.6, 0.7)
    # aterro de regolito
    cv.poly([(x0 - 8, ybot + 1), (x0 + 6, ytop + h * 0.55), (x1 - 6, ytop + h * 0.55),
             (x1 + 8, ybot + 1)], 0.38)
    for i in range(windows):
        wx = x0 + 12 + i * ((x1 - x0 - 24) / max(1, windows - 1) if windows > 1 else 0)
        cv.rect(wx - 2, ytop + h * 0.28, wx + 2, ytop + h * 0.45, 1.0 if lit else 0.1)
        if lit: cv.light(wx, ytop + h * 0.36, 7, 0.25)

def dish(cv, cx, cy, r, down=True, v=0.8):
    if down:
        cv.poly([(cx - r, cy - 3), (cx + r, cy - 3), (cx + r * 0.6, cy + r * 0.45), (cx - r * 0.6, cy + r * 0.45)], v * 0.55)
        cv.ell(cx, cy - 3, r, 3.2, v)
        cv.line([(cx, cy - 3), (cx, cy + r * 0.9)], v * 0.9, 1)
    else:
        cv.ell(cx, cy, r, r * 0.55, v)
        cv.ell(cx + 2, cy + 1, r * 0.8, r * 0.38, v * 0.6)
        cv.line([(cx, cy), (cx - r * 0.3, cy - r * 0.9)], v, 1)

def lander_orfeu(cv, x, y, v=0.72, sun=-1):
    """Módulo de pouso moderno: corpo octogonal, tanques, pernas, sino do motor."""
    cv.ell(x + 44, y + 50, 40, 3, 0.06)
    # pernas
    for (a, b, c, d) in [(x + 4, y + 28, x - 8, y + 48), (x + 56, y + 28, x + 68, y + 48),
                         (x + 18, y + 32, x + 12, y + 50), (x + 42, y + 32, x + 48, y + 50)]:
        cv.line([(a, b), (c, d)], 0.55, 1.4)
        cv.ell(c, d, 4, 1.4, 0.7)
    # estágio de descida
    cv.rect(x + 2, y + 22, x + 58, y + 34, v * 0.75)
    cv.rect(x + 2, y + 22, x + 30, y + 34, min(1, v * 0.95))
    cv.poly([(x + 24, y + 34), (x + 36, y + 34), (x + 40, y + 42), (x + 20, y + 42)], 0.3)
    # cabine
    cv.poly([(x + 10, y + 22), (x + 10, y + 6), (x + 18, y), (x + 42, y), (x + 50, y + 6), (x + 50, y + 22)], v)
    cv.poly([(x + 10, y + 22), (x + 10, y + 6), (x + 18, y), (x + 26, y), (x + 26, y + 22)], min(1, v + 0.2))
    cv.rect(x + 30, y + 6, x + 40, y + 13, 0.12)
    cv.light(x + 35, y + 9, 6, 0.15)
    cv.line([(x + 42, y), (x + 46, y - 10)], 0.8, 0.8)
    cv.ell(x + 46, y - 11, 3, 1.5, 0.85)

def lk(cv, x, y, v=0.66, scale=1.0, lit_from=-1):
    """LK soviético: cabine esférica sobre bloco de subida, estágio de pouso com
    quatro pernas largas e escada. (x,y) = topo da esfera."""
    s = scale
    def P(px, py): return (x + px * s, y + py * s)
    cv.ell(*P(0, 76), 46 * s, 4 * s, 0.03)
    # estágio de pouso: plataforma e pernas
    cv.poly([P(-30, 48), P(30, 48), P(26, 56), P(-26, 56)], v * 0.6)
    for (a, b) in [((-26, 52), (-46, 74)), ((26, 52), (46, 74)), ((-10, 56), (-16, 76)), ((10, 56), (16, 76))]:
        cv.line([P(*a), P(*b)], 0.5, 1.6 * s)
        cv.ell(*P(b[0], b[1]), 5 * s, 1.6 * s, 0.62)
    # tanques do bloco de subida
    cv.ell(*P(-18, 42), 9 * s, 7 * s, v * 0.75)
    cv.ell(*P(18, 42), 9 * s, 7 * s, v * 0.55)
    # esfera da cabine
    cv.ell(*P(0, 22), 22 * s, 22 * s, v * 0.7)
    cv.ell(*P(-6, 16), 15 * s, 15 * s, min(1, v * 1.05))
    cv.ell(*P(-10, 10), 6 * s, 5 * s, min(1, v * 1.25))
    # escotilha e vigia
    cv.ell(*P(4, 22), 7 * s, 7 * s, v * 0.45)
    cv.ell(*P(4, 22), 5 * s, 5 * s, v * 0.6)
    cv.ell(*P(-14, 26), 3.5 * s, 3 * s, 0.08)
    # antenas
    cv.line([P(14, 4), P(26, -10)], 0.8, 0.8)
    cv.line([P(-12, 4), P(-24, -6)], 0.7, 0.8)
    # escada
    for k in range(6):
        cv.line([P(8, 50 + k * 4), P(16, 50 + k * 4)], 0.7, 0.7)
    cv.line([P(8, 48), P(10, 74)], 0.6, 0.8)
    cv.line([P(16, 48), P(18, 74)], 0.6, 0.8)
    # inscrição CCCP (traços)
    cv.put(cv.m_text("CCCP", x - 16 * s, y + 36 * s, max(4, int(6 * s))), 0.25)

def rover(cv, x, y, v=0.6, lights=False):
    """Jipe lunar aberto: chassi, quatro rodas, assentos, antena."""
    cv.ell(x + 30, y + 22, 36, 3, 0.04)
    for wx in (x + 6, x + 54):
        cv.ell(wx, y + 17, 7, 6, 0.18)
        cv.ell(wx, y + 17, 4, 3.5, 0.5)
    cv.poly([(x - 4, y + 12), (x + 64, y + 12), (x + 60, y + 6), (x, y + 6)], v)
    cv.rect(x + 18, y - 2, x + 30, y + 6, v * 0.8)
    cv.rect(x + 34, y - 2, x + 46, y + 6, v * 0.8)
    cv.line([(x + 52, y + 6), (x + 50, y - 14)], 0.75, 0.8)
    cv.ell(x + 50, y - 15, 5, 2, 0.8)
    if lights:
        cv.light(x + 64, y + 9, 8, 0.6)

def stars_band(cv, y0, y1, n, seed):
    rnd = random.Random(seed)
    for _ in range(n):
        x, y = rnd.randrange(W), rnd.randrange(y0, y1)
        cv.g[y, x] = rnd.choice([0.4, 0.6, 0.9, 1.0])

# ------------------------------------------------------------------ interiores
def panel_wall(cv, x0, y0, x1, y1, v=0.32, step=22, seed=5):
    cv.rect(x0, y0, x1, y1, v)
    for xx in range(int(x0), int(x1), step):
        cv.line([(xx, y0), (xx, y1)], v * 0.6, 0.7)
        cv.line([(xx + 1, y0), (xx + 1, y1)], min(1, v * 1.25), 0.5)
    cv.line([(x0, y0 + (y1 - y0) * 0.45), (x1, y0 + (y1 - y0) * 0.45)], v * 0.65, 0.7)
    rnd = random.Random(seed)
    for _ in range(int((x1 - x0) * (y1 - y0) / 500)):
        rx, ry = rnd.uniform(x0, x1), rnd.uniform(y0, y1)
        cv.ell(rx, ry, 0.6, 0.6, v * 0.7)

def curved_room(cv, light=0.4, floor=0.22, ceil=0.18):
    """Módulo cilíndrico por dentro: teto curvo, piso, paredes de painéis."""
    cv.rect(0, 0, W, H, ceil)
    t = np.clip(YY / H, 0, 1)
    cv.g = (ceil + (light - ceil) * np.sin(t * np.pi) * 0.9).astype(np.float32)
    cv.poly([(0, 104), (W, 104), (W, H), (0, H)], floor)
    for k in range(0, W, 18):
        cv.line([(k, 104), (k - 30 + k * 0.2, H)], floor * 0.7, 0.6)
    cv.line([(0, 104), (W, 104)], light * 0.6, 1)
    for y in (10, 18):
        cv.line([(0, y), (W, y)], ceil * 0.6, 0.6)

def screen(cv, x0, y0, x1, y1, on=0.75, lines=True, seed=0):
    cv.rect(x0 - 1, y0 - 1, x1 + 1, y1 + 1, 0.12)
    cv.rect(x0, y0, x1, y1, 0.06)
    if on:
        rnd = random.Random(seed)
        if lines:
            for yy in range(int(y0) + 2, int(y1) - 1, 3):
                cv.line([(x0 + 2, yy), (x0 + 2 + rnd.uniform(0.3, 1.0) * (x1 - x0 - 4), yy)], on, 0.6)
        cv.light((x0 + x1) / 2, (y0 + y1) / 2, (x1 - x0) * 0.9, on * 0.12)

def bunk(cv, x0, y0, w, v=0.5):
    cv.rect(x0, y0, x0 + w, y0 + 6, v)
    cv.rect(x0, y0 - 3, x0 + w, y0, min(1, v + 0.25))
    cv.rect(x0, y0 + 6, x0 + w, y0 + 8, v * 0.5)

def suit_on_rack(cv, cx, top, v=0.72):
    """Traje vazio pendurado num cabide: só o tronco aparece acima do banco;
    mangas caídas, gola vazia. É um objeto, não uma figura."""
    cv.line([(cx - 12, top + 4), (cx, top), (cx + 12, top + 4)], v * 0.9, 1.2)
    cv.poly([(cx - 12, top + 4), (cx + 12, top + 4), (cx + 10, top + 36), (cx - 10, top + 36)], v)
    cv.poly([(cx - 12, top + 4), (cx - 15, top + 10), (cx - 14, top + 30), (cx - 11, top + 30), (cx - 10, top + 12)], v * 0.8)
    cv.poly([(cx + 12, top + 4), (cx + 15, top + 10), (cx + 14, top + 30), (cx + 11, top + 30), (cx + 10, top + 12)], v * 0.65)
    cv.rect(cx - 6, top + 12, cx + 6, top + 22, v * 0.55)
    cv.ell(cx, top + 4, 6, 2.4, v * 0.45)
    cv.ell(cx, top + 4, 3.5, 1.3, 0.04)
    cv.line([(cx - 10, top + 28), (cx + 10, top + 30)], v * 0.6, 0.6)

def bench(cv, x0, x1, y, v=0.4):
    cv.rect(x0, y, x1, y + 6, v)
    cv.rect(x0, y, x1, y + 2, min(1, v + 0.2))
    cv.rect(x0 + 4, y + 6, x0 + 7, y + 30, v * 0.6); cv.rect(x1 - 7, y + 6, x1 - 4, y + 30, v * 0.6)
    for k, bx in enumerate(range(int(x0) + 12, int(x1) - 12, 19)):
        cv.ell(bx, y + 28, 5, 2.5, v * 0.9); cv.ell(bx + 8, y + 28, 5, 2.5, v * 0.8)

def door(cv, x0, y0, x1, y1, v=0.42, open_=False, label=None):
    cv.rect(x0 - 2, y0 - 2, x1 + 2, y1, v * 0.6)
    cv.rect(x0, y0, x1, y1, 0.05 if open_ else v)
    if not open_:
        cv.line([((x0 + x1) / 2, y0), ((x0 + x1) / 2, y1)], v * 0.6, 0.8)
        cv.rect(x0 + 2, y0 + 3, x1 - 2, y0 + 7, min(1, v + 0.3))
    if label:
        cv.put(cv.m_text(label, x0 + 1, y0 - 9, 6), 0.8)

def hatch_round(cv, cx, cy, r, v=0.45):
    cv.ell(cx, cy, r + 3, r + 3, v * 0.6)
    cv.ell(cx, cy, r, r, v)
    cv.ell(cx, cy, r * 0.75, r * 0.75, v * 0.8)
    cv.ell(cx - r * 0.2, cy - r * 0.25, r * 0.28, r * 0.22, 0.75)
    cv.line([(cx - r * 0.5, cy + r * 0.3), (cx + r * 0.5, cy + r * 0.3)], 0.7, 1.2)

