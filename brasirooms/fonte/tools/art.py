# -*- coding: utf-8 -*-
"""Cenários de BRASIROOMS. O mundo de 1986 é cinza; os Backrooms são amarelos
(SCENE_FX 3 troca a paleta). Nenhuma pessoa aparece: só lugares e objetos.
As fitas VHS reaproveitam os mesmos desenhos com a paleta da fita."""
from art_lib import *
import random

YELLOW = ["title", "poco", "nivel0", "oshkosh", "castelinho", "guarita"]
SCENE_FX = {n: 3 for n in YELLOW}
# paleta "amarela": os cinzas viram amarelo-mostarda; cores da interface ficam
PAL_SSTV = list(PALETTE)
for idx, rgb in zip(GRAY, [(0, 0, 0), (1, 1, 0), (2, 2, 0), (3, 3, 1), (4, 4, 1), (5, 5, 2), (6, 6, 3), (7, 7, 5)]):
    if idx not in (2, 15): PAL_SSTV[idx] = rgb

def room_box(cv, wall=0.35, floor=0.22, back=(60, 22, 196, 96)):
    x0, y0, x1, y1 = back
    cv.rect(0, 0, W, H, 0.12)
    cv.poly([(0, 0), (x0, y0), (x0, y1), (0, H)], wall * 0.75)
    cv.poly([(W, 0), (x1, y0), (x1, y1), (W, H)], wall * 0.65)
    cv.poly([(0, H), (x0, y1), (x1, y1), (W, H)], floor)
    cv.poly([(0, 0), (x0, y0), (x1, y0), (W, 0)], wall * 0.5)
    cv.rect(x0, y0, x1, y1, wall)
    t = fbm(int(x0 * 7 + y1), 10, 4) - 0.5
    cv.g = np.clip(cv.g + t * 0.12, 0, 1).astype(np.float32)

def grime(cv, seed, n=40):
    rnd = random.Random(seed)
    for _ in range(n // 2):
        x, y = rnd.uniform(0, W), rnd.uniform(0, H)
        cv.darken(cv.m_ell(x, y, rnd.uniform(2, 8), rnd.uniform(3, 14)), 0.25)

def tex(cv, seed, amt=0.08, sc=6):
    cv.g = np.clip(cv.g + (fbm(seed, sc, 3) - 0.5) * amt, 0, 1).astype(np.float32)

def glow_line(cv, pts, r, amt, sx=1.0, sy=1.0, n=8):
    """Brilho amarelo ao longo de uma linha (camada de luz da paleta)."""
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        for t in np.linspace(0, 1, n):
            cv.glow(x0 + (x1 - x0) * t, y0 + (y1 - y0) * t, r, amt, sx=sx, sy=sy)

def chevrons(cv, x0, y0, x1, y1, v, dv=0.07, step=8):
    """Papel de parede com faixas verticais em zigue-zague."""
    for x in range(int(x0), int(x1), step):
        for y in range(int(y0), int(y1), 6):
            cv.line([(x + 1, y + 4), (x + step // 2, y + 1), (x + step - 1, y + 4)], v - dv, 0.6)
        cv.line([(x, y0), (x, y1)], v + dv * 0.5, 0.5)

def copan_waves(cv, x0, y0, x1, y1, v=0.55):
    """Os brises horizontais ondulados da fachada do Copan, vistos de fora, à noite."""
    for k, y in enumerate(range(int(y0), int(y1), 5)):
        pts = [(x, y + 2.5 * np.sin((x - x0) / 30.0 + k * 0.05)) for x in range(int(x0), int(x1) + 1, 4)]
        cv.line(pts, v, 1.2)
        if k % 3 == 1:
            for x in range(int(x0) + 6, int(x1), 17): cv.rect(x, y + 1, x + 3, y + 3, 0.85)

# ------------------------------------------------------------------ o mundo de 1986 (cinza)
def portaria_base(cv):
    cv.rect(0, 0, W, H, 0.3)
    cv.rect(0, 100, W, H, 0.34)
    for x in range(-40, W + 40, 20): cv.line([(128 + (x - 128) * 0.4, 100), (x, H)], 0.28, 0.6)
    for y in (106, 114, 124): cv.line([(0, y), (W, y)], 0.28, 0.6)
    cv.rect(0, 8, W, 16, 0.4)                                        # forro
    cv.rect(84, 20, 172, 100, 0.08)                                  # porta de vidro: a rua à noite
    copan_waves(cv, 88, 26, 168, 70, 0.32)
    cv.rect(84, 70, 172, 100, 0.12); cv.line([(128, 20), (128, 100)], 0.5, 1.5)
    cv.rect(84, 20, 172, 22, 0.55); cv.rect(82, 20, 84, 100, 0.55); cv.rect(172, 20, 174, 100, 0.55)
    cv.rect(10, 62, 76, 104, 0.45); cv.rect(10, 58, 80, 63, 0.62)    # balcão da guarita
    cv.rect(16, 52, 40, 58, 0.75); cv.line([(18, 54), (38, 54)], 0.4, 0.6)   # livro de ocorrências
    cv.rect(46, 42, 72, 58, 0.2); cv.rect(49, 45, 69, 55, 0.5)       # TVzinha
    cv.rect(58, 36, 60, 42, 0.5)
    cv.rect(190, 26, 244, 100, 0.52); cv.line([(217, 26), (217, 100)], 0.35, 1.2)   # elevador
    cv.rect(206, 16, 228, 22, 0.15); cv.rect(209, 17, 213, 21, 0.9)
    cv.ell(32, 18, 30, 3, 0.95); cv.light(32, 22, 60, 0.15)          # luminária
    tex(cv, 41)

def portaria():
    cv = Canvas(0); portaria_base(cv); return cv.image()

def guarita():
    cv = Canvas(0); portaria_base(cv)
    cv.rect(84, 20, 172, 100, 0.62); chevrons(cv, 86, 22, 170, 98, 0.62)    # lá fora: papel de parede
    cv.light(128, 60, 120, 0.12)
    return cv.image()

def subsolo():
    cv = Canvas(0)
    room_box(cv, wall=0.36, floor=0.2, back=(50, 20, 150, 96))
    for y in (26, 34): cv.line([(0, y + 6), (50, y), (150, y), (W, y - 8)], 0.55, 2.2)        # canos
    cv.rect(58, 40, 92, 82, 0.5); cv.rect(62, 44, 88, 78, 0.35)          # quadro de força
    for k in range(4): cv.rect(65 + k * 6, 50, 68 + k * 6, 58, 0.75)
    cv.rect(100, 56, 140, 96, 0.3)                                       # caixa de ferramentas
    cv.rect(102, 50, 138, 56, 0.45); cv.line([(108, 52), (134, 44)], 0.7, 1.5)   # pé de cabra
    # a parede úmida, à direita
    cv.darken(cv.m_poly([(170, 30), (230, 24), (232, 120), (172, 104)]), 0.55)
    # a fresta, com a luz amarela vazando (terra, ocre sombra, ocre claro)
    crack = [(196, 34), (199, 60), (195, 82), (198, 108)]
    for (x0, y0), (x1, y1) in zip(crack, crack[1:]):
        for t in np.linspace(0, 1, 8):
            cv.glow(x0 + (x1 - x0) * t, y0 + (y1 - y0) * t, 18, 0.7, sx=0.6)
    cv.light(197, 70, 40, 0.10, sx=0.5)
    cv.gr = np.maximum(cv.gr, np.clip(cv.m_line(crack, 2.2) * 1.2, 0, 1))
    cv.ell(110, 118, 12, 3, 0.1)                                         # ralo
    grime(cv, 7, 60); tex(cv, 42)
    cv.glow(110, 117, 14, 0.42, sy=0.3)                                  # do ralo, um brilho fraco
    for k in range(3): cv.line([(104 + k * 6, 117), (104 + k * 6, 119)], 0.05, 1)
    return cv.image()

def apto():
    cv = Canvas(0)
    room_box(cv, wall=0.5, floor=0.3, back=(40, 14, 216, 100))
    cv.rect(140, 20, 212, 70, 0.06)                                      # janela: a cidade
    for (x, w, h) in ((142, 10, 22), (154, 8, 34), (164, 14, 26), (180, 10, 42), (192, 16, 20)):
        cv.rect(x, 70 - h, x + w, 70, 0.16)
        for yy in range(72 - h, 68, 5):
            if (x + yy) % 3: cv.rect(x + 2, yy, x + 4, yy + 2, 0.7)
    cv.line([(176, 20), (176, 70)], 0.5, 1.5); cv.rect(138, 18, 214, 20, 0.6)
    cv.rect(46, 18, 100, 96, 0.36)                                       # estante
    for y in (30, 44, 58, 72, 86):
        cv.rect(46, y, 100, y + 2, 0.55)
        x = 48
        rnd = random.Random(y)
        while x < 96:
            w = rnd.randint(2, 5); cv.rect(x, y - 11, x + w, y, rnd.choice([0.2, 0.62, 0.45, 0.75])); x += w + 1
    cv.rect(110, 62, 168, 100, 0.25)                                     # rack
    cv.rect(116, 40, 160, 66, 0.1); cv.rect(120, 43, 156, 62, 0.42)      # TV
    cv.rect(116, 70, 162, 78, 0.6); cv.rect(122, 72, 140, 74, 0.15)      # videocassete
    cv.rect(146, 72, 150, 76, 0.95)
    cv.rect(176, 92, 252, 120, 0.45); cv.rect(180, 84, 248, 92, 0.6)     # mesa com a planta
    cv.rect(186, 86, 236, 90, 0.9)
    tex(cv, 43)
    return cv.image()

def logo(cv, cx, cy, r, v=0.9, bg=0.1):
    """Logotipo da Atalaia Sondagens (fictícia): a boca de um poço vista de cima,
    com o prumo descendo pelo meio."""
    cv.ell(cx, cy, r, r, v); cv.ell(cx, cy, r * 0.78, r * 0.78, bg)
    cv.ell(cx, cy, r * 0.56, r * 0.56, v); cv.ell(cx, cy, r * 0.38, r * 0.38, bg)
    cv.rect(cx - r * 0.07, cy - r * 1.25, cx + r * 0.07, cy + r * 0.2, v)
    cv.poly([(cx - r * 0.2, cy + r * 0.1), (cx + r * 0.2, cy + r * 0.1), (cx, cy + r * 0.38)], v)

def sala():
    cv = Canvas(0)
    room_box(cv, wall=0.32, floor=0.24, back=(56, 16, 200, 94))
    cv.light(128, 12, 130, 0.12, sy=0.6); cv.rect(96, 9, 160, 12, 0.95)  # fluorescente
    cv.rect(70, 24, 186, 90, 0.18)                                       # estante de aço
    for y in (42, 62, 88): cv.rect(68, y, 188, y + 2, 0.5)
    cv.rect(68, 22, 71, 92, 0.5); cv.rect(185, 22, 188, 92, 0.5)
    cv.rect(110, 46, 146, 62, 0.55); cv.ell(120, 53, 5, 5, 0.25); cv.ell(136, 53, 5, 5, 0.25)   # gravador de rolo
    for k in range(3): cv.ell(84, 38 - k * 3, 10, 2.5, 0.5 - k * 0.05)   # latas de filme
    cv.rect(150, 30, 178, 42, 0.42)
    cv.rect(80, 70, 104, 88, 0.42); cv.rect(150, 70, 176, 88, 0.42)      # caixas de arquivo
    cv.rect(112, 76, 144, 88, 0.3)                                       # videocassete
    # a caixa de fitas, no chão
    cv.poly([(100, 104), (156, 104), (162, 124), (94, 124)], 0.7)
    cv.poly([(100, 104), (110, 98), (148, 98), (156, 104)], 0.25)
    for k in range(5): cv.rect(106 + k * 9, 99, 113 + k * 9, 103, 0.85)
    cv.rect(206, 30, 238, 100, 0.4); cv.rect(206, 30, 238, 32, 0.6)      # porta de chapa, lacrada
    cv.rect(212, 60, 232, 66, 0.75)
    cv.rect(30, 116, 44, 124, 0.8); logo(cv, 37, 120, 2.6, 0.2, 0.8)     # um crachá no chão
    grime(cv, 9, 30); tex(cv, 44)
    # o vazamento: a lâmpada sem fio, a caixa amarela e a luz pelas soldas da porta
    glow_line(cv, [(96, 10.5), (160, 10.5)], 16, 0.75, sy=0.45)
    cv.gr = np.maximum(cv.gr, cv.m_rect(96, 9, 160, 12))
    box = cv.m_poly([(100, 104), (156, 104), (162, 124), (94, 124)])
    cv.gr = np.maximum(cv.gr, box * 0.62); cv.put(box, 0.0, keep_green=True)
    flap = cv.m_poly([(100, 104), (110, 98), (148, 98), (156, 104)])
    cv.gr = np.maximum(cv.gr * (1 - flap), flap * 0.3); cv.put(flap, 0.0, keep_green=True)
    for k in range(5):
        m = cv.m_rect(106 + k * 9, 99, 113 + k * 9, 103); cv.gr *= (1 - m); cv.put(m, 0.85)
    cv.line([(100, 114), (156, 114)], 0.0, 0.6)
    edge = [(205, 30), (205, 100), (239, 100), (239, 30), (205, 30)]
    glow_line(cv, edge, 7, 0.55, n=10)
    cv.gr = np.maximum(cv.gr, cv.m_line(edge, 1.0) * 0.9)
    return cv.image()

def cracha():
    cv = Canvas(0)
    cv.rect(0, 0, W, H, 0.18); tex(cv, 45, 0.12)
    cv.rect(70, 14, 186, 124, 0.86); cv.rect(70, 14, 186, 40, 0.2)       # crachá
    logo(cv, 92, 27, 9, 0.9, 0.2)
    cv.put(cv.m_text("ATALAIA", 108, 18, 12), 0.95)
    cv.put(cv.m_text("SONDAGENS S.A.", 108, 31, 7), 0.8)
    cv.rect(84, 50, 128, 100, 0.6); cv.ell(106, 70, 11, 13, 0.45)        # foto apagada pela umidade
    cv.put(cv.m_text("NIVEL 2", 136, 54, 7), 0.25)
    cv.put(cv.m_text("PROJ. 2-T", 136, 66, 7), 0.25)
    cv.put(cv.m_text("I. BECK", 136, 80, 9), 0.15)
    cv.rect(84, 108, 172, 114, 0.3)
    grime(cv, 11, 16)
    return cv.image()

def jornal():
    cv = Canvas(0)
    cv.rect(0, 0, W, H, 0.3); tex(cv, 46, 0.1)
    cv.poly([(40, 12), (220, 8), (226, 128), (34, 126)], 0.82)
    cv.rect(52, 22, 210, 26, 0.3)                                        # sem logotipo: só a dobra
    cv.put(cv.m_text("POÇO NA SERRA", 52, 30, 11), 0.12)
    cv.put(cv.m_text("DO CACHIMBO", 52, 43, 11), 0.12)
    cv.put(cv.m_text("seria para teste atômico", 52, 57, 7), 0.3)
    for y in range(70, 120, 5):
        cv.rect(52, y, 128, y + 2, 0.55); cv.rect(136, y, 212, y + 2, 0.55)
    cv.rect(136, 68, 212, 98, 0.4); cv.ell(174, 83, 13, 13, 0.15); cv.ell(174, 83, 9, 9, 0.05)
    return cv.image()

# ------------------------------------------------------------------ os Backrooms (amarelo)
def title():
    cv = Canvas(0)
    corridor(cv, doors=((-1, 0.35, 0), (1, 0.6, 0)))
    cv.darken(cv.m_rect(0, 82, W, 128), 0.55)
    cv.put(cv.m_text("BRASIROOMS", 10, 84, 30), 0.97)
    return cv.image()

def poco():
    """O poço visto de cima: anéis de concreto, marcas de forma, alças de ferro em U
    descendo pela parede e, no fundo, a luz amarela."""
    cv = Canvas(0)
    cv.rect(0, 0, W, H, 0.14)
    rings = [118 * (0.83 ** k) for k in range(14)]
    for k, r in enumerate(rings):
        v = 0.55 - 0.036 * k
        cv.ell(128, 68, r, r * 0.56, v)
        cv.ell(128, 69, r * 0.985, r * 0.55, v - 0.06)           # junta entre anéis
        cv.ell(128, 69.5, r * 0.97, r * 0.545, v - 0.01)
    cv.light(128, 68, 34, 1.1, sy=0.6)
    tex(cv, 47, 0.07, 3)
    # degraus: alças em U presas na parede da direita. Vistas de cima, a barra fica
    # na vertical (ao longo da parede) e as pernas vão até o concreto.
    for k in range(10):
        r = rings[k] * 0.985
        s_ = 0.83 ** k
        wx = 128 + r                                              # ponto da parede
        L = 13 * s_; d = 7 * s_
        bx = wx - d
        y0, y1 = 68 - L, 68 + L
        lw = max(0.7, 2.4 * s_)
        cv.line([(wx, y0), (bx, y0), (bx, y1), (wx, y1)], 0.92 - 0.045 * k, lw)
        cv.line([(bx - lw, y0 + 1), (bx - lw, y1 + 1)], 0.08, max(0.5, 1.2 * s_))   # sombra
    return cv.image()

def nivel0():
    cv = Canvas(0); corridor(cv, doors=((-1, 0.25, 0), (1, 0.45, 0), (-1, 0.62, 0))); return cv.image()

def oshkosh():
    """Planta aberta: carpete, divisórias com papel de parede, luminárias ao longe.
    Composição própria, em perspectiva de quina."""
    cv = Canvas(0)
    cv.rect(0, 0, W, H, 0.55)
    cv.poly([(0, 70), (256, 58), (256, 136), (0, 136)], 0.42); tex(cv, 48, 0.1, 4)     # carpete
    cv.poly([(0, 0), (256, 0), (256, 30), (0, 40)], 0.7)                               # forro
    for k in range(6):
        x = 60 + k * 32; y = 34 - k * 1.4; w = 22 - k * 2
        cv.rect(x, y, x + w, y + 2, 0.98)
    for (x0, x1, y0, y1, v) in ((20, 100, 40, 76, 0.62), (130, 200, 38, 66, 0.58), (206, 256, 36, 62, 0.6)):
        cv.rect(x0, y0, x1, y1, v); chevrons(cv, x0, y0, x1, y1, v, 0.05, 7)
        cv.rect(x0, y1 - 3, x1, y1, v - 0.08)
    cv.poly([(100, 40), (112, 44), (112, 82), (100, 76)], 0.5)                          # quina da divisória
    cv.rect(232, 54, 236, 58, 0.85)                                                     # uma tomada
    tex(cv, 49, 0.05)
    return cv.image()

def castelinho():
    """A escada de mármore e o vitral do Castelinho, tomados pelo papel de parede."""
    cv = Canvas(0)
    cv.rect(0, 0, W, H, 0.6); chevrons(cv, 0, 0, W, 136, 0.6, 0.05, 9)
    cv.poly([(150, 14), (196, 14), (196, 60), (150, 60)], 0.2)                          # vitral ogival
    cv.ell(173, 16, 23, 14, 0.2)
    for x in (161, 173, 185): cv.line([(x, 6), (x, 60)], 0.75, 1.0)
    for y in (26, 40, 52): cv.line([(150, y), (196, y)], 0.75, 1.0)
    cv.ell(173, 30, 6, 6, 0.9)
    for k in range(9):                                                                  # degraus
        y = 128 - k * 9; x0 = 20 + k * 10; x1 = 140 + k * 6
        cv.rect(x0, y - 9, x1, y, 0.82 - (k % 2) * 0.06)
        cv.line([(x0, y - 9), (x1, y - 9)], 0.92, 0.8)
    cv.line([(18, 128), (104, 46), (190, 46)], 0.35, 2.2)                               # corrimão
    for k in range(10): cv.line([(22 + k * 9, 124 - k * 8.4), (22 + k * 9, 112 - k * 8.4)], 0.4, 1)
    tex(cv, 50, 0.06)
    return cv.image()

# ================================================================== TANGO (protótipo): fitas VHS
VP = (128, 64)

def _persp(cv, d0, d1, vp=VP):
    """Corredor de um ponto de fuga entre as profundidades d0 (perto) e d1 (longe)."""
    pass

def corridor(cv, near=1.0, far=0.18, doors=(), lights=True, dim=0.0):
    vx, vy = VP
    def frame(s):      # retângulo da seção a escala s (1 = boca da tela)
        return (vx - 150 * s, vy - 70 * s, vx + 150 * s, vy + 80 * s)
    X0, Y0, X1, Y1 = frame(near); x0, y0, x1, y1 = frame(far)
    cv.rect(0, 0, W, H, 0.5)
    cv.poly([(X0, Y0), (x0, y0), (x0, y1), (X0, Y1)], 0.60)       # parede esquerda
    cv.poly([(X1, Y0), (x1, y0), (x1, y1), (X1, Y1)], 0.55)       # parede direita
    cv.poly([(X0, Y1), (x0, y1), (x1, y1), (X1, Y1)], 0.40)       # carpete
    cv.poly([(X0, Y0), (x0, y0), (x1, y0), (X1, Y0)], 0.70)       # teto
    # listras do papel de parede, convergindo
    for k in range(-14, 15):
        t = k / 14.0
        for (sx, v) in ((-1, 0.54), (1, 0.49)):
            pass
    for i in range(1, 16):
        s = near * (far / near) ** (i / 16.0)
        a, b, c, d = frame(s)
        cv.line([(a, b), (a, d)], 0.52, 0.6); cv.line([(c, b), (c, d)], 0.47, 0.6)
    # placas do teto e luminárias
    for i in range(0, 9):
        s0 = near * (far / near) ** (i / 9.0); s1 = near * (far / near) ** ((i + 0.45) / 9.0)
        a0, b0, c0, _ = frame(s0); a1, b1, c1, _ = frame(s1)
        cv.line([(a0, b0), (c0, b0)], 0.6, 0.6)
        if lights and i % 2 == 1:
            w0 = (c0 - a0) * 0.22; w1 = (c1 - a1) * 0.22
            on = 0.97 if not (dim and i >= 5) else 0.35
            cv.poly([(vx - w0, b0 + 2 * s0), (vx + w0, b0 + 2 * s0), (vx + w1, b1 + 2 * s1), (vx - w1, b1 + 2 * s1)], on)
    for (side, depth, open_) in doors:
        s0 = near * (far / near) ** depth; s1 = near * (far / near) ** (depth + 0.07)
        a0, b0, c0, d0 = frame(s0); a1, b1, c1, d1 = frame(s1)
        if side < 0:
            cv.poly([(a0, b0 + (d0 - b0) * 0.25), (a1, b1 + (d1 - b1) * 0.25), (a1, d1), (a0, d0)], 0.06)
        else:
            cv.poly([(c0, b0 + (d0 - b0) * 0.25), (c1, b1 + (d1 - b1) * 0.25), (c1, d1), (c0, d0)], 0.06)
    cv.rect(x0, y0, x1, y1, 0.08 + 0.1 * (1 - dim))                 # fundo: escuro
    t = fbm(77, 6, 3) - 0.5
    cv.g = np.clip(cv.g + t * 0.06, 0, 1).astype(np.float32)
    if dim:
        d = np.clip((np.abs(XX - vx) + np.abs(YY - vy)) / 140.0, 0, 1)
        cv.g = (cv.g * (0.45 + 0.55 * d)).astype(np.float32)

def wall_door(cv, open_=False, dim=0.0):
    """Parede de frente com uma porta; teto baixo com luminária."""
    cv.rect(0, 0, W, H, 0.6)
    cv.rect(0, 0, W, 26, 0.70); cv.line([(0, 26), (W, 26)], 0.5, 1.0)
    for x in range(0, W, 9): cv.line([(x, 26), (x, 112)], 0.55, 0.7)
    cv.rect(0, 112, W, H, 0.40); cv.line([(0, 112), (W, 112)], 0.3, 1.2)
    cv.rect(70, 6, 186, 16, 0.97 if dim < 0.5 else 0.3)
    cv.rect(100, 36, 158, 112, 0.30 if not open_ else 0.02)
    cv.rect(100, 36, 158, 38, 0.45); cv.rect(98, 36, 100, 112, 0.45); cv.rect(158, 36, 160, 112, 0.45)
    if open_:
        cv.poly([(158, 38), (176, 30), (176, 120), (158, 112)], 0.32)   # folha aberta para fora
    else:
        cv.ell(150, 76, 2.5, 2.5, 0.7)
    t = fbm(91, 6, 3) - 0.5
    cv.g = np.clip(cv.g + t * 0.07, 0, 1).astype(np.float32)
    if dim:
        cv.g = (cv.g * (1 - 0.5 * dim)).astype(np.float32)

def vhs(cv, seed):
    """Aparência de fita: borrão horizontal, ganho por linha, ruído e listras."""
    rnd = np.random.RandomState(seed)
    g = cv.g
    g = (g + np.roll(g, 1, 1) + np.roll(g, 2, 1)) / 3.0
    g = g * (1 + rnd.randn(H, 1) * 0.03)
    g = g + rnd.randn(H, W) * 0.03
    for _ in range(2):
        y = rnd.randint(8, 128); g[y:y + 1] = g[y:y + 1] * 0.6 + 0.3
    cv.g = np.clip(g, 0, 1).astype(np.float32)
    return cv.image()

def fita1():
    cv = Canvas(0); corridor(cv, doors=((-1, 0.35, 0), (1, 0.6, 0))); return vhs(cv, 31)
def fita2():
    cv = Canvas(0); corridor(cv, near=1.0, far=0.32, doors=((-1, 0.15, 0),)); return vhs(cv, 32)
def fita3():
    cv = Canvas(0); wall_door(cv, False); return vhs(cv, 33)
def fita4():
    cv = Canvas(0); wall_door(cv, True); return vhs(cv, 34)
def fita5():
    cv = Canvas(0); wall_door(cv, True, dim=0.8); return vhs(cv, 35)



def fita1():
    cv = Canvas(0); corridor(cv, doors=((-1, 0.35, 0), (1, 0.6, 0))); return vhs(cv, 31)
def fita2():
    cv = Canvas(0); corridor(cv, near=1.0, far=0.32, doors=((-1, 0.15, 0),)); return vhs(cv, 32)
def fita3():
    cv = Canvas(0); wall_door(cv, False); return vhs(cv, 33)
def fita4():
    cv = Canvas(0); wall_door(cv, True); return vhs(cv, 34)
def fita5():
    cv = Canvas(0); wall_door(cv, True, dim=0.8); return vhs(cv, 35)
def fita_sala():
    cv = Canvas(0); room_box(cv, wall=0.32, floor=0.24, back=(56, 16, 200, 94))
    cv.light(128, 12, 130, 0.12, sy=0.6); cv.rect(96, 9, 160, 12, 0.95)
    cv.rect(80, 40, 176, 94, 0.15); cv.ell(128, 66, 30, 12, 0.05)          # a boca do poço, aberta
    cv.rect(124, 6, 132, 60, 0.6); cv.rect(110, 4, 146, 8, 0.7)            # tripé da sonda
    cv.line([(110, 8), (90, 94)], 0.6, 1.5); cv.line([(146, 8), (166, 94)], 0.6, 1.5)
    cv.rect(20, 70, 50, 100, 0.5); logo(cv, 35, 84, 8, 0.85, 0.5)          # caixote da Atalaia
    return vhs(cv, 36)
def fita_copan():
    cv = Canvas(0); portaria_base(cv); return vhs(cv, 37)

SCENES = {
    "title": title, "portaria": portaria, "subsolo": subsolo, "apto": apto, "sala": sala,
    "poco": poco, "nivel0": nivel0, "oshkosh": oshkosh, "castelinho": castelinho, "guarita": guarita,
    "cracha": cracha, "jornal": jornal,
    "fita1": fita1, "fita2": fita2, "fita3": fita3, "fita4": fita4, "fita5": fita5,
    "fita_sala": fita_sala, "fita_copan": fita_copan,
}
