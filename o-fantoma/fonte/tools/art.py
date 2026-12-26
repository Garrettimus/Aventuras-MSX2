# -*- coding: utf-8 -*-
"""Cenários de O FANTOMA. Tudo em cinza: são fotos instantâneas em preto e
branco transmitidas por telefoto. Nenhuma pessoa aparece; só lugares e
objetos. O fantoma é um objeto de calibração (borracha e osso, em fatias)."""
from art_lib import *

TELE = ["entrada", "caldeiras", "enfermaria", "corredor", "necroterio", "anatomia",
        "escada", "cobalto", "sala_fantoma", "fundo", "fantoma_perto", "ultima"]
SCENE_FX = {n: 1 for n in TELE}

def flash(cv, cx=128, cy=70, r=150, amt=0.35):
    """Luz de flash: centro claro, cantos escuros (vinheta)."""
    d = np.sqrt(((XX - cx) / 1.2) ** 2 + (YY - cy) ** 2) / r
    cv.g = np.clip(cv.g * (1.15 - d * 0.9) + amt * np.clip(1 - d, 0, 1) * 0.3, 0, 1).astype(np.float32)

def telefoto(cv, seed):
    """Aparência de telefoto: grão, linhas com ganho irregular, borda branca."""
    rnd = np.random.RandomState(seed)
    cv.g = np.clip(cv.g + rnd.randn(H, W).astype(np.float32) * 0.035, 0, 1)
    gain = 1 + rnd.randn(H).astype(np.float32) * 0.025
    cv.g = np.clip(cv.g * gain[:, None], 0, 1)
    for _ in range(3):
        y = rnd.randint(10, 126); cv.g[y] = np.clip(cv.g[y] * 0.7 + 0.15, 0, 1)
    cv.rect(0, 0, 4, H, 0.92); cv.rect(W - 4, 0, W, H, 0.92)
    return cv.image()

def room_box(cv, wall=0.35, floor=0.22, back=(60, 22, 196, 96)):
    """Sala em perspectiva simples: parede do fundo, laterais, piso, teto."""
    x0, y0, x1, y1 = back
    cv.rect(0, 0, W, H, 0.12)
    cv.poly([(0, 0), (x0, y0), (x0, y1), (0, H)], wall * 0.75)          # esquerda
    cv.poly([(W, 0), (x1, y0), (x1, y1), (W, H)], wall * 0.65)          # direita
    cv.poly([(0, H), (x0, y1), (x1, y1), (W, H)], floor)                # piso
    cv.poly([(0, 0), (x0, y0), (x1, y0), (W, 0)], wall * 0.5)           # teto
    cv.rect(x0, y0, x1, y1, wall)
    t = fbm(int(x0 * 7 + y1), 10, 4) - 0.5
    cv.g = np.clip(cv.g + t * 0.12, 0, 1).astype(np.float32)

def grime(cv, seed, n=40, v=0.08):
    """Manchas de umidade: escurecem de leve, sem virar borrões."""
    rnd = random.Random(seed)
    for _ in range(n // 2):
        x, y = rnd.uniform(0, W), rnd.uniform(0, H)
        cv.darken(cv.m_ell(x, y, rnd.uniform(2, 8), rnd.uniform(3, 14)), 0.25)

def iron_bed(cv, x, y, w=36, v=0.55):
    cv.rect(x, y, x + w, y + 4, v)
    cv.line([(x, y - 10), (x, y + 14)], v, 1.2); cv.line([(x + w, y - 6), (x + w, y + 14)], v, 1.2)
    cv.line([(x, y - 10), (x + 6, y - 10)], v, 1)
    cv.rect(x + 2, y - 2, x + w - 2, y, v * 0.7)

# ------------------------------------------------------------------ Ricardo (cenas normais)
def title():
    cv = Canvas(0)
    stars_band(cv, 0, 60, 40, 5)
    cv.ell(210, 26, 12, 12, 0.85)
    # morro e sanatório em silhueta
    cv.poly([(0, 110), (60, 74), (140, 60), (220, 70), (256, 84), (256, 136), (0, 136)], 0.1)
    for (x, w, h) in ((80, 40, 26), (126, 50, 30), (182, 36, 22)):
        cv.rect(x, 62 - h + 20, x + w, 82, 0.05)
        for k in range(4): cv.rect(x + 4 + k * (w // 4), 66 - h + 22, x + 7 + k * (w // 4), 70 - h + 22, 0.02)
    cv.rect(170, 30, 176, 62, 0.05)
    cv.put(cv.m_text("O FANTOMA", 14, 88, 24), 0.95)
    return cv.image()

def vila():
    cv = Canvas(0)
    sky(cv, 50, stars=12, seed=2)
    cv.light(128, 50, 200, 0.25, sy=0.4)
    # morro com o sanatório
    cv.poly([(140, 52), (190, 20), (256, 18), (256, 60)], 0.22)
    for x in (196, 214, 232):
        cv.rect(x, 22, x + 14, 36, 0.12)
    cv.rect(244, 12, 248, 30, 0.1)
    # chão de terra e casario
    cv.rect(0, 50, W, H, 0.45)
    cv.g = np.clip(cv.g + (fbm(12, 12, 4) - 0.5) * 0.18 * (YY > 50), 0, 1).astype(np.float32)
    cv.rect(0, 54, 62, 84, 0.6); cv.poly([(0, 54), (31, 42), (62, 54)], 0.4)
    cv.rect(14, 92, 56, 108, 0.7); cv.rect(16, 94, 54, 100, 0.35)            # tanque
    cv.rect(74, 60, 118, 92, 0.5)                                            # muro do cemitério
    for k in range(4): cv.rect(78 + k * 10, 48, 81 + k * 10, 60, 0.7); cv.rect(75 + k * 10, 51, 84 + k * 10, 53, 0.7)
    cv.rect(128, 56, 178, 100, 0.55); cv.poly([(124, 56), (153, 44), (182, 56)], 0.35)
    cv.rect(140, 74, 166, 100, 0.12); cv.light(153, 86, 20, 0.2)            # bar aceso
    # carro do jornal
    cv.ell(218, 116, 34, 4, 0.2)
    cv.poly([(186, 112), (190, 98), (204, 92), (232, 92), (246, 100), (250, 112)], 0.3)
    cv.rect(206, 95, 230, 101, 0.12)
    cv.ell(198, 114, 6, 6, 0.08); cv.ell(238, 114, 6, 6, 0.08)
    return cv.image()

def portao():
    cv = Canvas(0)
    room_box(cv, wall=0.4, floor=0.25, back=(40, 12, 216, 100))
    cv.light(60, 40, 90, 0.25)                                              # lampião
    cv.ell(60, 40, 4, 6, 1.0)
    cv.rect(16, 96, 100, 100, 0.5)                                          # mesa
    cv.rect(24, 64, 86, 96, 0.3); cv.ell(40, 80, 12, 12, 0.55); cv.ell(40, 80, 9, 9, 0.2)
    cv.rect(58, 70, 82, 76, 0.7)                                            # receptor
    cv.rect(102, 18, 154, 48, 0.75); cv.line([(108, 30), (148, 30)], 0.3, 1)
    for x in (110, 124, 138): cv.rect(x, 22, x + 10, 28, 0.4)              # planta
    cv.rect(172, 18, 238, 58, 0.15); stars_band(cv, 20, 40, 6, 8)
    cv.rect(190, 34, 230, 50, 0.08)                                         # sanatório na janela
    cv.rect(198, 66, 250, 118, 0.08); cv.line([(224, 66), (224, 118)], 0.4, 1)   # portão
    for x in range(200, 250, 6): cv.line([(x, 66), (x, 118)], 0.35, 0.6)
    for (x, y) in ((22, 112), (36, 114), (2, 108)): cv.rect(x, y - 10, x + 14, y, 0.5)   # caixas
    return cv.image()

# ------------------------------------------------------------------ fotos de Eliot
def entrada():
    cv = Canvas(0); room_box(cv, wall=0.42, floor=0.3)
    cv.rect(30, 72, 120, 100, 0.5); cv.rect(30, 70, 120, 74, 0.7)
    cv.rect(60, 64, 84, 70, 0.8)                                   # livro
    cv.rect(146, 30, 186, 96, 0.05)                                # corredor
    cv.rect(206, 40, 244, 104, 0.3); cv.rect(208, 42, 242, 50, 0.5)
    grime(cv, 1); flash(cv)
    return telefoto(cv, 1)

def caldeiras():
    cv = Canvas(0); room_box(cv, wall=0.3, floor=0.2, back=(50, 10, 200, 96))
    cv.rect(20, 40, 116, 110, 0.4); cv.ell(68, 40, 48, 10, 0.5)
    cv.ell(68, 76, 14, 14, 0.15); cv.ell(68, 76, 10, 10, 0.05)
    for y in (100, 108):
        cv.line([(116, y), (256, y + 6)], 0.55, 4)
    cv.rect(160, 0, 182, 60, 0.35); cv.ell(171, 10, 8, 4, 0.0)
    cv.rect(212, 42, 246, 104, 0.28)
    grime(cv, 2, 60); flash(cv, 90, 60)
    return telefoto(cv, 2)

def enfermaria():
    cv = Canvas(0); room_box(cv, wall=0.45, floor=0.3, back=(40, 20, 216, 86))
    for k in range(6):
        cv.rect(30 + k * 26, 22, 44 + k * 26, 48, 0.12)
        for x in range(31 + k * 26, 44 + k * 26, 4): cv.line([(x, 22), (x, 48)], 0.5, 0.6)
    for row, y in enumerate((90, 102, 116)):
        for k in range(5):
            iron_bed(cv, 8 + k * 30 + row * 4, y, 26, 0.6 - row * 0.05)
    cv.rect(172, 42, 202, 104, 0.3); cv.rect(216, 38, 252, 106, 0.05)
    grime(cv, 3); flash(cv)
    return telefoto(cv, 3)

def corredor():
    cv = Canvas(0)
    room_box(cv, wall=0.38, floor=0.25, back=(104, 40, 152, 80))
    for k in range(4):
        x0 = 4 + k * 24; cv.poly([(x0, 30 + k * 5), (x0 + 16, 32 + k * 5), (x0 + 16, 112 - k * 6), (x0, 116 - k * 6)], 0.24)
        cv.rect(x0 + 5, 46 + k * 5, x0 + 11, 52 + k * 5, 0.05)
    cv.rect(142, 14, 178, 38, 0.1)
    for x in range(144, 178, 5): cv.line([(x, 14), (x, 38)], 0.4, 0.6)
    cv.poly([(190, 40), (250, 60), (250, 72), (190, 52)], 0.55)            # mancha clara
    grime(cv, 4); flash(cv, 128, 70, 120)
    return telefoto(cv, 4)

def necroterio():
    cv = Canvas(0); room_box(cv, wall=0.5, floor=0.35)
    for r in range(3):
        for c in range(3):
            x, y = 12 + c * 32, 34 + r * 24
            cv.rect(x, y, x + 28, y + 20, 0.62); cv.rect(x + 10, y + 8, x + 18, y + 11, 0.3)
    cv.rect(118, 78, 194, 98, 0.7); cv.rect(122, 98, 130, 116, 0.5); cv.rect(182, 98, 190, 116, 0.5)
    cv.ell(156, 88, 4, 2, 0.1)
    for k in range(6):
        cv.line([(134 + k * 9, 24), (134 + k * 9, 34)], 0.6, 0.6); cv.rect(131 + k * 9, 34, 137 + k * 9, 44, 0.85)
    cv.rect(214, 38, 250, 104, 0.3)
    grime(cv, 5, 30); flash(cv)
    return telefoto(cv, 5)

def anatomia():
    cv = Canvas(0); room_box(cv, wall=0.46, floor=0.3)
    for k in range(4):
        x = 24 + k * 40; cv.rect(x, 80, x + 32, 88, 0.72); cv.rect(x + 14, 88, x + 18, 108, 0.5)
    cv.rect(10, 20, 92, 64, 0.3)
    for r in range(3):
        for c in range(6):
            cv.rect(14 + c * 13, 24 + r * 13, 22 + c * 13, 34 + r * 13, 0.55 + (c % 3) * 0.08)
    cv.rect(112, 22, 158, 52, 0.7); cv.rect(118, 28, 150, 40, 0.9)
    cv.rect(204, 40, 246, 108, 0.04)
    for k in range(6): cv.rect(206, 50 + k * 9, 246, 53 + k * 9, 0.25 - k * 0.03)
    grime(cv, 6); flash(cv)
    return telefoto(cv, 6)

def escada():
    cv = Canvas(0)
    cv.rect(0, 0, W, H, 0.1)
    for k in range(9):
        y = 30 + k * 10; w = 60 + k * 14
        cv.rect(128 - w / 2, y, 128 + w / 2, y + 10, 0.55 - k * 0.04)
        cv.rect(128 - w / 2, y, 128 + w / 2, y + 2, 0.7 - k * 0.04)
    cv.rect(20, 24, 60, 54, 0.85); cv.poly([(40, 30), (50, 46), (30, 46)], 0.1)
    cv.rect(182, 30, 240, 106, 0.42); cv.rect(184, 32, 238, 104, 0.5)
    grime(cv, 7, 30); flash(cv, 128, 60, 110)
    return telefoto(cv, 7)

def cobalto():
    cv = Canvas(0); room_box(cv, wall=0.48, floor=0.32, back=(30, 10, 226, 92))
    cv.line([(105, 0), (105, 14)], 0.4, 6)
    cv.poly([(64, 14), (146, 14), (138, 54), (72, 54)], 0.62)
    cv.ell(105, 54, 22, 6, 0.4); cv.ell(105, 54, 10, 3, 0.02)                 # fonte: vazio
    cv.rect(52, 76, 168, 86, 0.75); cv.rect(60, 86, 66, 108, 0.5); cv.rect(154, 86, 160, 108, 0.5)
    for x in (80, 120): cv.line([(x, 76), (x, 86)], 0.3, 1.5)
    cv.rect(10, 30, 46, 80, 0.4); cv.ell(28, 46, 8, 8, 0.8); cv.ell(28, 46, 6, 6, 0.2)
    cv.rect(204, 38, 250, 104, 0.15)
    grime(cv, 8, 30); flash(cv)
    return telefoto(cv, 8)

def phantom(cv, x0, y0, length, scale=1.0, slices=34):
    """O fantoma deitado: cabeça à esquerda, tronco em fatias, sem braços."""
    sl = length / slices
    for k in range(slices):
        x = x0 + k * sl
        t = k / slices
        h = (14 if t < 0.12 else 20 if t < 0.55 else 17) * scale
        v = 0.55 + 0.12 * ((k % 2) * 2 - 1) * 0.5
        cv.rect(x, y0 - h, x + sl - 0.6, y0 + h * 0.3, v)
        cv.line([(x + sl - 0.5, y0 - h), (x + sl - 0.5, y0 + h * 0.3)], 0.2, 0.5)
        for j in range(2):
            cv.ell(x + sl / 2, y0 - h * (0.3 + j * 0.35), 0.8 * scale, 0.8 * scale, 0.95)
    cv.ell(x0 + length * 0.05, y0 - 10 * scale, 9 * scale, 8 * scale, 0.6)

def sala_fantoma():
    cv = Canvas(0); room_box(cv, wall=0.36, floor=0.24)
    cv.rect(40, 80, 210, 90, 0.55); cv.rect(48, 90, 54, 112, 0.4); cv.rect(196, 90, 202, 112, 0.4)
    phantom(cv, 52, 80, 146, 1.0)
    cv.rect(198, 86, 228, 94, 0.8)
    cv.rect(222, 20, 252, 98, 0.02); cv.rect(220, 20, 224, 98, 0.35)
    grime(cv, 9, 30); flash(cv, 120, 70, 120)
    return telefoto(cv, 9)

def fantoma_perto():
    cv = Canvas(0.08)
    cv.rect(0, 90, W, H, 0.4)
    phantom(cv, 8, 96, 240, 2.6, slices=17)
    flash(cv, 128, 80, 130)
    return telefoto(cv, 10)

def fundo():
    cv = Canvas(0); room_box(cv, wall=0.26, floor=0.18, back=(60, 22, 190, 90))
    cv.rect(40, 76, 200, 86, 0.5); cv.rect(46, 86, 52, 108, 0.35); cv.rect(188, 86, 194, 108, 0.35)
    cv.poly([(80, 110), (180, 108), (250, 60), (240, 56), (170, 100), (82, 104)], 0.3)
    cv.rect(190, 10, 256, 80, 0.0)
    grime(cv, 11, 30); flash(cv, 100, 80, 100)
    return telefoto(cv, 11)

def ultima():
    cv = Canvas(0.06)
    cv.rect(10, 70, 246, 86, 0.6)
    for k in range(33):
        cv.rect(16 + k * 7, 72, 21 + k * 7, 80, 0.4)
    cv.rect(16 + 33 * 7, 72, 21 + 33 * 7, 80, 0.85)       # a 34ª marca
    flash(cv, 128, 78, 110)
    return telefoto(cv, 12)

SCENES = {
    "title": title, "vila": vila, "portao": portao,
    "entrada": entrada, "caldeiras": caldeiras, "enfermaria": enfermaria,
    "corredor": corredor, "necroterio": necroterio, "anatomia": anatomia,
    "escada": escada, "cobalto": cobalto, "sala_fantoma": sala_fantoma,
    "fundo": fundo, "fantoma_perto": fantoma_perto, "ultima": ultima,
}
