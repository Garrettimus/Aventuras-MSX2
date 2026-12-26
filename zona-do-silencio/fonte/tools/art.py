# -*- coding: utf-8 -*-
"""Cenários de ZONA DO SILÊNCIO para SCREEN 5 (256 x 136, 16 cores).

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
    (3, 7, 3),  # 9  verde da criatura
    (6, 5, 2),  # 10 DIVERG
    (5, 7, 5),  # 11 verde claro da criatura
    (3, 4, 6),  # 12 RECONST
    (1, 4, 1),  # 13 verde escuro da criatura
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

SCENE_FX = {"luna3": 1, "sstv1": 1, "sstv2": 1, "sstv3": 1, "sstv4": 2, "sstv_fim": 1}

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
        gidx = np.array([0] + GREEN)[gq]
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

# ------------------------------------------------------------------ cenas
def title():
    cv = Canvas(0)
    stars_band(cv, 0, 136, 70, 9)
    # a Lua, face oculta, iluminada pela direita
    cx, cy, r = 196, 70, 64
    d = np.sqrt((XX - cx) ** 2 + (YY - cy) ** 2) / r
    disk = np.clip((1 - d) * r, 0, 1)
    nx = (XX - cx) / r; ny = (YY - cy) / r
    nz = np.sqrt(np.clip(1 - nx * nx - ny * ny, 0, 1))
    lam = np.clip(nx * 0.8 + nz * 0.35 - ny * 0.1, 0, 1)
    tex = fbm(41, 10, 5)
    v = lam * (0.55 + 0.6 * (tex - 0.5)) + 0.02
    cv.g = cv.g * (1 - disk) + disk * np.clip(v, 0, 1)
    rnd = random.Random(4)
    for _ in range(26):
        a, rr = rnd.uniform(0, 2 * math.pi), rnd.uniform(0, 0.9) ** 0.7 * r
        ccx, ccy = cx + math.cos(a) * rr, cy + math.sin(a) * rr
        if math.hypot(ccx - cx, ccy - cy) < r - 6:
            sz = rnd.uniform(2, 7)
            crater(cv, ccx, ccy, sz, sz * (0.6 + 0.4 * math.sqrt(max(0, 1 - ((ccx - cx) / r) ** 2))), sun=1, depth=0.5, rim=0.1)
    # um ponto verde no centro da face oculta
    cv.glow(cx - 6, cy + 4, 5, 0.95)
    # logotipo
    for (dx, dy, val) in ((1, 1, 0.05), (0, 0, 0.95)):
        cv.put(cv.m_text("ZONA DO", 10 + dx, 26 + dy, 18), val)
        cv.put(cv.m_text("SILÊNCIO", 10 + dx, 46 + dy, 24), val)
    cv.rect(12, 80, 118, 81, 0.5)
    return cv.image()

def daylight_plain(cv, horizon, seed):
    sky(cv, horizon, 0)
    far_rim(cv, horizon + 4, 10, seed, v=0.36)
    ground(cv, horizon + 4, near=0.52, far=0.30, seed=seed)

def pouso():
    cv = Canvas(0)
    daylight_plain(cv, 48, 11)
    crater(cv, 200, 112, 26, 7, sun=-1)
    crater(cv, 60, 116, 12, 4, sun=-1)
    crater(cv, 130, 66, 9, 2.4, sun=-1)
    # sol baixo à esquerda
    cv.ell(14, 46, 9, 9, 1.0); cv.light(14, 46, 30, 0.15)
    # base: módulos e mastro
    module_cyl(cv, 152, 196, 66, 84, v=0.6, windows=2)
    module_cyl(cv, 192, 228, 70, 86, v=0.55, windows=1)
    cv.line([(236, 88), (236, 36)], 0.75, 1.4)
    dish(cv, 236, 36, 9, down=True)
    cv.line([(236, 88), (270, 92)], 0.03, 3)
    # Orfeu
    lander_orfeu(cv, 30, 56)
    # pegadas
    rnd = random.Random(2)
    for i in range(26):
        x = 104 + i * 3.6 + rnd.uniform(-1, 1); y = 118 - i * 0.9 + (i % 2) * 3
        cv.ell(x, y, 1.6, 0.8, 0.22)
    for r in [(120, 96, 2.5), (90, 124, 3), (238, 118, 4), (16, 104, 2)]:
        rock(cv, *r)
    return cv.image()

def mastro():
    cv = Canvas(0)
    daylight_plain(cv, 44, 17)
    cv.ell(10, 42, 8, 8, 1.0)
    module_cyl(cv, 20, 90, 60, 86, v=0.58, windows=2)
    # abrigo do jipe (vazio)
    cv.poly([(178, 96), (182, 62), (250, 62), (254, 96)], 0.18)
    cv.poly([(176, 62), (252, 62), (246, 56), (182, 56)], 0.62)
    cv.rect(182, 62, 186, 96, 0.55); cv.rect(246, 62, 250, 96, 0.4)
    cv.line([(196, 96), (214, 90), (226, 96)], 0.5, 1)
    # mastro e antena virada para baixo
    cv.line([(130, 102), (130, 30)], 0.78, 2.2)
    cv.line([(126, 102), (130, 70)], 0.5, 0.8); cv.line([(134, 102), (130, 70)], 0.5, 0.8)
    dish(cv, 128, 30, 26, down=True)
    # amassados no aro
    for k in range(5):
        cv.ell(112 + k * 5, 27, 1.2, 1, 0.3)
    cv.rect(118, 82, 142, 100, 0.55); cv.rect(118, 82, 130, 100, 0.72)
    cv.rect(121, 86, 139, 88, 0.3)
    # trilhas de pneus para noroeste (esquerda, rumo ao horizonte)
    for off in (0, 7):
        cv.line([(176 + off, 98), (110 + off, 104), (60 + off * 0.6, 112), (0, 120 + off)], 0.22, 1.4)
    cv.line([(150, 118), (172, 114), (200, 120)], 0.3, 2)
    return cv.image()

def planicie():
    cv = Canvas(0)
    daylight_plain(cv, 46, 23)
    cv.ell(6, 44, 7, 7, 1.0)
    crater(cv, 170, 70, 14, 3.5)
    crater(cv, 40, 120, 20, 6)
    # trilhas do jipe chegando
    for off in (0, 6):
        cv.line([(0, 92 + off), (40, 88 + off), (70, 82 + off)], 0.24, 1.3)
    rover(cv, 70, 70, v=0.58)
    # pegadas saindo para oeste (direita = fundo do fosso)
    rnd = random.Random(8)
    for i in range(30):
        x = 132 + i * 4 + rnd.uniform(-1, 1); y = 100 + i * 0.4 + (i % 2) * 3
        cv.ell(x, y, 1.6, 0.8, 0.2)
    # mancha escura do fosso ao longe
    cv.ell(232, 74, 26, 4, 0.04)
    cv.ell(232, 73, 22, 2.6, 0.0)
    for r in [(110, 120, 3), (200, 118, 2.5), (22, 70, 2)]:
        rock(cv, *r)
    return cv.image()

def borda():
    cv = Canvas(0)
    sky(cv, 40, 0)
    far_rim(cv, 46, 6, 31, v=0.3)
    ground(cv, 46, near=0.55, far=0.3, seed=31)
    # o fosso: elipse escura com parede iluminada no lado distante
    cv.ell(134, 92, 96, 34, 0.0)
    m = cv.m_ell(134, 78, 92, 20) * (YY < 82)
    cv.put(m * np.clip((82 - YY) / 16, 0, 1), 0.42)
    # beirada saliente (lado de cá), escura em baixo
    cv.poly([(38, 70), (230, 70), (224, 64), (44, 64)], 0.5)
    cv.poly([(42, 70), (226, 70), (210, 74), (60, 74)], 0.12)
    # o LK lá no fundo, pequeno, na sombra
    lk(cv, 150, 86, v=0.28, scale=0.28)
    # corda e estaca
    cv.line([(30, 128), (34, 92)], 0.78, 1.6)
    cv.ell(34, 92, 3, 2, 0.8)
    cv.line([(34, 94), (52, 98), (74, 110)], 0.7, 1.1)
    # pegadas na borda
    rnd = random.Random(5)
    for i in range(14):
        cv.ell(60 + i * 4 + rnd.uniform(-1, 1), 120 - i * 0.6 + (i % 2) * 2, 1.5, 0.8, 0.22)
    return cv.image()

def fosso_base(cv, night=False):
    cv.rect(0, 0, W, H, 0.0)
    # teto da beirada, à esquerda e em cima
    cv.poly([(0, 0), (256, 0), (256, 10), (150, 16), (60, 24), (0, 30)], 0.10)
    # parede do fundo
    wall = fbm(61, 14, 4)
    m = (YY < 104).astype(np.float32) * (YY > 16)
    light = 0.0 if night else np.clip((XX - 140) / 120, 0, 1) * 0.55
    cv.put(m, np.clip(0.06 + light * (0.6 + 0.8 * (wall - 0.5)), 0, 1))
    # chão
    ground(cv, 100, near=0.30 if night else 0.42, far=0.10 if night else 0.18, seed=63, rough=0.16)
    if not night:
        # mancha de sol que entra pela abertura, à direita
        cv.light(214, 118, 46, 0.35, sx=1.4, sy=0.5)
    # corda
    cv.line([(236, 0), (234, 112)], 0.7, 1.2)
    cv.ell(234, 114, 4, 1.5, 0.6)

def fosso():
    cv = Canvas(0)
    fosso_base(cv)
    # sulcos de arraste vindo da direita
    for (y0, y1) in ((122, 110), (130, 116)):
        cv.put(cv.m_poly([(256, y0 - 2), (256, y0 + 2), (150, y1 + 1.2), (150, y1 - 1.2)]) * 0.6, 0.05)
    lk(cv, 104, 34, v=0.6, scale=1.0)
    # pegadas indo para a sombra (esquerda)
    rnd = random.Random(6)
    for i in range(20):
        cv.ell(90 - i * 4 + rnd.uniform(-1, 1), 118 - i * 0.5 + (i % 2) * 2, 1.5, 0.7, 0.12)
    cv.light(106, 60, 60, 0.12)   # lanternas
    return cv.image()

def fosso_n():
    cv = Canvas(0)
    fosso_base(cv, night=True)
    # marcas das quatro patas e a protuberância
    for (x, y) in ((58, 110), (150, 110), (88, 116), (120, 116)):
        cv.ell(x, y, 6, 2, 0.04)
    m = cv.m_ell(104, 84, 26, 12) * (YY < 88)
    sh = np.clip(0.25 + (104 - XX) / 90 + (88 - YY) / 40, 0, 1)
    cv.put(m, np.clip(0.18 + 0.35 * sh, 0, 1))
    cv.ell(96, 78, 10, 3, 0.55)
    cv.line([(86, 84), (104, 86), (122, 84)], 0.12, 0.6)   # uma junta fina, como pálpebra
    # caixa de equipamento
    cv.rect(178, 88, 210, 102, 0.45); cv.rect(178, 88, 210, 92, 0.65)
    # faróis do jipe lá de cima
    lamp_beam(cv, 230, 0, 110, 120, 0.35, 0.6)
    cv.light(110, 108, 70, 0.18, sx=1.6, sy=0.6)
    return cv.image()

def lk_int():
    cv = Canvas(0)
    # cabine esférica apertada
    d = np.sqrt(((XX - 128) / 150) ** 2 + ((YY - 70) / 90) ** 2)
    cv.g = np.clip(0.42 - d * 0.36, 0, 1).astype(np.float32)
    # vigia em frente: parede de rocha muito perto
    cv.ell(128, 38, 30, 20, 0.2)
    cv.ell(128, 38, 26, 17, 0.05)
    rockv = fbm(71, 6, 4)
    m = cv.m_ell(128, 38, 25, 16)
    cv.put(m, 0.06 + rockv * 0.12)
    # painel com mostradores
    cv.poly([(56, 96), (200, 96), (190, 66), (66, 66)], 0.3)
    rnd = random.Random(3)
    for i in range(9):
        x = 74 + i * 14
        cv.ell(x, 76, 4.5, 4.5, 0.12); cv.ell(x, 76, 3.5, 3.5, 0.62)
        a = rnd.uniform(-2.4, -0.7)
        cv.line([(x, 76), (x + math.cos(a) * 3, 76 + math.sin(a) * 3)], 0.05, 0.6)
    for i in range(14):
        cv.rect(72 + i * 8, 87, 75 + i * 8, 91, 0.55)
    # kit de sobrevivência com coldre vazio
    cv.rect(8, 60, 46, 102, 0.36); cv.rect(10, 62, 44, 66, 0.5)
    cv.poly([(16, 70), (30, 70), (28, 92), (20, 92)], 0.2)
    cv.rect(32, 82, 44, 96, 0.5); cv.rect(33, 83, 43, 86, 0.1)
    # caderno na prateleira
    cv.rect(206, 78, 250, 82, 0.3)
    cv.rect(214, 70, 240, 78, 0.62); cv.line([(214, 74), (240, 74)], 0.3, 0.6)
    # escotilha de saída aberta
    cv.ell(232, 38, 20, 20, 0.28); cv.ell(232, 38, 16, 16, 0.0)
    cv.light(232, 38, 18, 0.06)
    # lanterna do capacete
    cv.light(128, 80, 90, 0.10)
    return cv.image()

# ---- interiores da base
def eclusa_scene(night=False):
    cv = Canvas(0)
    L = 0.25 if night else 0.42
    curved_room(cv, light=L, floor=L * 0.55, ceil=L * 0.45)
    panel_wall(cv, 0, 20, 256, 104, v=L * 0.8, seed=12)
    hatch_round(cv, 34, 66, 28, v=L * 1.2)
    # suporte com cinco ganchos, três trajes (de dia) / mais trajes (à noite)
    cv.rect(74, 26, 168, 30, L * 1.5)
    names = 6 if night else 5
    for k in range(5):
        x = 82 + k * 19
        cv.line([(x, 30), (x, 36)], L * 1.6, 1)
    hang = [0, 1, 2, 3, 4] if night else [0, 1, 2]
    for k in hang:
        suit_on_rack(cv, 82 + k * 19, 32, v=min(1, L * (1.9 if k < 3 else 1.6)))
    bench(cv, 72, 168, 66, v=L * 1.1)
    # painel da eclusa
    cv.rect(178, 50, 200, 76, 0.12)
    screen(cv, 181, 53, 197, 66, on=0.7 if not night else 0.55)
    for k in range(3):
        cv.ell(184 + k * 6, 71, 1.5, 1.5, 0.85 if k == 0 else 0.4)
    # portas
    door(cv, 208, 38, 226, 100, v=L * 1.3, label="HAB")
    door(cv, 232, 38, 250, 100, v=L * 1.3, label="RAD")
    cv.rect(182, 88, 200, 112, 0.05)   # corredor da estufa
    if night:
        cv.light(128, 0, 140, -0.1)
    else:
        cv.light(128, 10, 120, 0.08)
    return cv.image()

def eclusa(): return eclusa_scene(False)
def eclusa_n(): return eclusa_scene(True)

def hab_scene(night=False):
    cv = Canvas(0)
    L = 0.24 if night else 0.44
    curved_room(cv, light=L, floor=L * 0.55, ceil=L * 0.4)
    panel_wall(cv, 0, 22, 256, 104, v=L * 0.75, seed=21)
    # catres em dois níveis, à esquerda
    for y in (48, 76, 100):
        bunk(cv, 6, y, 76, v=L * 1.3)
    cv.line([(6, 40), (6, 104)], L, 1.2); cv.line([(82, 40), (82, 104)], L, 1.2)
    # lençol caído
    cv.poly([(40, 108), (70, 104), (78, 114), (46, 118)], L * 1.4)
    # vigia
    cv.ell(126, 38, 16, 14, L * 0.6)
    cv.ell(126, 38, 13, 11, 0.02)
    if not night:
        far = cv.m_ell(126, 38, 12, 10) * (YY > 40)
        cv.put(far, 0.3)
    else:
        stars_band(cv, 28, 48, 0, 1)
    # porta da eclusa
    door(cv, 182, 32, 208, 84, v=L * 1.3)
    # armário de Carlos
    cv.rect(222, 30, 254, 108, L * 1.15)
    cv.line([(238, 30), (238, 108)], L * 0.7, 0.8)
    cv.rect(226, 40, 236, 54, 0.6 if not night else 0.4)  # o cartão-postal
    cv.ell(231, 47, 3.5, 3.5, 0.25)
    # cadeiras e caixas jogadas
    cv.poly([(168, 116), (184, 96), (196, 100), (182, 118)], L * 1.2)
    cv.rect(196, 98, 214, 114, L * 1.0); cv.line([(196, 106), (214, 106)], L * 0.6, 0.7)
    cv.poly([(206, 92), (218, 90), (220, 100), (208, 102)], L * 0.9)
    # filtro de ar
    cv.rect(60, 12, 96, 22, L * 1.3)
    for k in range(7):
        cv.line([(63 + k * 5, 14), (63 + k * 5, 20)], L * 0.6, 0.6)
    # no chão: o macacão (de dia) / a marca e a manta (à noite)
    if night:
        cv.poly([(104, 110), (156, 106), (160, 114), (106, 118)], L * 0.6)
    else:
        # um macacão amarfanhado no chão, entre os catres
        cv.poly([(102, 108), (118, 101), (140, 103), (160, 100), (163, 108), (150, 114), (128, 112), (106, 117)], 0.40)
        cv.poly([(110, 107), (126, 104), (146, 105), (156, 104), (150, 109), (128, 108)], 0.52)
    cv.light(128, 4, 120, 0.10 if not night else 0.02)
    return cv.image()

def hab(): return hab_scene(False)
def hab_n(): return hab_scene(True)

def verde_hab():
    """A vigia do alojamento, de perto, com a luz verde sobre a borda."""
    cv = Canvas(0)
    cv.rect(0, 0, W, H, 0.16)
    panel_wall(cv, 0, 0, 256, 136, v=0.16, seed=24)
    cv.ell(128, 66, 70, 56, 0.3)
    cv.ell(128, 66, 62, 49, 0.0)
    m = cv.m_ell(128, 66, 61, 48)
    sky_m = m * (YY < 86)
    rim = m * (YY >= 86)
    cv.put(rim, 0.04)
    cv.poly([(68, 88), (100, 82), (140, 84), (170, 80), (190, 86), (190, 92), (68, 92)], 0.06)
    cv.glow(150, 80, 30, 1.0, sx=1.6, sy=0.8)
    cv.glow(150, 82, 60, 0.45, sx=2.0, sy=1.0)
    cv.gr = cv.gr * m
    for k in range(12):
        a = k * math.pi / 6
        cv.ell(128 + math.cos(a) * 66, 66 + math.sin(a) * 52, 2, 2, 0.5)
    return cv.image()

def lab_scene(night=False, cap5=False):
    cv = Canvas(0)
    L = 0.22 if night else 0.42
    curved_room(cv, light=L, floor=L * 0.55, ceil=L * 0.4)
    panel_wall(cv, 0, 22, 256, 104, v=L * 0.75, seed=31)
    # console à esquerda
    cv.poly([(14, 100), (94, 100), (90, 70), (18, 70)], L * 1.2)
    cv.rect(14, 100, 94, 104, L * 0.6)
    for i in range(3):
        screen(cv, 20 + i * 24, 46, 38 + i * 24, 64, on=0.7 if not night else 0.55, seed=i)
    for i in range(10):
        cv.rect(22 + i * 7, 82, 26 + i * 7, 86, 0.65 if i % 3 else 0.9)
    # terminal de Carlos (centro); à noite vira o monitor do receptor
    cv.rect(98, 92, 148, 100, L * 1.1)
    screen(cv, 102, 62, 144, 90, on=0.6, lines=not (night and cap5), seed=9)
    if night and cap5:
        rnd = np.random.RandomState(4)
        sub = rnd.rand(28, 42) * 0.5
        cv.g[62:90, 102:144] = np.maximum(cv.g[62:90, 102:144], sub.astype(np.float32))
    cv.rect(110, 92, 136, 96, L * 0.7)
    # receptor em rack
    cv.rect(160, 28, 210, 100, L * 1.1)
    for k in range(6):
        y = 32 + k * 11
        cv.rect(163, y, 207, y + 8, L * 0.7)
        cv.ell(168, y + 4, 1.4, 1.4, 0.9 if (k + int(night)) % 2 else 0.35)
        cv.rect(176, y + 2, 202, y + 6, 0.08)
        cv.line([(178, y + 4), (186, y + 2), (192, y + 6), (200, y + 4)], 0.75, 0.6)
    # mapa de Dédalo na parede
    cv.rect(98, 14, 154, 46, 0.7 if not night else 0.4)
    cv.ell(122, 30, 14, 12, 0.5 if not night else 0.3)
    cv.ell(122, 30, 11, 9, 0.62 if not night else 0.36)
    cv.ell(146, 20, 2.5, 2.5, 0.2)
    cv.put(cv.m_text("K7", 140, 22, 6), 0.1)
    # vigia
    cv.ell(234, 34, 15, 14, L * 0.7); cv.ell(234, 34, 12, 11, 0.03)
    if not night:
        cv.put(cv.m_ell(234, 34, 11, 10) * (YY > 36), 0.3)
        cv.line([(230, 46), (230, 26)], 0.7, 1)
        dish(cv, 230, 26, 6, down=True, v=0.8)
    # porta da eclusa (direita, embaixo)
    door(cv, 224, 64, 252, 110, v=L * 1.3)
    cv.light(128, 0, 140, 0.08 if not night else -0.02)
    if night:
        cv.light(122, 76, 40, 0.10)
    return cv.image()

def lab(): return lab_scene(False)
def lab_n(): return lab_scene(True, cap5=True)

def lab_verde():
    """O rádio banhado de luz verde; da porta, só a sombra de dedos longos."""
    cv = Canvas(0)
    L = 0.26
    curved_room(cv, light=L, floor=L * 0.55, ceil=L * 0.4)
    panel_wall(cv, 0, 22, 256, 104, v=L * 0.75, seed=31)
    cv.poly([(14, 100), (94, 100), (90, 70), (18, 70)], L * 1.2)
    for i in range(3):
        screen(cv, 20 + i * 24, 46, 38 + i * 24, 64, on=0.4, seed=i)
    screen(cv, 102, 62, 144, 90, on=0.5, seed=9)
    cv.rect(160, 28, 210, 100, L * 1.1)
    for k in range(6):
        cv.rect(163, 32 + k * 11, 207, 40 + k * 11, L * 0.7)
    door(cv, 224, 64, 252, 110, v=0.02, open_=True)
    cv.glow(238, 88, 90, 0.9, sx=1.2, sy=1.0)
    cv.glow(240, 88, 26, 1.0)
    # sombra comprida no chão e na parede: dedos longos, dois polegares
    sh = np.zeros((H, W), np.float32)
    for ang, ln in [(0.10, 120), (0.02, 138), (-0.06, 144), (-0.14, 132), (0.30, 90), (0.42, 84)]:
        sh = np.maximum(sh, cv.m_line([(224, 100), (224 - ln * math.cos(ang), 100 - ln * math.sin(ang) * 0.5)], 2.6))
    sh = np.maximum(sh, cv.m_ell(214, 100, 12, 6))
    cv.g = cv.g * (1 - sh * 0.9)
    cv.gr = cv.gr * (1 - sh)
    return cv.image()

def deposito():
    cv = Canvas(0)
    L = 0.2
    curved_room(cv, light=L, floor=L * 0.6, ceil=L * 0.4)
    panel_wall(cv, 0, 18, 256, 104, v=L * 0.8, seed=41)
    # amassados de tiros na parede
    rnd = random.Random(7)
    for _ in range(9):
        x, y = rnd.uniform(78, 156), rnd.uniform(26, 64)
        cv.ell(x, y, 2.2, 2.0, 0.06); cv.ell(x - 0.6, y - 0.6, 1.0, 0.9, 0.55)
        cv.line([(x, y), (x + rnd.uniform(-6, 6), y + rnd.uniform(-4, 4))], 0.45, 0.5)
    # prateleira com o gravador
    cv.rect(14, 56, 60, 60, L * 1.6)
    cv.rect(22, 46, 44, 56, 0.55); cv.rect(25, 49, 41, 52, 0.15)
    # painel do reator
    cv.rect(14, 68, 62, 108, L * 1.4)
    screen(cv, 18, 72, 58, 86, on=0.55, seed=3)
    for k in range(4):
        cv.ell(22 + k * 10, 96, 2, 2, 0.8 if k == 1 else 0.4)
    # caixas e o canto escuro
    for (x, y, w, h) in ((168, 74, 30, 34), (196, 82, 26, 26), (214, 66, 34, 42), (180, 60, 24, 14)):
        cv.rect(x, y, x + w, y + h, L * 1.5)
        cv.line([(x, y + h / 2), (x + w, y + h / 2)], L * 0.8, 0.7)
        cv.rect(x, y, x + w, y + 2, L * 2.0)
    cv.put(cv.m_rect(196, 104, 250, 112), 0.03)
    # pano sobre algo, entre as caixas
    cv.poly([(200, 108), (240, 106), (246, 112), (204, 114)], 0.55)
    # estojos no chão
    for _ in range(7):
        x, y = rnd.uniform(100, 142), rnd.uniform(106, 116)
        cv.line([(x, y), (x + 2, y + 0.6)], 0.85, 1.0)
    # porta
    door(cv, 224, 20, 250, 58, v=0.3)
    cv.light(110, 0, 100, 0.08)
    return cv.image()

def estufa():
    cv = Canvas(0)
    L = 0.4
    curved_room(cv, light=L, floor=L * 0.5, ceil=L * 0.35)
    # lâmpadas de cultivo
    for k in range(5):
        x = 24 + k * 40
        cv.rect(x, 12, x + 30, 16, 1.0); cv.light(x + 15, 18, 40, 0.18, sy=1.6)
    # canteiros com plantas roxas (aqui: escuras, retorcidas)
    rnd = random.Random(12)
    for row, y in enumerate((58, 80)):
        cv.rect(18, y + 12, 160, y + 18, 0.5)
        for i in range(24):
            x = 22 + i * 5.8 + rnd.uniform(-1, 1)
            hgt = rnd.uniform(10, 22)
            for j in range(3):
                a = rnd.uniform(-1.2, 1.2)
                cv.line([(x, y + 12), (x + math.sin(a) * 5, y + 12 - hgt * 0.6), (x + math.sin(a) * 9, y + 12 - hgt)], 0.14, 1.4)
                cv.ell(x + math.sin(a) * 9, y + 12 - hgt, 2.4, 1.6, 0.22)
    # bancada de Ramón
    cv.rect(170, 84, 244, 90, 0.6); cv.rect(174, 90, 178, 108, 0.4); cv.rect(236, 90, 240, 108, 0.4)
    cv.rect(180, 76, 204, 84, 0.85); cv.line([(184, 79), (200, 79)], 0.3, 0.5); cv.line([(184, 81), (196, 81)], 0.3, 0.5)
    cv.ell(222, 80, 6, 4, 0.5)
    door(cv, 228, 32, 252, 80, v=0.42)
    return cv.image()

def orfeu():
    cv = Canvas(0)
    cv.rect(0, 0, W, H, 0.14)
    # janelas da cabine: noite, a base ao longe, brilho verde na borda
    for (x0, x1) in ((30, 82), (86, 140)):
        cv.poly([(x0, 16), (x1, 16), (x1 - 4, 56), (x0 + 4, 56)], 0.36)
        cv.poly([(x0 + 3, 19), (x1 - 3, 19), (x1 - 6, 53), (x0 + 6, 53)], 0.0)
    stars_band(cv, 20, 40, 18, 77)
    for x in (48, 56, 62):
        cv.rect(x, 46, x + 2, 48, 1.0); cv.light(x + 1, 47, 6, 0.3)
    cv.poly([(36, 50), (78, 48), (78, 53), (36, 53)], 0.06)
    cv.glow(122, 44, 14, 0.9, sx=1.8, sy=0.6)
    # painel de voo
    cv.poly([(10, 108), (146, 108), (140, 68), (18, 68)], 0.3)
    for i in range(4):
        screen(cv, 24 + i * 30, 72, 46 + i * 30, 88, on=0.6, seed=20 + i)
    for i in range(12):
        cv.rect(24 + i * 9, 94, 28 + i * 9, 98, 0.75 if i % 4 else 0.95)
    # monitor auxiliar com linhas chegando
    cv.rect(148, 38, 208, 82, 0.22)
    cv.rect(152, 42, 204, 78, 0.02)
    rnd = np.random.RandomState(2)
    sub = (rnd.rand(12, 52) * 0.4 + np.linspace(0.3, 0.1, 52)[None, :] * 0.6)
    cv.g[42:54, 152:204] = sub.astype(np.float32)
    cv.line([(152, 54), (204, 54)], 0.9, 0.6)
    # alavanca e assento
    cv.rect(220, 60, 250, 120, 0.22); cv.rect(224, 64, 246, 100, 0.3)
    cv.line([(8, 118), (40, 108)], 0.7, 2)
    cv.ell(8, 118, 4, 4, 0.8)
    return cv.image()

def passagem():
    cv = Canvas(0)
    cx, cy = 128, 82
    tex = fbm(83, 10, 4)
    # paredes: anéis irregulares (nervuras) que encolhem rumo ao fundo
    for k in range(26, 0, -1):
        t = k / 26.0
        rx, ry = 18 + 132 * t ** 1.5, 12 + 78 * t ** 1.5
        off = math.sin(k * 0.55) * 12 * t
        m = cv.m_ell(cx + off, cy + 4 * (1 - t), rx, ry)
        v = (0.04 + 0.30 * t) * (0.75 + 0.5 * tex)
        cv.put(m, v)
        if k % 2 == 0:
            inner = cv.m_ell(cx + off * 0.95, cy + 4 * (1 - t) + 1.2, rx - 3.0 * t - 0.4, ry - 2.0 * t - 0.4)
            cv.put(m * (1 - inner), v * 1.5)
    cv.ell(cx, cy + 4, 11, 7, 0.0)
    cv.glow(cx, cy + 4, 12, 1.0, sx=1.4, sy=1.0)
    cv.glow(cx, cy + 4, 70, 0.30, sx=1.7, sy=1.0)
    # abertura lá em cima, à direita (borda circular, como pálpebra)
    cv.ell(226, 22, 28, 13, 0.34); cv.ell(226, 24, 22, 9, 0.0)
    stars_band(cv, 18, 30, 5, 3)
    # marcas na poeira: dedos longos
    rnd = random.Random(14)
    for i in range(10):
        x, y = 90 + rnd.uniform(-20, 60), 108 + rnd.uniform(0, 12)
        for f in range(5):
            cv.line([(x, y), (x + (f - 2) * 1.8, y - 6 - abs(f - 2))], 0.02, 0.6)
    # o relógio de Kenji
    cv.ell(184, 114, 4, 2, 0.85); cv.ell(184, 114, 2.2, 1.2, 0.2)
    cv.light(184, 114, 10, 0.2)
    return cv.image()

# ---- imagens em varredura lenta
def luna3():
    """Cartão-postal: o lado oculto como chegou em 1959 (desenho, não cópia)."""
    cv = Canvas(0.04)
    cx, cy, r = 118, 70, 54
    d = np.sqrt((XX - cx) ** 2 + (YY - cy) ** 2) / r
    disk = np.clip((1 - d) * r, 0, 1)
    nx = (XX - cx) / r
    lam = np.clip(0.25 + 0.75 * (0.6 - nx * 0.5), 0, 1)
    tex = fbm(91, 12, 4)
    v = lam * (0.55 + 0.5 * (tex - 0.5))
    cv.g = cv.g * (1 - disk) + disk * np.clip(v, 0, 1)
    cv.ell(cx - 18, cy - 12, 10, 8, 0.22)   # mancha escura (um "mar")
    cv.ell(cx + 10, cy + 20, 6, 5, 0.25)
    cv.g = cv.g * (1 - (d > 1.0) * 0.6)
    stamp(cv, "1959", 200, 120, 0.8)
    return lowres(cv, 0.08, 11).image()

def sstv_tunnel(seed=1):
    cv = Canvas(0)
    for k in range(18, 0, -1):
        t = k / 18.0
        rx, ry = 16 + 120 * t ** 1.3, 12 + 66 * t ** 1.3
        off = math.sin(k * 0.8) * 14 * t
        v = 0.04 + 0.4 * t
        cv.ell(128 + off, 74, rx, ry, v)
        cv.ell(128 + off * 0.9, 75, rx - 4 * t - 0.5, ry - 3 * t - 0.5, v * 0.45)
    cv.ell(128, 74, 10, 7, 0.02)
    cv.light(128, 74, 16, 0.5)
    return cv

def sstv1():
    cv = sstv_tunnel()
    stamp(cv, "TRAJE 5  03:12", 6, 122, 0.9)
    return lowres(cv, 0.07, 21).image()

def sstv2():
    cv = Canvas(0.02)
    # câmara enorme: arcos de costelas ao longe, chão com formas pálidas
    for k in range(9):
        x = 20 + k * 28
        cv.line([(x, 120), (x + 8, 40), (x + 30, 18)], 0.32, 2.4)
    cv.poly([(0, 96), (256, 90), (256, 136), (0, 136)], 0.14)
    rnd = random.Random(31)
    for _ in range(40):
        x, y = rnd.uniform(10, 246), rnd.uniform(96, 130)
        cv.ell(x, y, rnd.uniform(3, 9), rnd.uniform(1.5, 4), rnd.uniform(0.45, 0.75))
    cv.light(140, 60, 120, 0.12)
    stamp(cv, "TRAJE 5  04:47", 6, 122, 0.9)
    return lowres(cv, 0.09, 22).image()

def sstv3():
    cv = Canvas(0.03)
    cv.poly([(0, 92), (256, 86), (256, 136), (0, 136)], 0.16)
    # cavidade ao fundo
    cv.ell(170, 62, 46, 30, 0.0)
    # amontoado pálido e disforme vindo da cavidade
    rnd = random.Random(41)
    for _ in range(26):
        x, y = 150 + rnd.uniform(-34, 30), 76 + rnd.uniform(-20, 26)
        cv.ell(x, y, rnd.uniform(5, 14), rnd.uniform(4, 10), rnd.uniform(0.5, 0.82))
    cv.poly([(130, 60), (150, 30), (170, 58)], 0.62)   # algo triangular no alto
    for _ in range(9):
        x, y = 150 + rnd.uniform(-20, 20), 70 + rnd.uniform(-10, 20)
        cv.ell(x, y, 1.6, 1.4, 0.95)
    stamp(cv, "TRAJE 5  05:03", 6, 122, 0.9)
    return lowres(cv, 0.11, 23).image()

def sstv4():
    """A quarta imagem, colorida (paleta PAL_SSTV). Desenho original a partir
    da descrição do conto "Linha por Linha"."""
    rgb = np.zeros((H, W, 3), np.float32)
    def put(m, col):
        nonlocal rgb
        c = np.array(col, np.float32)[None, None, :]
        rgb = rgb * (1 - m[..., None]) + c * m[..., None]
    cv = Canvas(0)
    # fundo da câmara
    put(np.ones((H, W), np.float32), (0.05, 0.03, 0.08))
    put(cv.m_poly([(0, 110), (256, 104), (256, 136), (0, 136)]), (0.12, 0.10, 0.10))
    # asas membranosas, atrás
    for sgn in (-1, 1):
        put(cv.m_poly([(128, 52), (128 + sgn * 30, 14), (128 + sgn * 70, 8), (128 + sgn * 92, 30),
                       (128 + sgn * 74, 40), (128 + sgn * 60, 58), (128 + sgn * 40, 54)]), (0.22, 0.08, 0.28))
        for k in range(3):
            put(cv.m_line([(128 + sgn * 26, 40), (128 + sgn * (50 + k * 18), 12 + k * 8)], 1.0), (0.4, 0.2, 0.45))
    # tonel de anéis arroxeados
    for i in range(7):
        y = 52 + i * 9
        w = 26 + 6 * math.sin(i * 1.3)
        put(cv.m_ell(128, y + 4, w, 6), (0.35, 0.10, 0.48) if i % 2 else (0.55, 0.25, 0.68))
        put(cv.m_ell(128 - w * 0.3, y + 2, w * 0.45, 2.2), (0.72, 0.45, 0.80))
    # pescoço curvo e cabeça triangular amarela, fenda vertical
    put(cv.m_line([(128, 54), (132, 44), (126, 34)], 5), (0.55, 0.45, 0.2))
    put(cv.m_poly([(100, 34), (112, 22), (122, 4), (134, 10), (156, 30), (148, 36), (124, 32)]), (0.62, 0.58, 0.22))
    put(cv.m_poly([(108, 31), (118, 20), (124, 9), (132, 13), (148, 29), (124, 29)]), (0.80, 0.78, 0.40))
    put(cv.m_line([(124, 13), (127, 20), (125, 30)], 1.2), (0.25, 0.10, 0.10))
    # três trombas com olhos rosados e mãos de raflésia
    rnd = random.Random(7)
    for (sx, sy, ex, ey) in ((106, 70, 44, 54), (150, 66, 214, 50), (118, 96, 70, 112)):
        pts = [(sx, sy), ((sx + ex) / 2 + rnd.uniform(-8, 8), (sy + ey) / 2 + rnd.uniform(-10, 10)), (ex, ey)]
        put(cv.m_line(pts, 6), (0.62, 0.40, 0.55))
        for _ in range(7):
            t = rnd.uniform(0.15, 0.9)
            px = sx + (ex - sx) * t + rnd.uniform(-3, 3); py = sy + (ey - sy) * t + rnd.uniform(-3, 3)
            put(cv.m_ell(px, py, 2.2, 1.8), (1.0, 0.6, 0.75))
            put(cv.m_ell(px, py, 0.9, 0.9), (0.15, 0.02, 0.05))
        for k in range(5):
            a = k * 2 * math.pi / 5
            put(cv.m_ell(ex + math.cos(a) * 6, ey + math.sin(a) * 6, 5, 4), (0.55, 0.12, 0.10))
        for k in range(6):
            put(cv.m_ell(ex + rnd.uniform(-8, 8), ey + rnd.uniform(-8, 8), 1.2, 1.0), (0.85, 0.75, 0.65))
        put(cv.m_ell(ex, ey, 3, 3), (0.2, 0.04, 0.04))
    # varredura lenta: metade da resolução e ruído; últimas linhas degradadas
    rnd2 = np.random.RandomState(9)
    small = rgb.reshape(H // 2, 2, W // 2, 2, 3).mean(axis=(1, 3))
    small = small + rnd2.randn(*small.shape) * 0.04
    for y in range(52, H // 2):
        small[y] = small[y] * 0.5 + rnd2.rand(W // 2, 3) * 0.25
    rgb = np.repeat(np.repeat(small, 2, 0), 2, 1)
    stamp(cv, "", 0, 0)
    # quantização colorida com pontilhado ordenado
    pal = np.array(PAL_SSTV, np.float32) / 7.0
    allowed = [0, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]
    p = pal[allowed]
    x = np.clip(rgb + (BT[..., None] - 0.5) * 0.16, 0, 1)
    dist = ((x[:, :, None, :] - p[None, None, :, :]) ** 2).sum(-1)
    idx = np.array(allowed)[dist.argmin(-1)]
    # marca da câmera
    im = Image.new("L", (W, H), 0)
    ImageDraw.Draw(im).text((6, 122), "TRAJE 5  05:51", font=ImageFont.load_default(), fill=255)
    idx = np.where(np.asarray(im) > 128, 15, idx)
    out = Image.fromarray(idx.astype(np.uint8), "P")
    out.putpalette(rgb_palette(PAL_SSTV))
    return out

def sstv_fim():
    """No caminho de casa: só as primeiras linhas chegam."""
    cv = sstv_tunnel(3)
    cv.g[:] = cv.g * 0.0 + 0.04
    rnd = np.random.RandomState(5)
    cv.g[8:30, :] = (rnd.rand(22, W) * 0.3 + 0.15).astype(np.float32)
    cv.put(cv.m_ell(128, 30, 40, 10) * (YY < 30), 0.55)
    return lowres(cv, 0.05, 30, lines=False).image()

SCENES = {
    "title": title, "pouso": pouso, "eclusa": eclusa, "hab": hab, "lab": lab,
    "mastro": mastro, "estufa": estufa, "planicie": planicie, "borda": borda,
    "fosso": fosso, "lk_int": lk_int, "lab_n": lab_n, "hab_n": hab_n,
    "deposito": deposito, "eclusa_n": eclusa_n, "fosso_n": fosso_n,
    "passagem": passagem, "orfeu": orfeu,
    "luna3": luna3, "verde_hab": verde_hab, "lab_verde": lab_verde,
    "sstv1": sstv1, "sstv2": sstv2, "sstv3": sstv3, "sstv4": sstv4, "sstv_fim": sstv_fim,
}
