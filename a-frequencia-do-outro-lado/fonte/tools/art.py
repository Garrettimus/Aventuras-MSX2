# -*- coding: utf-8 -*-
"""Cenários provisórios de A Frequência do Outro Lado (256x136, 16 cores indexadas).

Ilustrações próprias, desenhadas por código sobre a base de Césio-137 (art_base.py).
Referências a levantar (nenhuma foto é reproduzida):
  encosta, clareira -> Manchete 10/9/1966 (trilha sinuosa), O Cruzeiro 12/9/1966
  delegacia, iml    -> genéricos de época, a confirmar com fotos de Niterói em 1966
  redacao66         -> espaço fictício
"""
import random, math
from art_base import (W, H, PALETTE, rgb_palette, new, dither, clouds, trees, grass,
                      figure, house, redacao)

# ---------------------------------------------------------------- letras do logo
GLYPHS = {
    "A": [".###.", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"],
    "C": [".###.", "#...#", "#....", "#....", "#....", "#...#", ".###."],
    "D": ["####.", "#...#", "#...#", "#...#", "#...#", "#...#", "####."],
    "E": ["#####", "#....", "#....", "####.", "#....", "#....", "#####"],
    "F": ["#####", "#....", "#....", "####.", "#....", "#....", "#...."],
    "I": ["###", ".#.", ".#.", ".#.", ".#.", ".#.", "###"],
    "L": ["#....", "#....", "#....", "#....", "#....", "#....", "#####"],
    "N": ["#...#", "##..#", "#.#.#", "#..##", "#...#", "#...#", "#...#"],
    "O": [".###.", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."],
    "Q": [".###.", "#...#", "#...#", "#...#", "#.#.#", "#..#.", ".##.#"],
    "R": ["####.", "#...#", "#...#", "####.", "#.#..", "#..#.", "#...#"],
    "T": ["#####", "..#..", "..#..", "..#..", "..#..", "..#..", "..#.."],
    "U": ["#...#", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."],
    " ": ["...", "...", "...", "...", "...", "...", "..."],
}

def logo(d, text, y, sc, fill, shadow):
    gl = [GLYPHS["E" if ch == "Ê" else ch] for ch in text]
    wtot = sum(len(g[0]) * sc + sc for g in gl) - sc
    x = (W - wtot) // 2
    for ch, g in zip(text, gl):
        for off, col in ((1, shadow), (0, fill)):
            for j, row in enumerate(g):
                for i, c in enumerate(row):
                    if c == "#":
                        d.rectangle((x + i * sc + off, y + j * sc + off,
                                     x + i * sc + sc - 1 + off, y + j * sc + sc - 1 + off), fill=col)
            if ch == "Ê":   # circunflexo
                d.rectangle((x + 1 * sc + off, y - 2 * sc + off, x + 2 * sc - 1 + off, y - sc - 1 + off), fill=col)
                d.rectangle((x + 2 * sc + off, y - 3 * sc + off, x + 3 * sc - 1 + off, y - 2 * sc - 1 + off), fill=col)
                d.rectangle((x + 3 * sc + off, y - 2 * sc + off, x + 4 * sc - 1 + off, y - sc - 1 + off), fill=col)
        x += len(g[0]) * sc + sc
    return wtot

def lattice_tower(d, cx, ybase, h, w=8, c=3):
    """Torre de treliça (repetidora)."""
    top = ybase - h
    d.line((cx - w, ybase, cx - 1, top), fill=c)
    d.line((cx + w, ybase, cx + 1, top), fill=c)
    for y in range(top + 4, ybase, 5):
        k = (y - top) / h
        hw = 1 + (w - 1) * k
        d.line((cx - hw, y, cx + hw, y + 4 if y + 4 < ybase else y), fill=c)
        d.line((cx + hw, y, cx - hw, y + 4 if y + 4 < ybase else y), fill=c)
    d.point((cx, top - 1), fill=7)

def bushes(d, rnd, x0, x1, ybase, hmin, hmax):
    x = x0
    while x < x1:
        r = rnd.randrange(5, 11); h = rnd.randrange(hmin, hmax)
        d.ellipse((x - r, ybase - h, x + r, ybase - h + 2 * r), fill=13)
        d.ellipse((x - r + 3, ybase - h + 2, x + r - 4, ybase - h + r), fill=14)
        d.rectangle((x - 1, ybase - h + 2 * r - 2, x + 1, ybase), fill=8)
        x += r + rnd.randrange(3, 10)

def hill(d, pts, c=13):
    d.polygon(pts, fill=c)

def person(d, x, y, body, legs, head=9, h=44, hat=None):
    figure(d, x, y, body=body, legs=legs, head=head, h=h)
    if hat is not None:
        d.rectangle((x - 5, y - 1, x + 5, y), fill=hat)
        d.rectangle((x - 3, y - 4, x + 3, y - 1), fill=hat)

# ---------------------------------------------------------------- título
def title():
    """Morro à noite, uma torre de treliça e uma luz laranja oval no céu."""
    rnd = random.Random(1966)
    im, d = new()
    d.rectangle((0, 0, W, H), fill=0)
    for _ in range(50):
        d.point((rnd.randrange(W), rnd.randrange(4, 90)), fill=rnd.choice([3, 4, 3]))
    # luz oval laranja com anel
    cx, cy = 196, 92
    d.ellipse((cx - 13, cy - 5, cx + 13, cy + 5), outline=7)
    d.ellipse((cx - 9, cy - 3, cx + 9, cy + 3), fill=10)
    d.ellipse((cx - 5, cy - 2, cx + 5, cy + 2), fill=15)
    # morros
    hill(d, [(0, 136), (0, 118), (40, 108), (90, 100), (130, 104), (170, 114), (220, 108), (256, 112), (256, 136)], 2)
    hill(d, [(0, 136), (0, 126), (60, 120), (120, 124), (180, 120), (256, 126), (256, 136)], 1)
    lattice_tower(d, 222, 109, 26, w=5, c=3)
    # logo
    logo(d, "A FREQUÊNCIA", 26, 3, 15, 4)
    logo(d, "DO OUTRO LADO", 58, 2, 10, 11)
    d.line((48, 52, 208, 52), fill=4)
    return im

# ---------------------------------------------------------------- Cap. 1
def encosta():
    """Fim da Rua Andrade Pinto, pé do Morro do Vintém. Manhã nublada."""
    rnd = random.Random(2108)
    im, d = new()
    clouds(d, rnd, 0, 72)
    # morro
    hill(d, [(40, 136), (60, 60), (100, 34), (150, 26), (200, 38), (240, 64), (256, 70), (256, 136)], 13)
    for _ in range(500):
        x = rnd.randrange(50, 256); y = rnd.randrange(30, 112)
        d.point((x, y), fill=rnd.choice([13, 14, 1, 13]))
    bushes(d, rnd, 70, 256, 66, 22, 34)
    # trilha em zigue-zague
    pts = [(146, 112), (130, 98), (160, 86), (136, 72), (158, 60), (142, 48), (150, 38)]
    for a, b in zip(pts, pts[1:]):
        d.line(a + b, fill=8, width=4)
        d.line(a + b, fill=9, width=2)
    # casas de Santa Rosa à esquerda
    house(d, 2, 34, 82, 112, 10, rnd=rnd)
    house(d, 30, 56, 92, 112, 8, wall=5, rnd=rnd, door=False)
    house(d, 0, 20, 64, 82, 8, wall=10, rnd=rnd, door=False)
    # rua
    d.rectangle((0, 112, W, 136), fill=8)
    dither(d, 0, 112, W, 136, 8, 9, pat=1)
    for _ in range(40):
        d.point((rnd.randrange(W), rnd.randrange(114, 136)), fill=4)
    # bombeiros com maca
    person(d, 72, 72, body=7, legs=7, h=40, hat=10)
    person(d, 92, 74, body=7, legs=7, h=38, hat=10)
    d.rectangle((64, 104, 100, 107), fill=11)
    d.line((64, 104, 100, 104), fill=10)
    # repórter rival com chapéu e câmera
    person(d, 205, 74, body=4, legs=3, h=40, hat=1)
    d.rectangle((198, 86, 204, 90), fill=1)
    return im

def clareira():
    """Alto do Vintém: clareira, lonas sobre os corpos, esteira de pindoba, Boa Vista ao fundo."""
    rnd = random.Random(2108 + 1)
    im, d = new()
    clouds(d, rnd, 0, 56)
    # Morro da Boa Vista com a repetidora
    hill(d, [(140, 60), (170, 36), (210, 26), (256, 34), (256, 60)], 3)
    hill(d, [(150, 60), (180, 40), (214, 32), (256, 40), (256, 60)], 13)
    lattice_tower(d, 214, 34, 22, w=4, c=3)
    # mata ao fundo e capim
    bushes(d, rnd, 0, 150, 66, 22, 30)
    grass(d, rnd, 60, 136, density=700, tall=16)
    # clareira (terra e capim baixo)
    d.ellipse((40, 84, 220, 132), fill=9)
    dither(d, 50, 90, 210, 126, 9, 11, pat=1)
    # esteira de folhas de pindoba
    for x in range(64, 190, 3):
        y = 116 + rnd.randrange(-1, 2)
        d.line((x, y + 6, x + rnd.choice([-6, -4, 4, 6]), y - 2), fill=rnd.choice([14, 11, 10]))
    d.line((62, 118, 192, 118), fill=11)
    # duas lonas cobrindo os corpos (sem detalhes)
    for x0 in (74, 128):
        d.rounded_rectangle((x0, 98, x0 + 48, 114), radius=6, fill=3) if hasattr(d, "rounded_rectangle") else d.rectangle((x0, 98, x0 + 48, 114), fill=3)
        d.line((x0 + 4, 104, x0 + 44, 104), fill=4)
    # policial
    person(d, 215, 70, body=11, legs=11, h=44, hat=8)
    # descida
    d.polygon([(0, 136), (0, 118), (30, 112), (44, 136)], fill=8)
    return im

def redacao66():
    """Redação fictícia (base Césio-137) com o editor e a secretária."""
    im = redacao(); d = __import__("PIL.ImageDraw", fromlist=["Draw"]).Draw(im)
    person(d, 37, 66, body=7, legs=12, h=46)        # Dirce
    d.rectangle((31, 92, 43, 112), fill=7)          # saia
    person(d, 200, 52, body=4, legs=3, h=58)         # Otávio, de terno
    d.line((200, 61, 200, 74), fill=15)              # camisa e gravata
    return im

def casa_amelia():
    """Sala simples em Santa Rosa, janela para o morro."""
    rnd = random.Random(1708)
    im, d = new()
    d.rectangle((0, 0, W, 104), fill=12)
    dither(d, 0, 0, W, 104, 12, 5, pat=1)
    # janela com o morro
    d.rectangle((166, 16, 240, 80), fill=8)
    d.rectangle((170, 20, 236, 76), fill=5)
    hill(d, [(170, 76), (184, 44), (206, 34), (236, 46), (236, 76)], 13)
    lattice_tower(d, 222, 46, 12, w=2, c=3)
    d.line((203, 20, 203, 76), fill=8); d.line((170, 48, 236, 48), fill=8)
    # cômoda com rádio
    d.rectangle((10, 90, 56, 124), fill=8)
    d.rectangle((14, 74, 50, 92), fill=9)
    d.rectangle((18, 78, 34, 88), fill=11)
    d.ellipse((38, 78, 46, 86), fill=3)
    # piso
    d.rectangle((0, 104, W, 136), fill=7)
    dither(d, 0, 104, W, 136, 7, 8, pat=0)
    # Dona Amélia e as crianças
    person(d, 81, 58, body=12, legs=9, h=56)
    d.rectangle((75, 86, 87, 108), fill=12)
    for i, x in enumerate((112, 126, 140)):
        person(d, x, 84 + i * 2, body=(10, 14, 7)[i], legs=3, h=30 - i * 2)
    return im

def delegacia():
    rnd = random.Random(2308)
    im, d = new()
    d.rectangle((0, 0, W, 104), fill=14)
    dither(d, 0, 0, W, 104, 5, 14, pat=1)
    d.rectangle((0, 0, W, 8), fill=6)
    # ventilador de teto
    d.line((128, 8, 128, 14), fill=3)
    d.line((110, 15, 146, 15), fill=3); d.rectangle((126, 13, 130, 17), fill=2)
    # quadro de avisos
    d.rectangle((96, 20, 160, 52), fill=8)
    for (x, y) in [(100, 24), (116, 26), (134, 23), (146, 30), (104, 38), (124, 40)]:
        d.rectangle((x, y, x + 10, y + 10), fill=rnd.choice([15, 6, 10]))
    # piso
    d.rectangle((0, 104, W, 136), fill=4)
    dither(d, 0, 104, W, 136, 4, 3, pat=0)
    # escrivão e sua mesa
    person(d, 26, 64, body=6, legs=3, h=48)
    d.rectangle((2, 92, 52, 98), fill=8); d.rectangle((4, 98, 8, 124), fill=8)
    d.rectangle((14, 84, 36, 92), fill=3); d.rectangle((18, 80, 32, 84), fill=15)
    # mesa dos objetos
    d.rectangle((56, 86, 156, 94), fill=8)
    d.rectangle((60, 94, 66, 126), fill=8); d.rectangle((146, 94, 152, 126), fill=8)
    # placas de chumbo (forma de óculos escuros, sem furos)
    for x0 in (76, 92):
        d.ellipse((x0, 78, x0 + 8, 84), fill=4); d.ellipse((x0 + 6, 78, x0 + 14, 84), fill=4)
        d.line((x0 + 2, 79, x0 + 10, 79), fill=5)
    # papéis, garrafa, toalhas
    d.polygon([(116, 80), (132, 78), (134, 85), (118, 86)], fill=15)
    d.polygon([(128, 81), (144, 80), (146, 86), (130, 86)], fill=6)
    d.rectangle((64, 72, 69, 86), fill=12); d.rectangle((65, 69, 68, 72), fill=12)
    d.rectangle((148, 80, 154, 86), fill=6)
    # delegado
    person(d, 195, 56, body=3, legs=2, h=58)
    d.line((195, 65, 195, 78), fill=15)
    d.rectangle((176, 90, 236, 96), fill=8)  # mesa do delegado
    d.rectangle((228, 96, 233, 126), fill=8)
    return im

def iml():
    rnd = random.Random(2208)
    im, d = new()
    d.rectangle((0, 0, W, 110), fill=6)
    # azulejos
    for y in range(40, 110, 6):
        d.line((0, y, W, y), fill=5)
    for x in range(0, W, 6):
        d.line((x, 40, x, 110), fill=5)
    d.rectangle((0, 0, W, 40), fill=12)
    dither(d, 0, 0, W, 40, 12, 6, pat=1)
    # corredor em perspectiva
    d.polygon([(10, 30), (80, 50), (80, 100), (10, 112)], fill=4)
    d.polygon([(30, 40), (70, 54), (70, 96), (30, 104)], fill=3)
    for x, h in ((40, 40), (56, 36)):
        person(d, x, 60, body=rnd.choice([2, 7, 4]), legs=2, h=h)
    # porta da sala de exames
    d.rectangle((186, 28, 236, 114), fill=8)
    d.rectangle((192, 34, 230, 62), fill=12)
    d.rectangle((226, 70, 230, 76), fill=10)
    # piso
    d.rectangle((0, 110, W, 136), fill=5)
    dither(d, 0, 110, W, 136, 5, 4, pat=0)
    # banco
    d.rectangle((84, 96, 140, 100), fill=8)
    d.rectangle((88, 100, 92, 112), fill=8); d.rectangle((132, 100, 136, 112), fill=8)
    d.rectangle((110, 92, 126, 96), fill=15)
    # legista de jaleco
    person(d, 161, 60, body=15, legs=3, h=54)
    d.rectangle((155, 70, 167, 98), fill=15)
    return im


# ---------------------------------------------------------------- Cap. 2
def wall_clock(d, cx, cy, r=10):
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=15, outline=2)
    d.line((cx, cy, cx, cy - r + 3), fill=1); d.line((cx, cy, cx + r - 4, cy), fill=1)

def bus(d, x0, y0, x1, y1, body=7):
    d.rectangle((x0, y0, x1, y1 - 8), fill=body)
    d.rectangle((x0, y0 + 20, x1, y0 + 24), fill=15)
    for x in range(x0 + 6, x1 - 10, 16):
        d.rectangle((x, y0 + 5, x + 11, y0 + 16), fill=12)
    d.rectangle((x1 - 8, y0 + 4, x1 - 2, y1 - 12), fill=12)
    for wx in (x0 + 18, x1 - 22):
        d.ellipse((wx - 7, y1 - 15, wx + 7, y1 - 1), fill=1); d.ellipse((wx - 3, y1 - 11, wx + 3, y1 - 5), fill=4)

def rodoviaria(seed, right):
    rnd = random.Random(seed)
    im, d = new()
    d.rectangle((0, 0, W, 40), fill=6)
    dither(d, 0, 0, W, 40, 6, 5, pat=1)
    for x in range(0, W, 32):
        d.rectangle((x, 0, x + 3, 112), fill=4)          # pilares
    d.rectangle((0, 40, W, 112), fill=5)
    dither(d, 0, 40, W, 112, 5, 6, pat=0)
    bus(d, 10, 56, 120, 108)
    wall_clock(d, 226, 26)
    right(d, rnd)
    d.rectangle((0, 112, W, 136), fill=3)
    dither(d, 0, 112, W, 136, 3, 4, pat=1)
    return im

def rod_campos():
    def right(d, rnd):
        d.rectangle((150, 50, 210, 90), fill=8)
        d.rectangle((156, 56, 204, 72), fill=12)
        d.rectangle((150, 44, 210, 50), fill=10)
        person(d, 180, 54, body=15, legs=3, h=32)
        d.rectangle((150, 72, 210, 90), fill=8)
        d.rectangle((130, 98, 220, 102), fill=8)
        d.rectangle((134, 102, 138, 112), fill=8); d.rectangle((212, 102, 216, 112), fill=8)
        person(d, 160, 72, body=4, legs=3, h=40)
        d.rectangle((168, 104, 180, 112), fill=9)
    return rodoviaria(1708, right)

def rod_niteroi():
    def right(d, rnd):
        d.rectangle((150, 60, 210, 110), fill=13)
        d.rectangle((146, 54, 214, 60), fill=7)
        for x in range(154, 206, 10):
            d.rectangle((x, 64, x + 8, 76), fill=rnd.choice([15, 6, 10]))
            d.rectangle((x, 80, x + 8, 92), fill=rnd.choice([15, 6, 12]))
        person(d, 180, 74, body=6, legs=3, h=32)
        d.rectangle((150, 96, 210, 110), fill=13)
        d.rectangle((216, 60, 256, 112), fill=2)
        d.rectangle((220, 64, 252, 112), fill=12)
        for _ in range(30):
            d.point((rnd.randrange(220, 252), rnd.randrange(64, 112)), fill=4)   # chuva lá fora
    return rodoviaria(1709, right)

def oficina():
    rnd = random.Random(1966)
    im, d = new()
    d.rectangle((0, 0, W, 100), fill=11)
    dither(d, 0, 0, W, 100, 11, 9, pat=1)
    d.rectangle((4, 30, 34, 114), fill=8); d.rectangle((8, 34, 30, 66), fill=12)
    # estante
    d.rectangle((186, 20, 242, 100), fill=8)
    for y in (34, 52, 70, 88):
        d.line((186, y, 242, y), fill=9)
        x = 190
        while x < 238:
            w = rnd.randrange(3, 6)
            d.rectangle((x, y - 12, x + w - 1, y - 1), fill=rnd.choice([7, 12, 13, 10, 6, 3]))
            x += w + rnd.randrange(0, 2)
    # esquemas na parede
    d.rectangle((110, 14, 160, 50), fill=15)
    for _ in range(12):
        x, y = rnd.randrange(112, 156), rnd.randrange(16, 48)
        d.line((x, y, x + rnd.randrange(-8, 9), y), fill=4); d.line((x, y, x, y + rnd.randrange(-5, 6)), fill=4)
    # bancada
    d.rectangle((40, 88, 162, 96), fill=8)
    d.rectangle((44, 96, 50, 126), fill=8); d.rectangle((152, 96, 158, 126), fill=8)
    d.rectangle((60, 54, 100, 88), fill=9); d.rectangle((64, 58, 96, 80), fill=2)
    for i in range(5): d.rectangle((68 + i * 6, 64, 70 + i * 6, 74), fill=7)   # válvulas
    for x in range(108, 156, 5): d.rectangle((x, 82, x + 2, 87), fill=rnd.choice([7, 10, 12, 3]))
    d.line((130, 80, 150, 72), fill=3, width=2)                                # ferro de solda
    d.rectangle((0, 100, W, 136), fill=8)
    dither(d, 0, 100, W, 136, 8, 9, pat=0)
    person(d, 177, 60, body=12, legs=3, h=54)                                   # Osmar
    return im

def quintal():
    rnd = random.Random(1208)
    im, d = new()
    d.rectangle((0, 0, W, 60), fill=12)
    clouds(d, rnd, 0, 24)
    house(d, 4, 104, 34, 94, 14, rnd=rnd)
    d.rectangle((110, 40, W, 94), fill=6)                     # muro
    dither(d, 110, 40, W, 94, 6, 5, pat=1)
    d.line((120, 30, 250, 30), fill=2)                        # varal
    for x in (130, 150, 176, 200):
        d.rectangle((x, 30, x + 12, 44), fill=rnd.choice([15, 12, 10, 7]))
    d.rectangle((0, 94, W, 136), fill=9)
    dither(d, 0, 94, W, 136, 9, 8, pat=1)
    d.rectangle((112, 76, 142, 98), fill=5); d.rectangle((116, 78, 138, 86), fill=4)   # tanque
    d.polygon([(152, 98), (172, 98), (168, 114), (156, 114)], fill=3)                   # balde
    for _ in range(8):
        x = rnd.randrange(154, 168); d.line((x, 96, x + 3, 92), fill=4)                 # restos de cano
    person(d, 71, 56, body=12, legs=9, h=56); d.rectangle((65, 84, 77, 106), fill=12)  # esposa
    person(d, 226, 50, body=13, legs=13, h=40)                                            # vizinho
    d.rectangle((214, 70, 256, 94), fill=6); dither(d, 214, 70, 256, 94, 6, 5, pat=1)  # muro na frente
    return im

def loja(seed, wall, shelf_fn, person_x, extra):
    rnd = random.Random(seed)
    im, d = new()
    d.rectangle((0, 0, W, 106), fill=wall)
    dither(d, 0, 0, W, 106, wall, 5, pat=1)
    shelf_fn(d, rnd)
    person(d, person_x, 54, body=15 if person_x < 140 else 12, legs=3, h=50)
    extra(d, rnd)
    d.rectangle((30, 88, 226, 106), fill=8)
    d.rectangle((30, 88, 226, 91), fill=9)
    d.rectangle((0, 106, W, 136), fill=4)
    dither(d, 0, 106, W, 136, 4, 3, pat=0)
    return im

def bar():
    def shelves(d, rnd):
        for y in (30, 48):
            d.rectangle((20, y, 236, y + 2), fill=8)
            x = 24
            while x < 230:
                c = rnd.choice([12, 13, 9, 15, 14])
                d.rectangle((x, y - 12, x + 4, y - 1), fill=c); d.rectangle((x + 1, y - 15, x + 3, y - 12), fill=c)
                x += 7
    def extra(d, rnd):
        d.rectangle((210, 54, 236, 84), fill=8); d.rectangle((214, 58, 232, 80), fill=7)
        d.ellipse((219, 60, 227, 68), fill=10); d.rectangle((222, 82, 224, 86), fill=10)
    return loja(1515, 10, shelves, 131, extra)

def armarinho():
    def shelves(d, rnd):
        for y in (30, 50, 70):
            x = 10
            while x < 120:
                d.rectangle((x, y - 12, x + 8, y + 4), fill=rnd.choice([7, 12, 13, 10, 15, 3]))
                x += 10
        d.rectangle((196, 20, 246, 90), fill=8)
        for i, y in enumerate(range(24, 86, 12)):
            d.rectangle((200, y, 242, y + 8), fill=(12, 5, 13, 12, 3, 5)[i % 6])
    return loja(1445, 14, shelves, 143, lambda d, r: None)

def fluscop():
    def shelves(d, rnd):
        d.rectangle((10, 20, 110, 60), fill=8); d.rectangle((14, 24, 106, 56), fill=12)
        for y in (28, 40):
            for x in range(18, 102, 8):
                d.rectangle((x, y, x + 5, y + 9), fill=rnd.choice([10, 12, 15, 11]))
        d.rectangle((170, 18, 240, 52), fill=15)
        d.rectangle((176, 24, 200, 46), fill=3); d.ellipse((180, 28, 196, 40), fill=13)
        for y in (26, 32, 38, 44): d.line((206, y, 234, y), fill=4)
    return loja(1313, 6, shelves, 131, lambda d, r: None)

def encosta_tarde():
    """Fim da Rua Andrade Pinto à tarde, sem a equipe; pipas no céu."""
    rnd = random.Random(2908)
    im, d = new()
    d.rectangle((0, 0, W, 112), fill=12)
    clouds(d, rnd, 0, 30)
    hill(d, [(40, 136), (60, 60), (100, 34), (150, 26), (200, 38), (240, 64), (256, 70), (256, 136)], 13)
    for _ in range(500):
        d.point((rnd.randrange(50, 256), rnd.randrange(30, 112)), fill=rnd.choice([13, 14, 1, 13]))
    bushes(d, rnd, 70, 256, 66, 22, 34)
    pts = [(146, 112), (130, 98), (160, 86), (136, 72), (158, 60), (142, 48), (150, 38)]
    for a, b in zip(pts, pts[1:]):
        d.line(a + b, fill=8, width=4); d.line(a + b, fill=9, width=2)
    house(d, 2, 34, 82, 112, 10, rnd=rnd)
    house(d, 30, 56, 92, 112, 8, wall=5, rnd=rnd, door=False)
    house(d, 0, 20, 64, 82, 8, wall=10, rnd=rnd, door=False)
    d.rectangle((0, 112, W, 136), fill=9)
    dither(d, 0, 112, W, 136, 9, 8, pat=1)
    for (x, y, c) in ((40, 20, 7), (96, 12, 10)):          # pipas
        d.polygon([(x, y - 5), (x + 4, y), (x, y + 5), (x - 4, y)], fill=c)
        d.line((x, y + 5, x + 6, y + 40), fill=15)
    return im

SCENES = {"title": title, "encosta": encosta, "clareira": clareira, "redacao66": redacao66,
          "casa_amelia": casa_amelia, "delegacia": delegacia, "iml": iml,
          "rod_campos": rod_campos, "rod_niteroi": rod_niteroi, "oficina": oficina, "quintal": quintal,
          "bar": bar, "armarinho": armarinho, "fluscop": fluscop, "encosta_tarde": encosta_tarde}


# ======================================================================
# Versão sem pessoas: os cenários mostram só lugares e objetos.
# Referências: O Cruzeiro 4/5/1968 (os dois picos do Vintém; a mata da clareira),
# O Cruzeiro 12/9/1966 (as máscaras sobre a mesa; o desenho do disco), fotos da remoção.
# ======================================================================

def car(d, x0, y0, body=3, w=44):
    """Um sedã dos anos 1960, de lado."""
    d.rectangle((x0, y0 + 10, x0 + w, y0 + 22), fill=body)
    d.polygon([(x0 + 8, y0 + 10), (x0 + 14, y0), (x0 + w - 14, y0), (x0 + w - 6, y0 + 10)], fill=body)
    d.rectangle((x0 + 16, y0 + 2, x0 + w // 2 - 1, y0 + 9), fill=12)
    d.rectangle((x0 + w // 2 + 1, y0 + 2, x0 + w - 15, y0 + 9), fill=12)
    for wx in (x0 + 10, x0 + w - 10):
        d.ellipse((wx - 5, y0 + 18, wx + 5, y0 + 28), fill=1); d.ellipse((wx - 2, y0 + 21, wx + 2, y0 + 25), fill=4)

def truck(d, x0, y0, body=7):
    """Viatura dos bombeiros."""
    d.rectangle((x0, y0 + 4, x0 + 34, y0 + 26), fill=body)
    d.rectangle((x0 + 34, y0 + 10, x0 + 48, y0 + 26), fill=body)
    d.rectangle((x0 + 37, y0 + 12, x0 + 46, y0 + 18), fill=12)
    d.line((x0 + 2, y0 + 2, x0 + 32, y0 + 2), fill=5); d.line((x0 + 2, y0, x0 + 32, y0), fill=5)
    for x in range(x0 + 4, x0 + 32, 6): d.line((x, y0, x, y0 + 2), fill=5)
    d.rectangle((x0 + 2, y0 + 14, x0 + 32, y0 + 16), fill=6)
    for wx in (x0 + 9, x0 + 40):
        d.ellipse((wx - 5, y0 + 22, wx + 5, y0 + 32), fill=1); d.ellipse((wx - 2, y0 + 25, wx + 2, y0 + 29), fill=4)

def jeep(d, x0, y0, body=13):
    d.rectangle((x0, y0 + 10, x0 + 50, y0 + 24), fill=body)
    d.rectangle((x0 + 14, y0, x0 + 34, y0 + 10), fill=body)
    d.rectangle((x0 + 17, y0 + 2, x0 + 31, y0 + 8), fill=12)
    d.rectangle((x0 + 4, y0 + 14, x0 + 12, y0 + 18), fill=15)
    for wx in (x0 + 10, x0 + 40):
        d.ellipse((wx - 6, y0 + 20, wx + 6, y0 + 32), fill=1); d.ellipse((wx - 2, y0 + 24, wx + 2, y0 + 28), fill=4)

def chair(d, x, y, c=8):
    d.rectangle((x, y, x + 12, y + 3), fill=c)
    d.rectangle((x + 10, y - 16, x + 12, y), fill=c)
    d.rectangle((x, y + 3, x + 2, y + 14), fill=c); d.rectangle((x + 10, y + 3, x + 12, y + 14), fill=c)

def phone(d, x, y):
    d.rectangle((x, y + 4, x + 12, y + 9), fill=1)
    d.rectangle((x - 1, y, x + 13, y + 3), fill=1)
    d.ellipse((x + 3, y + 4, x + 9, y + 8), fill=4)

def vintem_peaks(d, rnd, base=110, c=13, c2=14):
    """Os dois picos do Morro do Vintém, como na foto de O Cruzeiro (1968)."""
    pts = [(40, 136), (52, 90), (78, 58), (98, 36), (110, 24), (118, 30), (126, 26), (134, 16),
           (146, 28), (170, 40), (204, 52), (236, 66), (256, 72), (256, 136)]
    d.polygon(pts, fill=c)
    for _ in range(600):
        x = rnd.randrange(46, 256); y = rnd.randrange(20, base)
        if d.im.getpixel((x, y)) == c:
            d.point((x, y), fill=rnd.choice([c, c2, 1, c]))

def nightify(im, extra=None):
    """Troca as cores por tons de noite."""
    m = {15: 5, 6: 4, 5: 3, 4: 3, 3: 2, 12: 2, 14: 13, 13: 3, 10: 11, 11: 9, 9: 8, 7: 8, 8: 3, 2: 0}
    if extra: m.update(extra)
    px = im.load()
    for y in range(H):
        for x in range(W):
            px[x, y] = m.get(px[x, y], px[x, y])
    return im

def stars(d, rnd, y0, y1, n=40):
    for _ in range(n):
        x, y = rnd.randrange(W), rnd.randrange(y0, y1)
        if d.im.getpixel((x, y)) in (0, 2): d.point((x, y), fill=rnd.choice([5, 6, 4]))

# ---------------------------------------------------------------- Cap. 1 sem pessoas
def encosta_base(rnd, people_props=True):
    im, d = new()
    clouds(d, rnd, 0, 72)
    vintem_peaks(d, rnd)
    bushes(d, rnd, 70, 256, 66, 22, 34)
    pts = [(146, 112), (130, 98), (160, 86), (136, 72), (158, 60), (142, 48), (150, 38)]
    for a, b in zip(pts, pts[1:]):
        d.line(a + b, fill=8, width=4); d.line(a + b, fill=9, width=2)
    house(d, 2, 34, 82, 112, 10, rnd=rnd)
    house(d, 30, 56, 92, 112, 8, wall=5, rnd=rnd, door=False)
    house(d, 0, 20, 64, 82, 8, wall=10, rnd=rnd, door=False)
    d.rectangle((0, 112, W, 136), fill=8)
    dither(d, 0, 112, W, 136, 8, 9, pat=1)
    return im, d

def encosta():
    rnd = random.Random(2108)
    im, d = encosta_base(rnd)
    truck(d, 60, 82)                    # viatura dos bombeiros
    car(d, 186, 88, body=1)             # carro do jornal concorrente
    d.rectangle((168, 104, 178, 112), fill=10); d.line((168, 104, 178, 104), fill=11)   # rolo de corda
    return im

def encosta_tarde():
    rnd = random.Random(2908)
    im, d = new()
    d.rectangle((0, 0, W, 112), fill=12)
    clouds(d, rnd, 0, 30)
    vintem_peaks(d, rnd)
    bushes(d, rnd, 70, 256, 66, 22, 34)
    pts = [(146, 112), (130, 98), (160, 86), (136, 72), (158, 60), (142, 48), (150, 38)]
    for a, b in zip(pts, pts[1:]):
        d.line(a + b, fill=8, width=4); d.line(a + b, fill=9, width=2)
    house(d, 2, 34, 82, 112, 10, rnd=rnd)
    house(d, 30, 56, 92, 112, 8, wall=5, rnd=rnd, door=False)
    house(d, 0, 20, 64, 82, 8, wall=10, rnd=rnd, door=False)
    d.rectangle((0, 112, W, 136), fill=9)
    dither(d, 0, 112, W, 136, 9, 8, pat=1)
    for (x, y, c) in ((40, 20, 7), (96, 12, 10), (210, 18, 15)):
        d.polygon([(x, y - 5), (x + 4, y), (x, y + 5), (x - 4, y)], fill=c)
        d.line((x, y + 5, x + 6, y + 40), fill=15)
    return im

def encosta_noite():
    rnd = random.Random(1109)
    im, d = encosta_base(rnd)
    nightify(im)
    d.rectangle((0, 0, W, 16), fill=0)
    stars(d, rnd, 0, 60, 60)
    for (x, y) in ((8, 90), (40, 98), (14, 72)):
        d.rectangle((x, y, x + 3, y + 4), fill=10)
    return im

def mata(d, rnd, y0, y1, dens=900):
    """Mata fechada, como nas fotos da remoção."""
    for _ in range(dens):
        x, y = rnd.randrange(W), rnd.randrange(y0, y1)
        r = rnd.randrange(1, 4)
        d.ellipse((x - r, y - r, x + r, y + r), fill=rnd.choice([13, 13, 14, 1, 3]))
    for _ in range(40):
        x = rnd.randrange(W); y = rnd.randrange(y0, y1)
        d.line((x, y, x + rnd.randrange(-6, 7), y - rnd.randrange(6, 16)), fill=rnd.choice([3, 8]))

def clareira():
    rnd = random.Random(2109)
    im, d = new()
    d.rectangle((0, 0, W, 60), fill=5)
    clouds(d, rnd, 0, 30)
    hill(d, [(140, 60), (170, 36), (210, 26), (256, 34), (256, 60)], 3)
    hill(d, [(150, 60), (180, 40), (214, 32), (256, 40), (256, 60)], 13)
    lattice_tower(d, 214, 34, 22, w=4, c=3)
    mata(d, rnd, 40, 136, 1400)
    d.ellipse((40, 86, 220, 132), fill=9)
    dither(d, 50, 90, 210, 126, 9, 11, pat=1)
    for x in range(64, 190, 3):                       # esteira de pindoba
        y = 116 + rnd.randrange(-1, 2)
        d.line((x, y + 6, x + rnd.choice([-6, -4, 4, 6]), y - 2), fill=rnd.choice([14, 11, 10]))
    for x0 in (74, 128):                              # lonas estendidas
        d.polygon([(x0, 108), (x0 + 6, 98), (x0 + 44, 100), (x0 + 48, 112), (x0 + 2, 114)], fill=6)
        d.line((x0 + 6, 104, x0 + 42, 106), fill=5)
    d.rectangle((2, 96, 46, 110), fill=4); d.rectangle((4, 98, 44, 108), fill=3)   # maca de zinco
    d.rectangle((204, 104, 226, 114), fill=4)          # pedra com quepe e prancheta
    d.rectangle((208, 98, 220, 104), fill=1); d.rectangle((206, 102, 222, 104), fill=1)
    d.rectangle((214, 92, 224, 100), fill=15)
    d.polygon([(0, 136), (0, 118), (30, 112), (44, 136)], fill=8)
    return im

def clareira_noite():
    rnd = random.Random(1110)
    im, d = new()
    d.rectangle((0, 0, W, 60), fill=0)
    stars(d, rnd, 0, 40, 70)
    hill(d, [(150, 60), (180, 40), (214, 32), (256, 40), (256, 60)], 2)
    lattice_tower(d, 214, 34, 22, w=4, c=3)
    d.rectangle((213, 10, 215, 12), fill=7)
    mata(d, rnd, 40, 136, 1200)
    nightify(im, {7: 7})
    d.ellipse((40, 86, 220, 132), fill=8)
    dither(d, 50, 90, 210, 126, 8, 3, pat=1)
    for x0 in (74, 128):                               # dois contornos sem capim
        d.ellipse((x0, 98, x0 + 48, 114), outline=11)
    d.rectangle((120, 102, 136, 112), fill=4)           # o Gerador
    for i in range(3): d.rectangle((123 + i * 5, 98, 124 + i * 5, 102), fill=10)
    for (x, y) in ((22, 70), (40, 80)):                  # lanternas ao longe
        d.ellipse((x - 2, y - 2, x + 2, y + 2), fill=10)
    d.polygon([(0, 136), (0, 118), (30, 112), (44, 136)], fill=3)
    return im

def redacao66():
    im = redacao(); d = __import__("PIL.ImageDraw", fromlist=["Draw"]).Draw(im)
    d.rectangle((22, 90, 54, 94), fill=8); d.rectangle((24, 94, 27, 114), fill=8); d.rectangle((49, 94, 52, 114), fill=8)
    phone(d, 26, 80)                                  # mesa da secretária
    d.rectangle((40, 84, 52, 90), fill=15)
    d.rectangle((200, 50, 202, 112), fill=8)           # cabideiro do editor
    d.rectangle((194, 108, 208, 112), fill=8)
    d.rectangle((194, 56, 208, 84), fill=3)            # paletó
    d.rectangle((196, 46, 206, 50), fill=1)            # chapéu
    return im

def redacao_noite():
    im = redacao66()
    nightify(im)
    d = __import__("PIL.ImageDraw", fromlist=["Draw"]).Draw(im)
    d.polygon([(108, 40), (152, 40), (166, 92), (96, 92)], fill=11)      # luz da luminária
    d.rectangle((126, 34, 134, 40), fill=10)
    d.rectangle((110, 62, 150, 80), fill=3); d.rectangle((118, 56, 142, 64), fill=15)  # máquina com folha
    d.rectangle((34, 78, 52, 86), fill=6)              # nota da polícia
    d.rectangle((214, 50, 238, 70), fill=6)            # telegrama
    d.line((216, 56, 236, 56), fill=3); d.line((216, 60, 230, 60), fill=3)
    return im

def casa_amelia():
    rnd = random.Random(1708)
    im, d = new()
    d.rectangle((0, 0, W, 104), fill=12)
    dither(d, 0, 0, W, 104, 12, 5, pat=1)
    d.rectangle((166, 16, 240, 80), fill=8)
    d.rectangle((170, 20, 236, 76), fill=5)
    hill(d, [(170, 76), (184, 44), (196, 34), (202, 40), (208, 30), (236, 46), (236, 76)], 13)
    d.line((203, 20, 203, 76), fill=8); d.line((170, 48, 236, 48), fill=8)
    d.rectangle((10, 90, 56, 124), fill=8)
    d.rectangle((14, 74, 50, 92), fill=9)
    d.rectangle((18, 78, 34, 88), fill=11)
    d.ellipse((38, 78, 46, 86), fill=3)
    d.rectangle((0, 104, W, 136), fill=7)
    dither(d, 0, 104, W, 136, 7, 8, pat=0)
    d.rectangle((66, 76, 96, 104), fill=12)              # poltrona
    d.rectangle((62, 86, 100, 110), fill=12); d.rectangle((66, 92, 96, 100), fill=5)
    d.rectangle((104, 98, 146, 102), fill=8)              # mesinha com o desenho
    d.rectangle((108, 102, 110, 116), fill=8); d.rectangle((140, 102, 142, 116), fill=8)
    d.rectangle((112, 92, 132, 98), fill=15)
    d.ellipse((116, 93, 126, 97), outline=7)
    for i, c in enumerate((7, 10, 12)): d.line((134 + i * 3, 96, 136 + i * 3, 92), fill=c)
    return im

def delegacia():
    rnd = random.Random(2308)
    im, d = new()
    d.rectangle((0, 0, W, 104), fill=14)
    dither(d, 0, 0, W, 104, 5, 14, pat=1)
    d.rectangle((0, 0, W, 8), fill=6)
    d.line((128, 8, 128, 14), fill=3)
    d.line((110, 15, 146, 15), fill=3); d.rectangle((126, 13, 130, 17), fill=2)
    d.rectangle((96, 20, 160, 52), fill=8)
    for (x, y) in [(100, 24), (116, 26), (134, 23), (146, 30), (104, 38), (124, 40)]:
        d.rectangle((x, y, x + 10, y + 10), fill=rnd.choice([15, 6, 10]))
    d.rectangle((0, 104, W, 136), fill=4)
    dither(d, 0, 104, W, 136, 4, 3, pat=0)
    d.rectangle((2, 92, 52, 98), fill=8); d.rectangle((4, 98, 8, 124), fill=8)
    d.rectangle((14, 84, 36, 92), fill=3); d.rectangle((18, 80, 32, 84), fill=15)
    chair(d, 36, 100)
    d.rectangle((56, 86, 156, 94), fill=8)
    d.rectangle((60, 94, 66, 126), fill=8); d.rectangle((146, 94, 152, 126), fill=8)
    for x0 in (76, 92):
        d.rectangle((x0, 79, x0 + 13, 84), fill=4); d.rectangle((x0 + 5, 82, x0 + 8, 84), fill=8)
    d.polygon([(116, 80), (132, 78), (134, 85), (118, 86)], fill=15)
    d.polygon([(128, 81), (144, 80), (146, 86), (130, 86)], fill=6)
    d.rectangle((64, 72, 69, 86), fill=12); d.rectangle((65, 69, 68, 72), fill=12)
    d.rectangle((148, 80, 154, 86), fill=6)
    d.rectangle((176, 90, 236, 96), fill=8)              # mesa do delegado
    d.rectangle((228, 96, 233, 126), fill=8); d.rectangle((180, 96, 185, 126), fill=8)
    d.line((196, 90, 200, 72), fill=3); d.ellipse((194, 68, 208, 76), fill=13)   # luminária
    d.rectangle((212, 84, 230, 90), fill=10)             # placa de identificação
    phone(d, 182, 80)
    chair(d, 210, 108, c=1)
    return im

def iml():
    rnd = random.Random(2208)
    im, d = new()
    d.rectangle((0, 0, W, 110), fill=6)
    for y in range(40, 110, 6): d.line((0, y, W, y), fill=5)
    for x in range(0, W, 6): d.line((x, 40, x, 110), fill=5)
    d.rectangle((0, 0, W, 40), fill=12)
    dither(d, 0, 0, W, 40, 12, 6, pat=1)
    d.polygon([(10, 30), (80, 50), (80, 100), (10, 112)], fill=4)
    d.polygon([(30, 40), (70, 54), (70, 96), (30, 104)], fill=3)
    d.rectangle((186, 28, 236, 114), fill=8)
    d.rectangle((192, 34, 230, 62), fill=12)
    d.rectangle((226, 70, 230, 76), fill=10)
    d.rectangle((0, 110, W, 136), fill=5)
    dither(d, 0, 110, W, 136, 5, 4, pat=0)
    d.rectangle((84, 96, 140, 100), fill=8)
    d.rectangle((88, 100, 92, 112), fill=8); d.rectangle((132, 100, 136, 112), fill=8)
    d.rectangle((110, 92, 126, 96), fill=15)
    d.rectangle((160, 52, 162, 114), fill=3); d.rectangle((152, 110, 170, 114), fill=3)   # cabide
    d.polygon([(152, 60), (170, 60), (172, 100), (150, 100)], fill=15)                     # jaleco
    d.line((161, 60, 161, 100), fill=5)
    return im

# ---------------------------------------------------------------- Cap. 2 sem pessoas
def rod_campos():
    def right(d, rnd):
        d.rectangle((150, 50, 210, 90), fill=8)
        d.rectangle((156, 56, 204, 72), fill=12)
        d.rectangle((150, 44, 210, 50), fill=10)
        d.rectangle((150, 72, 210, 90), fill=8)
        d.rectangle((130, 98, 220, 102), fill=8)
        d.rectangle((134, 102, 138, 112), fill=8); d.rectangle((212, 102, 216, 112), fill=8)
        d.rectangle((150, 90, 168, 98), fill=9); d.rectangle((156, 88, 162, 90), fill=8)    # mala
        d.rectangle((176, 104, 188, 112), fill=9)
    return rodoviaria(1708, right)

def rod_niteroi():
    def right(d, rnd):
        d.rectangle((150, 60, 210, 110), fill=13)
        d.rectangle((146, 54, 214, 60), fill=7)
        for x in range(154, 206, 10):
            d.rectangle((x, 64, x + 8, 76), fill=rnd.choice([15, 6, 10]))
            d.rectangle((x, 80, x + 8, 92), fill=rnd.choice([15, 6, 12]))
        d.rectangle((150, 96, 210, 110), fill=13)
        d.rectangle((216, 60, 256, 112), fill=2)
        d.rectangle((220, 64, 252, 112), fill=12)
        for _ in range(30):
            d.point((rnd.randrange(220, 252), rnd.randrange(64, 112)), fill=4)
    return rodoviaria(1709, right)

def oficina_base(rnd):
    im, d = new()
    d.rectangle((0, 0, W, 100), fill=11)
    dither(d, 0, 0, W, 100, 11, 9, pat=1)
    d.rectangle((4, 30, 34, 114), fill=8); d.rectangle((8, 34, 30, 66), fill=12)
    d.rectangle((186, 20, 242, 100), fill=8)
    for y in (34, 52, 70, 88):
        d.line((186, y, 242, y), fill=9)
        x = 190
        while x < 238:
            w = rnd.randrange(3, 6)
            d.rectangle((x, y - 12, x + w - 1, y - 1), fill=rnd.choice([7, 12, 13, 10, 6, 3]))
            x += w + rnd.randrange(0, 2)
    d.rectangle((110, 14, 160, 50), fill=15)
    for _ in range(12):
        x, y = rnd.randrange(112, 156), rnd.randrange(16, 48)
        d.line((x, y, x + rnd.randrange(-8, 9), y), fill=4); d.line((x, y, x, y + rnd.randrange(-5, 6)), fill=4)
    d.rectangle((40, 88, 162, 96), fill=8)
    d.rectangle((44, 96, 50, 126), fill=8); d.rectangle((152, 96, 158, 126), fill=8)
    d.rectangle((0, 100, W, 136), fill=8)
    dither(d, 0, 100, W, 136, 8, 9, pat=0)
    d.rectangle((40, 88, 162, 96), fill=8)
    return im, d

def oficina():
    rnd = random.Random(1966)
    im, d = oficina_base(rnd)
    d.rectangle((60, 54, 100, 88), fill=9); d.rectangle((64, 58, 96, 80), fill=2)
    for i in range(5): d.rectangle((68 + i * 6, 64, 70 + i * 6, 74), fill=7)
    for x in range(108, 156, 5): d.rectangle((x, 82, x + 2, 87), fill=rnd.choice([7, 10, 12, 3]))
    d.line((130, 80, 150, 72), fill=3, width=2)
    chair(d, 170, 100, c=3)
    return im

def oficina_noite():
    rnd = random.Random(1966)
    im, d = oficina_base(rnd)
    d.rectangle((60, 54, 100, 86), fill=3)                 # gravador de rolo
    d.ellipse((63, 58, 79, 74), fill=1); d.ellipse((81, 58, 97, 74), fill=1)
    d.ellipse((68, 63, 74, 69), fill=4); d.ellipse((86, 63, 92, 69), fill=4)
    d.rectangle((64, 78, 96, 84), fill=4)
    d.rectangle((120, 74, 154, 88), fill=9)                # caixa de válvulas
    for x in range(124, 152, 5): d.rectangle((x, 76, x + 3, 82), fill=rnd.choice([10, 12, 15]))
    d.rectangle((112, 96, 154, 102), fill=9)                # gaveta aberta
    chair(d, 170, 100, c=3)
    nightify(im, {10: 10})
    d.polygon([(44, 10), (70, 10), (100, 88), (20, 88)], fill=11)          # luz da lâmpada
    d.rectangle((54, 4, 60, 10), fill=10)
    d.rectangle((60, 54, 100, 86), fill=3)
    d.ellipse((63, 58, 79, 74), fill=1); d.ellipse((81, 58, 97, 74), fill=1)
    d.ellipse((68, 63, 74, 69), fill=4); d.ellipse((86, 63, 92, 69), fill=4)
    d.rectangle((64, 78, 96, 84), fill=4)
    return im

def quintal():
    rnd = random.Random(1208)
    im, d = new()
    d.rectangle((0, 0, W, 60), fill=12)
    clouds(d, rnd, 0, 24)
    house(d, 4, 104, 34, 94, 14, rnd=rnd)
    d.rectangle((110, 40, W, 94), fill=6)
    dither(d, 110, 40, W, 94, 6, 5, pat=1)
    d.line((120, 30, 250, 30), fill=2)
    for x in (130, 150, 176, 200):
        d.rectangle((x, 30, x + 12, 44), fill=rnd.choice([15, 12, 10, 7]))
    d.rectangle((0, 94, W, 136), fill=9)
    dither(d, 0, 94, W, 136, 9, 8, pat=1)
    d.rectangle((112, 76, 142, 98), fill=5); d.rectangle((116, 78, 138, 86), fill=4)
    d.polygon([(152, 98), (172, 98), (168, 114), (156, 114)], fill=3)
    for _ in range(8):
        x = rnd.randrange(154, 168); d.line((x, 96, x + 3, 92), fill=4)
    chair(d, 66, 96, c=12)                                 # cadeira na porta
    d.rectangle((220, 54, 236, 70), fill=7); d.ellipse((216, 44, 240, 58), fill=13)   # vaso no muro do vizinho
    return im

def loja(seed, wall, shelf_fn, person_x, extra):
    rnd = random.Random(seed)
    im, d = new()
    d.rectangle((0, 0, W, 106), fill=wall)
    dither(d, 0, 0, W, 106, wall, 5, pat=1)
    shelf_fn(d, rnd)
    extra(d, rnd)
    d.rectangle((30, 88, 226, 106), fill=8)
    d.rectangle((30, 88, 226, 91), fill=9)
    d.rectangle((person_x - 10, 76, person_x + 10, 88), fill=3)      # caixa registradora
    d.rectangle((person_x - 6, 72, person_x + 6, 76), fill=4)
    d.rectangle((person_x - 6, 79, person_x + 6, 82), fill=15)
    d.rectangle((0, 106, W, 136), fill=4)
    dither(d, 0, 106, W, 136, 4, 3, pat=0)
    return im

def bar():
    def shelves(d, rnd):
        for y in (30, 48):
            d.rectangle((20, y, 236, y + 2), fill=8)
            x = 24
            while x < 230:
                c = rnd.choice([12, 13, 9, 15, 14])
                d.rectangle((x, y - 12, x + 4, y - 1), fill=c); d.rectangle((x + 1, y - 15, x + 3, y - 12), fill=c)
                x += 7
    def extra(d, rnd):
        d.rectangle((210, 54, 236, 84), fill=8); d.rectangle((214, 58, 232, 80), fill=7)
        d.ellipse((219, 60, 227, 68), fill=10); d.rectangle((222, 82, 224, 86), fill=10)
    return loja(1515, 10, shelves, 131, extra)

def armarinho():
    def shelves(d, rnd):
        for y in (30, 50, 70):
            x = 10
            while x < 120:
                d.rectangle((x, y - 12, x + 8, y + 4), fill=rnd.choice([7, 12, 13, 10, 15, 3]))
                x += 10
        d.rectangle((196, 20, 246, 90), fill=8)
        for i, y in enumerate(range(24, 86, 12)):
            d.rectangle((200, y, 242, y + 8), fill=(12, 5, 13, 12, 3, 5)[i % 6])
    return loja(1445, 14, shelves, 143, lambda d, r: None)

def fluscop():
    def shelves(d, rnd):
        d.rectangle((10, 20, 110, 60), fill=8); d.rectangle((14, 24, 106, 56), fill=12)
        for y in (28, 40):
            for x in range(18, 102, 8):
                d.rectangle((x, y, x + 5, y + 9), fill=rnd.choice([10, 12, 15, 11]))
        d.rectangle((170, 18, 240, 52), fill=15)
        d.rectangle((176, 24, 200, 46), fill=3); d.ellipse((180, 28, 196, 40), fill=13)
        for y in (26, 32, 38, 44): d.line((206, y, 234, y), fill=4)
    return loja(1313, 6, shelves, 131, lambda d, r: None)

# ---------------------------------------------------------------- Cap. 3
def praia_atafona():
    rnd = random.Random(1205)
    im, d = new()
    d.rectangle((0, 0, W, 60), fill=12)
    clouds(d, rnd, 0, 30)
    d.rectangle((0, 56, W, 92), fill=12)
    dither(d, 0, 56, W, 92, 12, 3, pat=1)
    for _ in range(60):
        x, y = rnd.randrange(W), rnd.randrange(58, 90)
        d.line((x, y, x + rnd.randrange(3, 9), y), fill=15)
    d.rectangle((0, 90, W, 136), fill=10)
    dither(d, 0, 90, W, 136, 10, 9, pat=1)
    d.polygon([(0, 92), (40, 88), (90, 94), (160, 89), (256, 93), (256, 96), (0, 96)], fill=15)
    for x0, c in ((4, 6), (30, 10), (52, 5)):                  # casas de veraneio
        d.rectangle((x0, 60, x0 + 20, 86), fill=c); d.polygon([(x0 - 2, 60), (x0 + 10, 50), (x0 + 22, 60)], fill=7)
        d.rectangle((x0 + 6, 70, x0 + 12, 78), fill=3)
    d.rectangle((198, 20, 212, 96), fill=15)                    # farol
    for y in (30, 46, 62, 78): d.rectangle((198, y, 212, y + 6), fill=7)
    d.rectangle((194, 14, 216, 20), fill=3); d.rectangle((200, 6, 210, 14), fill=10)
    d.ellipse((80, 106, 130, 116), fill=9); d.ellipse((92, 108, 118, 114), fill=11)   # lugar da explosão
    d.rectangle((236, 50, 238, 100), fill=3)                    # escada e antena do antenista
    d.line((230, 50, 244, 50), fill=3); d.line((232, 46, 242, 46), fill=3)
    d.line((226, 104, 240, 64), fill=9); d.line((234, 104, 248, 64), fill=9)
    for y in range(70, 104, 6): d.line((226 + (104 - y) * 14 // 40, y, 234 + (104 - y) * 14 // 40, y), fill=9)
    return im

def casa_radio():
    rnd = random.Random(3108)
    im, d = new()
    d.rectangle((0, 0, W, 110), fill=12)
    clouds(d, rnd, 0, 30)
    house(d, 0, 140, 46, 110, 14, rnd=rnd)
    d.rectangle((176, 8, 179, 110), fill=3)                     # mastro
    d.line((150, 12, 206, 12), fill=3); d.line((156, 18, 200, 18), fill=3)
    d.line((177, 10, 120, 46), fill=4)                           # fio até o telhado
    d.rectangle((0, 110, W, 136), fill=9)
    dither(d, 0, 110, W, 136, 9, 13, pat=1)
    d.rectangle((24, 90, 86, 96), fill=8); d.rectangle((26, 96, 30, 110), fill=8); d.rectangle((80, 96, 84, 110), fill=8)
    d.rectangle((40, 84, 70, 90), fill=5)                        # marca do aparelho na mesa
    d.rectangle((100, 66, 120, 108), fill=8)                     # porta aberta
    jeep(d, 198, 80)
    return im

# ---------------------------------------------------------------- Cap. 4
def casa_vidal():
    rnd = random.Random(409)
    im, d = new()
    d.rectangle((0, 0, W, 104), fill=11)
    dither(d, 0, 0, W, 104, 11, 10, pat=1)
    d.rectangle((40, 20, 80, 50), fill=8); d.rectangle((44, 24, 76, 46), fill=5)    # fotografia
    for i in range(6): d.rectangle((47 + i * 5, 34, 50 + i * 5, 44), fill=3)
    d.rectangle((54, 40, 66, 44), fill=1)
    d.rectangle((190, 14, 250, 104), fill=8)                     # estante
    for y in (30, 48, 66, 84, 100):
        d.line((190, y, 250, y), fill=9)
        x = 194
        while x < 246:
            w = rnd.randrange(3, 6)
            d.rectangle((x, y - 13, x + w - 1, y - 1), fill=rnd.choice([7, 12, 13, 1, 6, 3]))
            x += w + rnd.randrange(0, 2)
    d.rectangle((0, 104, W, 136), fill=8)
    dither(d, 0, 104, W, 136, 8, 9, pat=0)
    d.rectangle((150, 66, 184, 104), fill=7); d.rectangle((146, 82, 188, 110), fill=7)   # poltrona
    d.rectangle((152, 88, 182, 96), fill=8)
    d.rectangle((20, 80, 66, 104), fill=8); d.rectangle((24, 74, 62, 80), fill=9)        # vitrola
    d.ellipse((30, 75, 50, 79), fill=1)
    d.rectangle((100, 0, 130, 104), fill=7); d.rectangle((104, 0, 126, 104), fill=8)     # cortina
    return im

def consultorio():
    rnd = random.Random(609)
    im, d = new()
    d.rectangle((0, 0, W, 104), fill=6)
    dither(d, 0, 0, W, 104, 6, 5, pat=1)
    for x in (30, 62):
        d.rectangle((x, 16, x + 26, 36), fill=8); d.rectangle((x + 2, 18, x + 24, 34), fill=15)
        d.line((x + 6, 24, x + 20, 24), fill=4); d.line((x + 6, 28, x + 18, 28), fill=4)
    d.rectangle((120, 10, 170, 50), fill=3); d.rectangle((124, 14, 166, 46), fill=12)   # janela
    d.line((145, 14, 145, 46), fill=3)
    d.rectangle((0, 104, W, 136), fill=4)
    dither(d, 0, 104, W, 136, 4, 5, pat=0)
    d.rectangle((106, 80, 186, 88), fill=8); d.rectangle((110, 88, 116, 120), fill=8); d.rectangle((176, 88, 182, 120), fill=8)
    d.rectangle((120, 72, 150, 80), fill=15); d.rectangle((160, 74, 172, 80), fill=3)  # papéis e estetoscópio
    d.ellipse((156, 70, 166, 78), outline=3)
    d.rectangle((200, 60, 240, 110), fill=13); d.rectangle((204, 64, 236, 106), fill=3)   # cofre
    d.ellipse((214, 78, 226, 90), fill=5); d.rectangle((230, 82, 234, 86), fill=10)
    d.rectangle((10, 84, 90, 92), fill=15); d.rectangle((14, 92, 18, 112), fill=4); d.rectangle((82, 92, 86, 112), fill=4)  # maca
    d.rectangle((10, 78, 24, 84), fill=15)
    return im

def farmacia():
    rnd = random.Random(709)
    im, d = new()
    d.rectangle((0, 0, W, 106), fill=6)
    dither(d, 0, 0, W, 106, 6, 14, pat=1)
    for y in (26, 44, 62):
        d.rectangle((20, y, 236, y + 2), fill=8)
        x = 24
        while x < 230:
            c = rnd.choice([11, 9, 12, 15, 11])
            d.rectangle((x, y - 10, x + 6, y - 1), fill=c); d.rectangle((x + 1, y - 13, x + 5, y - 10), fill=3)
            x += 9
    d.rectangle((30, 88, 226, 106), fill=8); d.rectangle((30, 88, 226, 91), fill=9)
    d.rectangle((60, 82, 100, 88), fill=15); d.line((80, 82, 80, 88), fill=4)        # livro de receitas
    d.rectangle((176, 80, 204, 88), fill=11); d.rectangle((188, 72, 192, 80), fill=11)  # balança
    d.ellipse((172, 74, 184, 80), fill=10); d.ellipse((196, 74, 208, 80), fill=10)
    d.rectangle((128, 66, 152, 88), fill=12); d.rectangle((132, 70, 148, 84), fill=15)  # vidro de manipulação
    d.rectangle((0, 106, W, 136), fill=5)
    dither(d, 0, 106, W, 136, 5, 4, pat=0)
    return im

def terreno():
    rnd = random.Random(909)
    im, d = new()
    d.rectangle((0, 0, W, 80), fill=12)
    clouds(d, rnd, 0, 26)
    vintem_peaks(d, rnd, base=100)
    d.rectangle((0, 90, W, 136), fill=9)
    dither(d, 0, 90, W, 136, 9, 14, pat=1)
    for _ in range(200):
        d.point((rnd.randrange(W), rnd.randrange(92, 136)), fill=rnd.choice([13, 14, 8]))
    d.rectangle((180, 56, 246, 106), fill=8)                       # barraco
    for x in range(182, 246, 6): d.line((x, 58, x, 106), fill=9)
    d.polygon([(176, 58), (250, 52), (250, 58), (176, 62)], fill=3)
    d.rectangle((206, 80, 220, 106), fill=1)
    d.ellipse((108, 104, 116, 112), fill=15)                        # bola de capotão
    d.line((111, 104, 113, 112), fill=8)
    d.rectangle((70, 96, 74, 112), fill=15); d.rectangle((150, 96, 154, 112), fill=15)   # traves
    for (x, y, c) in ((40, 18, 7), (80, 30, 10), (120, 12, 15)):
        d.polygon([(x, y - 5), (x + 4, y), (x, y + 5), (x - 4, y)], fill=c)
        d.line((x, y + 5, x + 10, y + 60), fill=15)
    return im

# ---------------------------------------------------------------- ilustrações
def foto_mascaras():
    """As duas máscaras sobre papel, numeradas, como na foto da perícia."""
    im, d = new()
    d.rectangle((0, 0, W, H), fill=6)
    dither(d, 0, 0, W, H, 6, 5, pat=1)
    for i, (x0, y0) in enumerate(((20, 30), (136, 30))):
        d.polygon([(x0, y0), (x0 + 100, y0 + 2), (x0 + 98, y0 + 42), (x0 + 60, y0 + 44),
                   (x0 + 54, y0 + 30), (x0 + 46, y0 + 30), (x0 + 40, y0 + 44), (x0 + 2, y0 + 42)], fill=3)
        for _ in range(120):
            x = x0 + 4 + random.Random(i * 99 + _).randrange(92); y = y0 + 4 + random.Random(_ * 7 + i).randrange(36)
            if im.getpixel((x, y)) == 3: d.point((x, y), fill=4)
        d.line((x0, 26, x0 + 100, 26), fill=4)
        for x in range(x0, x0 + 101, 10): d.line((x, 24, x, 28), fill=4)
    d.line((70, 90, 70, 108), fill=3); d.line((68, 92, 70, 90), fill=3); d.line((66, 108, 74, 108), fill=3)   # "1"
    d.line((182, 92, 194, 92), fill=3); d.line((194, 92, 194, 99), fill=3); d.line((194, 99, 182, 108), fill=3)
    d.line((182, 108, 196, 108), fill=3)                                                                    # "2"
    return im

def desenho_disco():
    """O desenho da filha de Dona Amélia: forma oval, laranja, com círculo vermelho em volta."""
    rnd = random.Random(1208)
    im, d = new()
    d.rectangle((0, 0, W, H), fill=15)
    for y in range(8, H, 8): d.line((0, y, W, y), fill=6)
    d.ellipse((78, 14, 178, 124), outline=7, width=4)
    d.ellipse((92, 30, 164, 110), fill=10)
    d.ellipse((104, 46, 152, 96), fill=11)
    for _ in range(80):
        x, y = rnd.randrange(92, 164), rnd.randrange(30, 110)
        if im.getpixel((x, y)) == 10: d.point((x, y), fill=15)
    return im

SCENES = {"title": title, "encosta": encosta, "clareira": clareira, "redacao66": redacao66,
          "casa_amelia": casa_amelia, "delegacia": delegacia, "iml": iml,
          "rod_campos": rod_campos, "rod_niteroi": rod_niteroi, "oficina": oficina, "quintal": quintal,
          "bar": bar, "armarinho": armarinho, "fluscop": fluscop, "encosta_tarde": encosta_tarde,
          "praia_atafona": praia_atafona, "casa_radio": casa_radio, "oficina_noite": oficina_noite,
          "casa_vidal": casa_vidal, "consultorio": consultorio, "farmacia": farmacia, "terreno": terreno,
          "encosta_noite": encosta_noite, "clareira_noite": clareira_noite, "redacao_noite": redacao_noite,
          "foto_mascaras": foto_mascaras, "desenho_disco": desenho_disco}
