# -*- coding: utf-8 -*-
"""Cenários provisórios desenhados por código (256x136, 16 cores indexadas).

Ilustrações próprias. Referências visuais (não copiadas nem rastreadas):
  igr_int  -> FOTO-0006: interior da sala, Associação das Vítimas do Césio 137 (via Terra; data a confirmar)
  igr_ext  -> FOTO-0001: ruínas do antigo IGR, © CRCN-CO/CNEN (data a confirmar)
  rua57    -> FOTO-0004: escombros da casa da Rua 57, © CRCN-CO/CNEN (telhados e paredes do bairro)
  involucro-> FOTO-0005: invólucro da fonte, AIEA (local e data não informados)
  title    -> logo próprio: CÉSIO-137 com o trifólio no lugar do O; silhueta noturna genérica
  rua26a   -> AIEA 1988 (STI/PUB/815), fotos 7 e 8, créditos CNEN
  ruap19   -> AIEA 1988 (STI/PUB/815), fotos 9, 15 e 16, créditos CNEN
"""
import random
from PIL import Image, ImageDraw

W, H = 256, 136

# Paleta MSX2 (R,G,B em 0..7)
PALETTE = [
    (0, 0, 0),  # 0  preto
    (0, 0, 0),  # 1  preto (sprites)
    (1, 1, 1),  # 2  fundo da interface
    (2, 2, 2),  # 3  cinza escuro
    (3, 3, 3),  # 4  cinza
    (5, 5, 5),  # 5  cinza claro
    (6, 6, 6),  # 6  quase branco
    (6, 3, 3),  # 7  vermelho apagado / telha / FICÇÃO
    (2, 1, 0),  # 8  terra escura
    (4, 3, 1),  # 9  terra
    (6, 5, 2),  # 10 ocre claro / DIVERG
    (5, 4, 1),  # 11 ocre sombra
    (3, 4, 6),  # 12 azul acinzentado / RECONST
    (1, 3, 1),  # 13 verde escuro
    (3, 5, 2),  # 14 verde claro / FATO
    (7, 7, 7),  # 15 branco
]

def rgb_palette():
    out = []
    for r, g, b in PALETTE:
        out += [r * 255 // 7, g * 255 // 7, b * 255 // 7]
    return out + [0] * (768 - len(out))

def new():
    im = Image.new("P", (W, H), 0)
    im.putpalette(rgb_palette())
    return im, ImageDraw.Draw(im)

def dither(d, x0, y0, x1, y1, c1, c2, pat=0):
    """Preenche retângulo com padrão xadrez entre duas cores."""
    for y in range(y0, y1):
        for x in range(x0, x1):
            if pat == 0:
                c = c1 if (x + y) & 1 else c2
            else:
                c = c2 if (x & 1 and y & 1) else c1
            d.point((x, y), fill=c)

def clouds(d, rnd, y0, y1):
    # faixas de céu nublado com transições pontilhadas
    bands = [(3, 4), (4, 4), (4, 5), (5, 5), (5, 4), (4, 4)]
    h = (y1 - y0) / len(bands)
    for i, (a, b) in enumerate(bands):
        ya, yb = int(y0 + i * h), int(y0 + (i + 1) * h)
        dither(d, 0, ya, W, yb, a, b, pat=i & 1)
    # nuvens
    for _ in range(14):
        cx, cy = rnd.randrange(W), rnd.randrange(y0, y1 - 6)
        w = rnd.randrange(20, 60)
        for k in range(3):
            d.ellipse((cx - w // 2 + k * 6, cy - 3 + k, cx + w // 2 - k * 4, cy + 4 + k),
                      fill=rnd.choice([3, 4, 5, 6]))

def trees(d, rnd, x0, x1, ybase, hmin, hmax):
    x = x0
    while x < x1:
        r = rnd.randrange(6, 14)
        h = rnd.randrange(hmin, hmax)
        d.ellipse((x - r, ybase - h, x + r, ybase - h + 2 * r), fill=13)
        d.ellipse((x - r + 3, ybase - h + 2, x + r - 4, ybase - h + r), fill=1)
        d.rectangle((x - r, ybase - h + r, x + r, ybase), fill=1)
        x += r + rnd.randrange(2, 8)

def grass(d, rnd, y0, y1, density=900, tall=18):
    d.rectangle((0, y0, W, y1), fill=13)
    for _ in range(density):
        x = rnd.randrange(W)
        yb = rnd.randrange(y0 + 4, y1 + 6)
        h = rnd.randrange(4, tall)
        lean = rnd.choice([-2, -1, 0, 1, 2])
        c = rnd.choice([13, 13, 14, 1])
        d.line((x, yb, x + lean, yb - h), fill=c)

def igr_ext():
    rnd = random.Random(1987)
    im, d = new()
    clouds(d, rnd, 0, 74)
    # prédio alto à esquerda (fundo)
    d.rectangle((0, 2, 30, 74), fill=3)
    for y in range(6, 72, 6):
        d.line((0, y, 30, y), fill=1)
        for x in range(2, 30, 5):
            d.rectangle((x, y + 2, x + 2, y + 4), fill=2)
    d.rectangle((30, 40, 48, 74), fill=4)  # anexo baixo
    for x in range(31, 48, 4):
        d.line((x, 42, x, 74), fill=3)
    # árvores no horizonte
    trees(d, rnd, 50, 256, 74, 16, 30)
    # muro baixo / terreno
    d.rectangle((0, 74, W, 92), fill=9)
    dither(d, 0, 86, W, 92, 9, 8)
    # bloco principal (paredes ocre)
    x0, x1, yt, yb = 52, 196, 40, 98
    d.rectangle((x0, yt, x1, yb), fill=10)
    # topo irregular
    for x in range(x0, x1 + 1):
        if rnd.random() < 0.25:
            d.point((x, yt), fill=rnd.choice([4, 5]))
    d.rectangle((x0, yt, x0 + 3, yb), fill=11)              # quina
    d.rectangle((x1 - 2, yt, x1, yb), fill=11)
    # manchas e descascados
    for _ in range(70):
        x, y = rnd.randrange(x0 + 4, x1 - 4), rnd.randrange(yt + 3, yb - 2)
        d.point((x, y), fill=rnd.choice([11, 11, 9, 5]))
    for _ in range(6):
        x, y = rnd.randrange(x0 + 6, x1 - 16), rnd.randrange(yt + 4, yb - 10)
        d.rectangle((x, y, x + rnd.randrange(3, 9), y + rnd.randrange(1, 3)), fill=11)
    # janela pequena (vão quadrado)
    d.rectangle((68, 56, 77, 65), fill=1)
    d.line((68, 66, 78, 66), fill=11)
    # abertura menor (esquerda)
    d.polygon([(98, 70), (126, 69), (127, 98), (97, 98)], fill=1)
    for y in range(70, 98, 3):
        d.point((97 + (y % 2), y), fill=11)
    # abertura grande (direita)
    d.polygon([(152, 54), (190, 53), (190, 98), (151, 98)], fill=1)
    d.line((151, 54, 151, 98), fill=11)
    # pilar à direita e construção vizinha
    d.rectangle((197, 60, 206, 98), fill=11)
    d.rectangle((207, 58, 256, 98), fill=10)
    d.rectangle((207, 58, 256, 61), fill=11)
    d.rectangle((216, 66, 232, 74), fill=1)
    d.rectangle((238, 66, 252, 74), fill=1)
    d.polygon([(226, 98), (240, 78), (256, 78), (256, 98)], fill=1)
    # monte de terra
    d.polygon([(110, 104), (150, 92), (200, 96), (230, 104)], fill=9)
    dither(d, 120, 98, 210, 104, 9, 10, pat=1)
    # mato alto em primeiro plano
    grass(d, rnd, 98, 136, density=1300, tall=22)
    # touceira alta à esquerda (cana/capim)
    for _ in range(160):
        x = rnd.randrange(0, 60)
        yb = 136
        h = rnd.randrange(30, 60)
        lean = rnd.randrange(-6, 7)
        d.line((x, yb, x + lean, yb - h), fill=rnd.choice([13, 14, 14, 1]))
    # morador (figura simples, fictícia) à direita
    mx, my = 222, 70
    d.ellipse((mx - 3, my, mx + 3, my + 7), fill=9)            # cabeça
    d.line((mx - 3, my + 1, mx + 3, my + 1), fill=1)           # cabelo
    d.rectangle((mx - 5, my + 8, mx + 5, my + 24), fill=6)     # camisa
    d.line((mx - 6, my + 9, mx - 7, my + 22), fill=6)
    d.line((mx + 6, my + 9, mx + 7, my + 22), fill=6)
    d.rectangle((mx - 4, my + 25, mx + 4, my + 40), fill=3)    # calça
    d.line((mx, my + 30, mx, my + 40), fill=2)
    # capim na frente das pernas
    for _ in range(40):
        x = rnd.randrange(mx - 10, mx + 10)
        d.line((x, 136, x + rnd.randrange(-2, 3), rnd.randrange(100, 112)),
               fill=rnd.choice([13, 14]))
    return im

def igr_int():
    """Sala remanescente. Referência: FOTO-0006 (Associação das Vítimas do Césio 137)."""
    rnd = random.Random(1985)
    im, d = new()
    # teto inteiro, com luminária/fio
    d.rectangle((0, 0, W, 30), fill=6)
    dither(d, 0, 0, W, 10, 6, 5, pat=1)
    d.line((70, 20, 200, 18), fill=4)
    d.rectangle((134, 18, 136, 22), fill=3)
    d.line((0, 30, W, 30), fill=5)
    # parede do fundo, clara, levemente azulada
    d.rectangle((0, 31, W, 104), fill=5)
    for y in range(31, 104):
        for x in range(0, W):
            if (x * 7 + y * 3) % 29 == 0:
                d.point((x, y), fill=12 if (x + y) % 3 else 6)
    # mancha escura de fuligem/umidade à esquerda
    for y in range(60, 104):
        w = 3 + (y - 60) // 10
        for x in range(54 - w, 54 + w):
            if rnd.random() < 0.7:
                d.point((x, y), fill=rnd.choice([3, 4]))
    # faixa vertical clara com furos (fotografia não explica o que estava fixado ali)
    px0, px1 = 132, 160
    d.rectangle((px0, 40, px1, 104), fill=6)
    d.line((px0, 40, px0, 104), fill=4)
    d.line((px1, 40, px1, 104), fill=4)
    d.ellipse((134, 50, 141, 55), fill=8)
    d.ellipse((150, 50, 157, 55), fill=1)
    d.rectangle((143, 76, 147, 79), fill=1)
    for _ in range(30):
        x, y = rnd.randrange(px0 + 2, px1 - 1), rnd.randrange(56, 104)
        d.point((x, y), fill=rnd.choice([3, 4, 8]))
    d.rectangle((134, 98, 158, 104), fill=4)
    # tomada/caixa à direita
    d.rectangle((190, 86, 197, 90), fill=3)
    d.rectangle((191, 87, 196, 89), fill=4)
    # luz entrando pela esquerda (janela fora de quadro)
    d.polygon([(0, 50), (20, 52), (20, 58), (0, 60)], fill=15)
    d.polygon([(20, 52), (34, 53), (34, 57), (20, 58)], fill=6)
    # piso escuro com entulho
    d.rectangle((0, 104, W, 136), fill=3)
    for _ in range(700):
        x, y = rnd.randrange(W), rnd.randrange(104, 136)
        d.point((x, y), fill=rnd.choice([8, 4, 3, 9, 2]))
    for _ in range(16):
        x, y = rnd.randrange(100, 225), rnd.randrange(105, 120)
        d.rectangle((x, y, x + rnd.randrange(4, 14), y + 1), fill=rnd.choice([4, 9, 8]))
    # laje/viga de concreto caída em primeiro plano (diagonal)
    d.polygon([(0, 112), (60, 102), (112, 136), (0, 136)], fill=4)
    d.polygon([(0, 112), (60, 102), (64, 105), (0, 116)], fill=5)
    for _ in range(120):
        x, y = rnd.randrange(0, 100), rnd.randrange(106, 136)
        if im.getpixel((x, y)) == 4:
            d.point((x, y), fill=rnd.choice([3, 5]))
    d.ellipse((6, 122, 16, 130), fill=2)
    d.ellipse((8, 124, 14, 128), fill=4)
    d.rectangle((30, 128, 44, 131), fill=7)
    # batente da porta à direita (primeiro plano)
    d.rectangle((228, 0, 256, 136), fill=6)
    d.line((228, 0, 228, 136), fill=4)
    d.rectangle((222, 0, 227, 136), fill=2)
    for _ in range(40):
        x, y = rnd.randrange(230, 256), rnd.randrange(20, 120)
        d.point((x, y), fill=rnd.choice([7, 4, 5]))
    return im

GLYPHS = {
    "C": [".###.", "#...#", "#....", "#....", "#....", "#...#", ".###."],
    "E": ["#####", "#....", "#....", "####.", "#....", "#....", "#####"],
    "S": [".####", "#....", "#....", ".###.", "....#", "....#", "####."],
    "I": ["###", ".#.", ".#.", ".#.", ".#.", ".#.", "###"],
    "-": ["....", "....", "....", "###.", "....", "....", "...."],
    "1": ["..#..", ".##..", "..#..", "..#..", "..#..", "..#..", ".###."],
    "3": ["####.", "....#", "....#", ".###.", "....#", "....#", "####."],
    "7": ["#####", "....#", "...#.", "..#..", "..#..", "..#..", "..#.."],
}

def trefoil(d, cx, cy, R):
    """Trifólio de radiação: lâminas pretas sobre disco amarelo (sinal de alerta).
    Lâminas de 60 graus, centradas em 90 (para baixo na tela), 210 e 330 graus."""
    import math
    d.ellipse((cx - R, cy - R, cx + R, cy + R), fill=10)
    d.ellipse((cx - R, cy - R, cx + R, cy + R), outline=11)
    rin, rout, rc = R * 0.30, R * 0.88, R * 0.20
    for center in (90, 210, 330):
        pts = []
        for k in range(13):
            a = math.radians(center - 30 + k * 5)
            pts.append((cx + rout * math.cos(a), cy + rout * math.sin(a)))
        for k in range(13):
            a = math.radians(center + 30 - k * 5)
            pts.append((cx + rin * math.cos(a), cy + rin * math.sin(a)))
        d.polygon(pts, fill=1)
    d.ellipse((cx - rc, cy - rc, cx + rc, cy + rc), fill=1)

def logo_text(d, text, x, y, sc, fill, shadow):
    """Escreve com a fonte de blocos; devolve o x final. '*' marca o trifólio."""
    for ch in text:
        if ch == "*":
            r = sc * 7 // 2 + 2
            trefoil(d, x + r, y + sc * 7 // 2, r)
            x += 2 * r + sc
            continue
        g = GLYPHS["E" if ch == "É" else ch]
        for off, col in ((1, shadow), (0, fill)):
            for j, row in enumerate(g):
                for i, c in enumerate(row):
                    if c == "#":
                        d.rectangle((x + i * sc + off, y + j * sc + off,
                                     x + i * sc + sc - 1 + off, y + j * sc + sc - 1 + off), fill=col)
            if ch == "É":
                d.rectangle((x + 3 * sc + off, y - 3 * sc + off, x + 4 * sc - 1 + off, y - 2 * sc - 1 + off), fill=col)
                d.rectangle((x + 2 * sc + off, y - 2 * sc + off, x + 3 * sc - 1 + off, y - sc - 1 + off), fill=col)
        x += len(g[0]) * sc + sc
    return x

def logo_width(text, sc):
    w = 0
    for ch in text:
        if ch == "*":
            w += 2 * (sc * 7 // 2 + 2) + sc
        else:
            w += len(GLYPHS["E" if ch == "É" else ch][0]) * sc + sc
    return w - sc

def title():
    """Tela de abertura: logo CÉSI(trifólio)-137 sobre a silhueta noturna da cidade.
    O trifólio fica nas cores de alerta (amarelo e preto), como sinal de aviso."""
    rnd = random.Random(1933)
    im, d = new()
    d.rectangle((0, 0, W, H), fill=0)
    for _ in range(40):
        d.point((rnd.randrange(W), rnd.randrange(8, 80)), fill=rnd.choice([3, 4]))
    # silhueta da cidade
    x = 0
    while x < W:
        w = rnd.randrange(6, 14)
        h = rnd.randrange(6, 16) if rnd.random() < 0.75 else rnd.randrange(18, 34)
        d.rectangle((x, 128 - h, x + w - 1, 136), fill=2)
        if h > 16:
            for yy in range(128 - h + 3, 126, 4):
                for xx in range(x + 1, x + w - 1, 3):
                    if rnd.random() < 0.25:
                        d.point((xx, yy), fill=rnd.choice([10, 4]))
        x += w + rnd.randrange(0, 2)
    d.line((0, 128, W, 128), fill=3)
    # logo
    sc = 4
    text = "CÉSI*-137"
    lw = logo_width(text, sc)
    logo_text(d, text, (W - lw) // 2, 46, sc, 15, 4)
    # fio fino sob o logo
    d.line(((W - lw) // 2, 82, (W + lw) // 2, 82), fill=4)
    return im


def house(d, x0, x1, ywall, yground, roof_h, wall=6, roof=7, rnd=None, door=True):
    """Casa térrea com telhado de telha (duas águas vistas de frente)."""
    d.rectangle((x0, ywall, x1, yground), fill=wall)
    d.polygon([(x0 - 3, ywall + 1), (x0 + 6, ywall - roof_h), (x1 - 6, ywall - roof_h), (x1 + 3, ywall + 1)], fill=roof)
    for y in range(ywall - roof_h + 2, ywall, 3):
        d.line((x0, y, x1, y), fill=9 if roof == 7 else 8)
    if door:
        dx = (x0 + x1) // 2
        d.rectangle((dx - 4, yground - 16, dx + 4, yground), fill=9)
    if x1 - x0 > 30:
        d.rectangle((x0 + 5, ywall + 6, x0 + 13, ywall + 13), fill=3)
        d.line((x0 + 9, ywall + 6, x0 + 9, ywall + 13), fill=6)
    if rnd:
        for _ in range((x1 - x0) // 2):
            d.point((rnd.randrange(x0, x1), rnd.randrange(ywall, yground)), fill=rnd.choice([5, 5, 4]))

def rua57():
    """Rua 57 em outubro de 1987 (reconstituição). Ref.: FOTO-0004 (telhados, paredes caiadas)."""
    rnd = random.Random(57)
    im, d = new()
    # céu claro com poucas nuvens
    dither(d, 0, 0, W, 20, 12, 5, pat=1)
    d.rectangle((0, 20, W, 60), fill=12)
    for _ in range(5):
        cx, cy = rnd.randrange(W), rnd.randrange(12, 40)
        d.ellipse((cx - 18, cy - 3, cx + 18, cy + 3), fill=5)
    # árvore ao fundo
    d.ellipse((96, 20, 136, 52), fill=13)
    d.ellipse((104, 24, 128, 40), fill=14)
    d.rectangle((114, 50, 118, 70), fill=8)
    # casas à esquerda
    house(d, 0, 46, 52, 96, 12, rnd=rnd)
    house(d, 50, 104, 56, 96, 10, wall=5, roof=9, rnd=rnd)
    # quintal entre as casas
    d.rectangle((104, 70, 118, 96), fill=5)
    d.rectangle((114, 50, 118, 70), fill=8)
    # muro baixo e portão da vizinha
    d.rectangle((0, 84, 110, 96), fill=6)
    d.rectangle((26, 84, 40, 96), fill=3)
    for x in range(27, 40, 3):
        d.line((x, 85, x, 95), fill=4)
    # casa atrás dos tapumes (só telhado e topo da parede)
    d.rectangle((136, 44, 214, 60), fill=6)
    d.polygon([(130, 46), (142, 30), (206, 30), (220, 46)], fill=7)
    for y in range(32, 46, 3):
        d.line((136, y, 214, y), fill=9)
    # casa à direita
    house(d, 226, 256, 54, 96, 10, wall=6, roof=7, rnd=rnd, door=False)
    # tapumes (tábuas verticais)
    for x in range(118, 232, 6):
        c = rnd.choice([9, 9, 10, 11])
        d.rectangle((x, 58 + rnd.randrange(0, 3), x + 5, 104), fill=c)
        d.line((x, 58, x, 104), fill=8)
    d.line((118, 70, 232, 70), fill=8)
    d.line((118, 94, 232, 94), fill=8)
    # calçada e rua de terra/asfalto gasto
    d.rectangle((0, 96, W, 104), fill=5)
    d.line((0, 104, W, 104), fill=4)
    d.rectangle((0, 105, W, 136), fill=4)
    for _ in range(500):
        d.point((rnd.randrange(W), rnd.randrange(105, 136)), fill=rnd.choice([3, 3, 9, 5]))
    # vizinha (fictícia) junto ao portão
    vx, vy = 44, 64
    d.ellipse((vx - 3, vy, vx + 3, vy + 7), fill=9)
    d.line((vx - 3, vy, vx + 3, vy), fill=1)
    d.line((vx - 3, vy + 1, vx - 3, vy + 6), fill=1)
    d.polygon([(vx - 5, vy + 8), (vx + 5, vy + 8), (vx + 7, vy + 30), (vx - 7, vy + 30)], fill=12)
    d.line((vx - 6, vy + 9, vx - 7, vy + 22), fill=9)
    d.line((vx + 6, vy + 9, vx + 7, vy + 22), fill=9)
    d.line((vx - 2, vy + 31, vx - 2, vy + 40), fill=9)
    d.line((vx + 2, vy + 31, vx + 2, vy + 40), fill=9)
    return im

def involucro():
    """Ilustração documental do invólucro da fonte. Ref.: FOTO-0005 (AIEA, local e data não informados)."""
    rnd = random.Random(137)
    im, d = new()
    # chão de entulho
    d.rectangle((0, 0, W, H), fill=3)
    for _ in range(1500):
        d.point((rnd.randrange(W), rnd.randrange(H)), fill=rnd.choice([3, 4, 8, 9, 2, 5]))
    for _ in range(30):
        x, y = rnd.randrange(W), rnd.randrange(H)
        d.polygon([(x, y), (x + rnd.randrange(6, 20), y + rnd.randrange(-3, 4)), (x + rnd.randrange(2, 12), y + rnd.randrange(4, 10))],
                  fill=rnd.choice([5, 6, 4]))
    # galhos secos à direita
    for _ in range(25):
        x, y = rnd.randrange(180, 256), rnd.randrange(30, 120)
        d.line((x, y, x + rnd.randrange(-12, 12), y - rnd.randrange(6, 20)), fill=rnd.choice([9, 8, 4]))
    # corpo cônico do invólucro (claro)
    d.polygon([(96, 20), (150, 18), (196, 70), (200, 104), (86, 108), (74, 52)], fill=6)
    d.polygon([(150, 18), (196, 70), (200, 104), (186, 104), (178, 60)], fill=5)
    d.polygon([(96, 20), (74, 52), (84, 60), (100, 26)], fill=15)
    # manchas
    for _ in range(60):
        x, y = rnd.randrange(84, 190), rnd.randrange(26, 100)
        if im.getpixel((x, y)) in (5, 6, 15):
            d.point((x, y), fill=rnd.choice([4, 5, 9]))
    # flange circular
    d.ellipse((150, 40, 176, 56), fill=5)
    d.ellipse((156, 44, 170, 52), fill=4)
    d.ellipse((160, 46, 166, 50), fill=3)
    # face lateral com furos
    d.polygon([(74, 52), (86, 108), (70, 100), (62, 60)], fill=4)
    d.ellipse((70, 70, 74, 74), fill=1)
    d.ellipse((72, 80, 75, 83), fill=1)
    # extremidade aberta (oca)
    d.ellipse((92, 84, 186, 132), fill=1)
    d.ellipse((100, 90, 178, 128), fill=2)
    d.ellipse((112, 98, 160, 124), fill=1)
    return im

def figure(d, x, y, body=6, legs=3, head=9, h=40):
    d.ellipse((x - 3, y, x + 3, y + 7), fill=head)
    d.rectangle((x - 5, y + 8, x + 5, y + 24), fill=body)
    d.line((x - 6, y + 9, x - 7, y + 22), fill=body)
    d.line((x + 6, y + 9, x + 7, y + 22), fill=body)
    d.rectangle((x - 4, y + 25, x + 4, y + h), fill=legs)
    d.line((x, y + 30, x, y + h), fill=2)

def backhoe(d, x, y, flip=False):
    """Retroescavadeira genérica (amarela), referência AIEA fotos 8, 10 e 11."""
    s = -1 if flip else 1
    d.rectangle((x, y + 10, x + 30, y + 26), fill=10)          # corpo
    d.rectangle((x, y + 24, x + 30, y + 26), fill=11)
    d.rectangle((x + 6, y - 6, x + 22, y + 10), outline=11)     # cabine (só a armação)
    d.line((x + 6, y - 6, x + 22, y - 6), fill=10)
    d.rectangle((x + 8, y - 2, x + 20, y + 9), fill=3)
    d.ellipse((x + 18, y + 16, x + 34, y + 32), fill=1)          # roda traseira
    d.ellipse((x + 23, y + 21, x + 29, y + 27), fill=10)
    d.ellipse((x - 2, y + 20, x + 10, y + 32), fill=1)          # roda dianteira
    d.ellipse((x + 2, y + 24, x + 6, y + 28), fill=10)
    bx = x - 4 if not flip else x + 34
    d.line((x, y + 12, bx - 8 * s, y + 20), fill=11, width=2)   # braço da pá
    d.polygon([(bx - 8 * s, y + 18), (bx - 18 * s, y + 18), (bx - 20 * s, y + 30), (bx - 6 * s, y + 30)], fill=10)
    d.line((bx - 20 * s, y + 30, bx - 6 * s, y + 30), fill=11)

def suit(d, x, y, h=36, c=15):
    """Técnico de macacão com máscara (genérico)."""
    d.ellipse((x - 3, y, x + 3, y + 7), fill=c)
    d.ellipse((x - 2, y + 3, x + 2, y + 6), fill=1)
    d.rectangle((x - 5, y + 8, x + 5, y + 22), fill=c)
    d.rectangle((x - 4, y + 23, x + 4, y + h - 3), fill=6 if c == 15 else c)
    d.line((x, y + 26, x, y + h - 3), fill=5)
    d.rectangle((x - 4, y + h - 3, x - 1, y + h), fill=7)
    d.rectangle((x + 1, y + h - 3, x + 4, y + h), fill=7)

def rua26a():
    """Rua 26-A, outubro de 1987.
    Referência (sem copiar): foto "Depósito de Devair, na Rua 26-A", CRCN-CO/CNEN,
    publicada em SES-GO, "Césio 137 - 37 anos" (2024), p. 33: muro alto de chapas
    marrom-avermelhadas, placa de PARE, rua de terra, casa branca atrás, árvores
    escuras, monte de tábuas no chão."""
    rnd = random.Random(26)
    im, d = new()
    dither(d, 0, 0, W, 30, 5, 6, pat=1)
    d.rectangle((0, 30, W, 60), fill=6)
    # árvores escuras ao fundo
    for (cx, cy, r) in ((150, 30, 26), (196, 22, 30), (236, 34, 26), (110, 40, 16), (60, 40, 18)):
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=13)
    for _ in range(260):
        x = rnd.randrange(40, 256); y = rnd.randrange(0, 60)
        if d.im.getpixel((x, y)) == 13:
            d.point((x, y), fill=rnd.choice([3, 13, 14]))
    # casa branca atrás do muro, com telhado de telha
    d.rectangle((150, 34, 204, 62), fill=15)
    d.rectangle((140, 30, 214, 35), fill=7)
    for x in (158, 172, 188):
        d.rectangle((x, 42, x + 7, 52), fill=3)
    d.rectangle((104, 46, 150, 62), fill=6)
    d.polygon([(100, 48), (108, 40), (150, 40), (150, 48)], fill=7)
    d.line((176, 26, 176, 50), fill=4)                       # poste
    d.line((172, 30, 180, 30), fill=4)
    # telheiro inclinado à direita, sobre o muro
    d.polygon([(204, 52), (256, 40), (256, 46), (206, 58)], fill=5)
    # muro alto de chapas marrom-avermelhadas
    d.rectangle((70, 56, 256, 104), fill=8)
    for i, x in enumerate(range(70, 190, 24)):
        d.rectangle((x, 54 + (i % 2), x + 22, 104), fill=9 if i % 2 else 8)
        d.line((x + 22, 54, x + 22, 104), fill=8)
        d.line((x + 2, 58, x + 2, 102), fill=11)
        for _ in range(20):
            d.point((rnd.randrange(x, x + 22), rnd.randrange(56, 104)), fill=rnd.choice([8, 9, 7]))
    dither(d, 190, 56, 256, 104, 8, 3, pat=1)              # trecho na sombra
    # fita de isolamento
    for x in (list(range(70, 256, 8))):
        d.line((x, 66, x + 4, 66), fill=14)
        d.line((x + 4, 66, x + 8, 66), fill=1)
    d.rectangle((62, 52, 72, 104), fill=4)
    # bar do outro lado (esquerda) - fictício
    d.rectangle((0, 40, 62, 104), fill=10)
    d.rectangle((0, 36, 64, 42), fill=7)
    d.rectangle((6, 54, 30, 104), fill=2)
    d.rectangle((36, 54, 58, 72), fill=3)
    # rua de terra, clara
    d.rectangle((0, 104, W, 136), fill=10)
    dither(d, 0, 104, W, 108, 10, 11, pat=1)
    for _ in range(500):
        d.point((rnd.randrange(W), rnd.randrange(106, 136)), fill=rnd.choice([11, 9, 6, 5]))
    # monte de tábuas no chão
    for _ in range(18):
        x = rnd.randrange(184, 244); y = rnd.randrange(94, 108)
        d.line((x, y, x + rnd.randrange(10, 22), y + rnd.randrange(-4, 5)), fill=rnd.choice([9, 11, 8, 6]), width=2)
    # placa de PARE
    d.line((156, 96, 156, 112), fill=4)
    d.ellipse((149, 84, 163, 98), fill=15, outline=4)
    d.line((152, 91, 160, 91), fill=7)
    # técnicos de macacão (genéricos), com detector
    for tx in (118, 136):
        suit(d, tx, 70)
        d.rectangle((tx + 7, 86, tx + 11, 90), fill=3)
        d.line((tx + 11, 90, tx + 15, 104), fill=3)
    # dono do bar (fictício)
    figure(d, 48, 64, body=12, legs=3, head=9)
    return im

def redacao():
    """Redação do jornal: espaço fictício."""
    rnd = random.Random(1987)
    im, d = new()
    d.rectangle((0, 0, W, 100), fill=10)
    dither(d, 0, 0, W, 100, 10, 11, pat=1)
    # janela
    d.rectangle((120, 8, 182, 54), fill=4)
    d.rectangle((124, 12, 178, 50), fill=12)
    d.rectangle((130, 30, 150, 50), fill=5); d.rectangle((154, 22, 172, 50), fill=6)
    d.line((151, 12, 151, 50), fill=4)
    # mapa na parede com alfinetes e linha
    d.rectangle((20, 18, 100, 70), fill=6)
    for _ in range(14):
        x = rnd.randrange(24, 96); d.line((x, 20, x + rnd.randrange(-6, 6), 68), fill=5)
    for _ in range(10):
        y = rnd.randrange(22, 66); d.line((22, y, 98, y + rnd.randrange(-4, 4)), fill=5)
    for (px, py) in [(40, 34), (50, 40), (62, 46), (74, 56)]:
        d.rectangle((px, py, px + 2, py + 2), fill=7)
    d.line((40, 35, 50, 41), fill=7); d.line((50, 41, 62, 47), fill=7); d.line((62, 47, 74, 57), fill=1)
    # arquivo de aço
    d.rectangle((196, 40, 246, 124), fill=4)
    for y in range(46, 120, 18):
        d.rectangle((200, y, 242, y + 14), fill=5)
        d.rectangle((216, y + 5, 226, y + 8), fill=3)
    # piso
    d.rectangle((0, 100, W, 136), fill=9)
    dither(d, 0, 100, W, 136, 9, 8, pat=1)
    # mesa
    d.rectangle((56, 86, 192, 96), fill=8)
    d.rectangle((62, 96, 68, 130), fill=8); d.rectangle((180, 96, 186, 130), fill=8)
    # máquina de escrever
    d.rectangle((100, 74, 142, 88), fill=3)
    d.rectangle((104, 66, 138, 74), fill=2)
    d.rectangle((110, 56, 132, 67), fill=15)
    for x in range(104, 140, 4):
        d.point((x, 82), fill=5); d.point((x + 2, 85), fill=5)
    # papéis e caderno
    d.polygon([(64, 80), (90, 78), (92, 86), (66, 88)], fill=6)
    d.polygon([(150, 80), (176, 82), (174, 88), (148, 86)], fill=15)
    d.rectangle((152, 82, 170, 84), fill=12)
    # telefone
    d.rectangle((72, 72, 88, 80), fill=1)
    d.ellipse((74, 68, 86, 74), fill=1)
    return im

def brilho():
    """Reconstituição discreta do brilho no escuro, como descrito nos relatos. Não é fotografia."""
    rnd = random.Random(21)
    im, d = new()
    d.rectangle((0, 0, W, H), fill=0)
    for _ in range(120):
        d.point((rnd.randrange(W), rnd.randrange(0, 50)), fill=rnd.choice([2, 2, 3]))
    # silhuetas de sucata e muro
    d.rectangle((0, 70, W, 100), fill=2)
    for _ in range(26):
        x = rnd.randrange(-10, W)
        d.polygon([(x, 100), (x + rnd.randrange(4, 14), rnd.randrange(58, 86)), (x + rnd.randrange(16, 34), 100)], fill=rnd.choice([1, 2, 3]))
    d.rectangle((0, 100, W, H), fill=1)
    for _ in range(300):
        d.point((rnd.randrange(W), rnd.randrange(100, H)), fill=rnd.choice([1, 2]))
    # luminosidade pequena e localizada
    cx, cy = 128, 112
    for r, c in ((22, 2), (14, 4), (8, 12)):
        for y in range(cy - r // 2, cy + r // 2 + 1):
            for x in range(cx - r, cx + r + 1):
                if ((x - cx) / r) ** 2 + ((y - cy) / (r / 2)) ** 2 <= 1 and (x + y) % (2 if c != 12 else 1) == 0:
                    d.point((x, y), fill=c)
    d.ellipse((cx - 3, cy - 1, cx + 3, cy + 2), fill=12)
    d.point((cx, cy), fill=6)
    return im

def ruap19():
    """Rua P-19, outubro de 1987, vista pelo portão aberto.
    Referência de época (sem copiar): AIEA 1988, fotos 15 e 16 (ferro-velho III):
    pátio de cimento molhado, parede de reboco descascado, galpão com pneus,
    cilindros de oxiacetileno, técnicos de macacão; foto 9: fardos de papel."""
    rnd = random.Random(19)
    im, d = new()
    dither(d, 0, 0, W, 16, 12, 5, pat=1)
    d.rectangle((0, 16, W, 40), fill=12)
    # parede do galpão ao fundo: reboco ocre descascado
    d.rectangle((56, 22, 204, 104), fill=10)
    d.rectangle((52, 18, 208, 23), fill=7)
    for y in range(18, 23, 2):
        d.line((52, y, 208, y), fill=9)
    for _ in range(14):
        x = rnd.randrange(58, 196); y = rnd.randrange(24, 96)
        w = rnd.randrange(4, 14); h = rnd.randrange(3, 9)
        d.rectangle((x, y, x + w, y + h), fill=rnd.choice([11, 5, 9]))
    for _ in range(220):
        d.point((rnd.randrange(56, 204), rnd.randrange(23, 104)), fill=rnd.choice([11, 9, 5]))
    # fardos de papel empilhados junto ao galpão
    for row in range(2):
        for i in range(7):
            x = 66 + i * 15 + (row % 2) * 8 + (40 if i > 2 else 0)
            y = 41 - row * 9
            if x > 186 or (row == 1 and i in (0, 6)): continue
            d.rectangle((x, y, x + 13, y + 8), fill=rnd.choice([6, 5, 15]))
            d.line((x, y + 4, x + 13, y + 4), fill=4)
            d.line((x + 6, y, x + 6, y + 8), fill=4)
    # pátio visto pelo portão: chão de cimento molhado
    d.rectangle((110, 60, 170, 104), fill=3)
    dither(d, 110, 84, 170, 104, 3, 4, pat=1)
    for _ in range(40):
        d.point((rnd.randrange(110, 170), rnd.randrange(64, 104)), fill=rnd.choice([1, 4, 12]))
    # porta escura do galpão
    d.rectangle((122, 50, 146, 86), fill=1)
    d.rectangle((124, 52, 144, 54), fill=3)
    # pneus empilhados
    for (px, py) in ((144, 92), (145, 86), (146, 80), (113, 94)):
        d.ellipse((px, py, px + 18, py + 7), fill=1, outline=3)
        d.ellipse((px + 6, py + 2, px + 12, py + 4), fill=4)
    # cilindro de gás e mangueira
    d.rectangle((160, 64, 166, 100), fill=13)
    d.ellipse((160, 61, 166, 67), fill=13)
    d.rectangle((162, 58, 164, 61), fill=10)
    d.arc((136, 88, 166, 104), 0, 180, fill=7)
    # técnico de macacão carregando um saco
    suit(d, 132, 66)
    d.ellipse((136, 74, 148, 86), fill=4)
    # muro de blocos com portão aberto
    for (x0, x1) in ((56, 110), (170, 204)):
        d.rectangle((x0, 50, x1, 104), fill=4)
        for y in range(50, 104, 6):
            off = 0 if (y // 6) % 2 else 6
            for x in range(x0 + off, x1, 12):
                d.rectangle((x, y, min(x + 10, x1), y + 4), fill=5)
    d.rectangle((106, 46, 112, 104), fill=3)
    d.rectangle((168, 46, 174, 104), fill=3)
    # folha do portão aberta para dentro (em perspectiva)
    d.polygon([(112, 54), (124, 60), (124, 100), (112, 104)], fill=4)
    for x in range(113, 124, 3):
        d.line((x, 55 + (x - 112) // 2, x, 103 - (x - 112) // 3), fill=3)
    # fita de isolamento atravessando o vão
    for x in range(56, 204, 8):
        d.line((x, 58, x + 4, 58), fill=14); d.line((x + 4, 58, x + 8, 58), fill=1)
    # casas vizinhas
    house(d, 0, 52, 46, 104, 10, rnd=rnd)
    house(d, 208, 256, 50, 104, 10, wall=5, roof=9, rnd=rnd, door=False)
    # calçada e rua
    d.rectangle((0, 104, W, 112), fill=5)
    d.rectangle((0, 112, W, 136), fill=4)
    for _ in range(400):
        d.point((rnd.randrange(W), rnd.randrange(112, 136)), fill=rnd.choice([3, 9, 5]))
    # placa de radiação na calçada (trifólio simplificado)
    d.polygon([(186, 106), (196, 106), (191, 116)], fill=10)
    d.point((191, 109), fill=1); d.point((190, 108), fill=1); d.point((192, 108), fill=1)
    d.line((191, 116, 191, 124), fill=3)
    return im

def rua6():
    """Rua 6, Setor Norte Ferroviário, outubro de 1987.
    Referência (sem copiar): foto "Trabalho de descontaminação em área no Setor
    Norte Ferroviário" (CARA), em SES-GO, "Césio 137 - 37 anos" (2024), p. 67:
    muro de tijolo, árvore grande, casas de telha, chão de lama com pedras e
    técnicos de macacão branco. AIEA 1988, fotos 11 e 12: o lote limpo."""
    rnd = random.Random(6)
    im, d = new()
    dither(d, 0, 0, W, 24, 4, 5, pat=1)
    dither(d, 0, 24, W, 44, 5, 6, pat=1)
    d.rectangle((0, 44, W, 64), fill=6)
    # árvore grande ao centro
    d.ellipse((120, 4, 180, 52), fill=13)
    d.ellipse((132, 10, 164, 34), fill=14)
    for _ in range(120):
        x = rnd.randrange(120, 180); y = rnd.randrange(4, 52)
        if d.im.getpixel((x, y)) in (13, 14):
            d.point((x, y), fill=rnd.choice([3, 13, 14]))
    d.rectangle((147, 48, 153, 70), fill=8)
    # muro de tijolo do lote do ferro-velho
    d.rectangle((14, 50, 140, 80), fill=9)
    for y in range(50, 80, 4):
        d.line((14, y, 140, y), fill=8)
        off = 0 if (y // 4) % 2 else 5
        for x in range(14 + off, 140, 10):
            d.line((x, y, x, y + 3), fill=8)
    d.rectangle((14, 48, 140, 50), fill=11)
    # chão do lote: lama com pedras e tábuas
    d.rectangle((0, 80, 146, 108), fill=8)
    dither(d, 0, 80, 146, 108, 8, 9, pat=1)
    for _ in range(70):
        x = rnd.randrange(0, 140); y = rnd.randrange(84, 106)
        d.ellipse((x, y, x + rnd.randrange(3, 7), y + rnd.randrange(2, 4)), fill=rnd.choice([4, 3, 5]))
    for _ in range(6):
        x = rnd.randrange(10, 120); y = rnd.randrange(84, 104)
        d.line((x, y, x + 14, y + rnd.randrange(-3, 3)), fill=11)
    # técnicos de macacão (genéricos)
    for tx in (30, 48, 70, 92):
        suit(d, tx, 62 + (tx % 3), h=32)
    # casa ao lado, telha colonial, isolada com fita
    house(d, 160, 240, 58, 106, 12, rnd=rnd)
    for x in range(150, 250, 8):
        d.line((x, 80, x + 4, 80), fill=14); d.line((x + 4, 80, x + 8, 80), fill=1)
    d.line((150, 80, 150, 106), fill=3); d.line((250, 80, 250, 106), fill=3)
    d.rectangle((0, 56, 12, 80), fill=6)
    house(d, 238, 270, 62, 106, 8, wall=5, roof=7, door=False)
    # tambores junto à divisa
    for x in (124, 134):
        d.rectangle((x, 92, x + 8, 106), fill=10)
        d.line((x, 96, x + 8, 96), fill=11); d.line((x, 101, x + 8, 101), fill=11)
    # calçada e rua de terra
    d.rectangle((0, 106, W, 112), fill=5)
    d.rectangle((0, 112, W, 136), fill=9)
    for _ in range(500):
        d.point((rnd.randrange(W), rnd.randrange(112, 136)), fill=rnd.choice([8, 10, 4]))
    return im

def sacola():
    """Registro documental: o saco plástico com as peças, sobre uma cadeira no
    pátio da Vigilância Sanitária. Desenho a partir da foto de Lourisvaldo de Paula
    (reprodução de quadro no CRCN-CO/CNEN), em SES-GO, "Césio 137 - 37 anos", p. 41.
    Tons de cinza, como a fotografia."""
    rnd = random.Random(41)
    im, d = new()
    d.rectangle((0, 0, W, H), fill=4)
    for _ in range(1600):
        d.point((rnd.randrange(W), rnd.randrange(H)), fill=rnd.choice([3, 4, 5]))
    # chão
    dither(d, 0, 104, W, H, 3, 4, pat=1)
    # cadeira de metal: assento escuro, encosto curvo, pernas
    d.rectangle((40, 84, 220, 98), fill=1)
    d.line((40, 98, 220, 98), fill=5)
    d.arc((20, 20, 70, 110), 150, 260, fill=1, width=4)
    for x in (52, 200):
        d.line((x, 98, x - 4, 136), fill=1, width=3)
    d.line((60, 98, 70, 136), fill=1, width=2)
    d.point((70, 90), fill=5); d.point((180, 90), fill=5)
    # saco de ráfia/plástico trançado, com listras escuras
    d.polygon([(50, 86), (62, 40), (120, 22), (170, 18), (214, 34), (236, 70),
               (240, 110), (222, 104), (210, 86)], fill=5)
    for _ in range(900):
        x = rnd.randrange(50, 240); y = rnd.randrange(18, 110)
        if d.im.getpixel((x, y)) == 5:
            d.point((x, y), fill=rnd.choice([5, 6, 6, 4]))
    for (x0, y0, x1, y1) in ((92, 34, 150, 22), (150, 22, 168, 30), (120, 52, 214, 44),
                             (188, 40, 200, 80), (204, 46, 216, 92), (70, 60, 112, 52)):
        d.line((x0, y0, x1, y1), fill=3)
    d.line((150, 20, 174, 34), fill=6, width=2)
    return im

def visa():
    """Vigilância Sanitária, Rua 16-A, outubro de 1987.
    Referência (sem copiar): quadros de vídeo do prédio gravados depois do acidente
    (entrevista de Geraldo Guilherme da Silva; placa da Fundação Leide das Neves):
    muro alto claro, portão com pérgola, prédio branco de dois andares com janelas
    de veneziana verde, laje com beiral, guarda-corpo de metal, árvore copada.
    A placa da Fundação (1988 em diante) não aparece em 1987."""
    rnd = random.Random(16)
    im, d = new()
    dither(d, 0, 0, W, 20, 12, 5, pat=1)
    d.rectangle((0, 20, W, 60), fill=12)
    # prédio branco de dois andares
    d.rectangle((72, 20, 232, 60), fill=15)
    d.rectangle((64, 14, 240, 19), fill=15)
    d.line((64, 19, 240, 19), fill=5)
    d.line((72, 20, 232, 20), fill=4)
    for (x0, x1) in ((84, 124), (134, 174), (184, 214)):
        d.rectangle((x0, 26, x1, 40), fill=13)
        for y in range(27, 40, 2):
            d.line((x0 + 1, y, x1 - 1, y), fill=14)
        d.rectangle((x0 - 1, 25, x1 + 1, 25), fill=6)
    # guarda-corpo de metal à direita
    d.rectangle((214, 44, 240, 46), fill=4)
    for x in range(216, 240, 4):
        d.line((x, 46, x, 56), fill=4)
    d.line((76, 48, 232, 48), fill=6)
    # muro alto, claro e quente
    d.rectangle((0, 56, W, 108), fill=6)
    dither(d, 0, 56, W, 108, 6, 10, pat=1)
    d.rectangle((0, 54, W, 57), fill=15)
    dither(d, 0, 103, W, 108, 6, 5, pat=1)
    for _ in range(160):
        d.point((rnd.randrange(W), rnd.randrange(58, 106)), fill=rnd.choice([5, 10, 15]))
    # vão do portão: pátio, térreo, pérgola
    d.rectangle((112, 56, 160, 108), fill=15)
    d.rectangle((112, 92, 160, 108), fill=5)
    dither(d, 112, 100, 160, 108, 5, 6, pat=1)
    d.rectangle((118, 64, 152, 78), fill=13)
    for y in range(65, 78, 2):
        d.line((119, y, 151, y), fill=14)
    d.rectangle((110, 56, 113, 108), fill=5)
    d.rectangle((159, 56, 162, 108), fill=5)
    for x in range(110, 164, 6):
        d.line((x, 52, x + 3, 56), fill=15)
    d.line((108, 52, 166, 52), fill=4)
    # fita de isolamento atravessando o portão e o muro
    for x in range(0, W, 8):
        d.line((x, 74, x + 4, 74), fill=14); d.line((x + 4, 74, x + 8, 74), fill=1)
    # árvore copada à esquerda, sobre o muro
    for (cx, cy, r) in ((30, 24, 30), (66, 14, 22), (8, 46, 18), (96, 6, 14)):
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=13)
    for _ in range(300):
        x = rnd.randrange(0, 112); y = rnd.randrange(0, 66)
        if d.im.getpixel((x, y)) == 13:
            d.point((x, y), fill=rnd.choice([14, 3, 13]))
    d.rectangle((34, 50, 39, 56), fill=8)
    # calçada e rua
    d.rectangle((0, 108, W, 114), fill=15)
    dither(d, 0, 108, W, 114, 15, 5, pat=1)
    d.rectangle((0, 114, W, 136), fill=4)
    for _ in range(400):
        d.point((rnd.randrange(W), rnd.randrange(114, 136)), fill=rnd.choice([3, 9, 5]))
    return im

def estadio():
    """Estádio Olímpico, outubro de 1987. Ref.: FOTO-0008 (AIEA, monitoramento no estádio):
    arquibancada de concreto ao fundo, alambrado, tenda no gramado, pessoa de braços abertos."""
    rnd = random.Random(30)
    im, d = new()
    # arquibancada de concreto em degraus
    for i, y in enumerate(range(0, 54, 6)):
        d.rectangle((0, y, W, y + 5), fill=5 if i % 2 else 4)
        d.line((0, y + 5, W, y + 5), fill=3)
    for x in range(30, W, 64):
        d.rectangle((x, 0, x + 4, 54), fill=6)
    # alambrado
    d.rectangle((0, 54, W, 70), fill=4)
    for x in range(0, W, 4):
        d.line((x, 54, x + 4, 70), fill=3); d.line((x + 4, 54, x, 70), fill=3)
    d.line((0, 54, W, 54), fill=2)
    # gramado
    d.rectangle((0, 70, W, 136), fill=13)
    dither(d, 0, 70, W, 136, 13, 14, pat=1)
    # tenda grande à direita
    d.polygon([(176, 92), (214, 46), (256, 46), (256, 96)], fill=15)
    d.polygon([(176, 92), (214, 46), (222, 50), (190, 96)], fill=6)
    d.line((214, 46, 214, 100), fill=5)
    # fila ao fundo, à esquerda
    cols = [12, 7, 9, 6, 10, 3]
    for i, x in enumerate(range(8, 86, 9)):
        y = 74
        d.ellipse((x - 2, y, x + 2, y + 4), fill=9)
        d.rectangle((x - 3, y + 5, x + 3, y + 14), fill=cols[i % len(cols)])
        d.rectangle((x - 2, y + 15, x + 2, y + 22), fill=3)
    # senhora na fila (fictícia), com sacola
    x, y = 64, 74
    d.ellipse((x - 3, y, x + 3, y + 6), fill=9)
    d.polygon([(x - 5, y + 7), (x + 5, y + 7), (x + 7, y + 26), (x - 7, y + 26)], fill=7)
    d.rectangle((x + 6, y + 16, x + 11, y + 24), fill=6)
    d.line((x - 2, y + 27, x - 2, y + 34), fill=9); d.line((x + 2, y + 27, x + 2, y + 34), fill=9)
    # pessoa sendo medida, de braços abertos (de costas)
    px, py = 116, 78
    d.ellipse((px - 4, py, px + 4, py + 8), fill=1)
    d.rectangle((px - 7, py + 9, px + 7, py + 30), fill=6)
    d.line((px - 7, py + 11, px - 30, py + 18), fill=6); d.line((px - 7, py + 12, px - 30, py + 19), fill=6)
    d.line((px + 7, py + 11, px + 30, py + 18), fill=6); d.line((px + 7, py + 12, px + 30, py + 19), fill=6)
    d.rectangle((px - 6, py + 31, px + 6, py + 50), fill=5)
    d.line((px, py + 36, px, py + 50), fill=4)
    # técnico com detector, de frente
    tx, ty = 156, 76
    d.ellipse((tx - 4, ty, tx + 4, ty + 8), fill=9)
    d.line((tx - 4, ty + 3, tx + 4, ty + 3), fill=1)
    d.rectangle((tx - 7, ty + 9, tx + 7, ty + 32), fill=6)
    d.line((tx - 7, ty + 11, tx - 13, ty + 22), fill=6)
    d.rectangle((tx - 16, ty + 20, tx - 11, ty + 25), fill=3)
    d.rectangle((tx - 6, ty + 33, tx + 6, ty + 52), fill=5)
    d.line((tx, ty + 38, tx, ty + 52), fill=4)
    return im

def demolicao():
    """Rua 57, fim de 1987. Ref.: FOTO-0004 (escombros na demolição, CRCN-CO/CNEN)."""
    rnd = random.Random(1987 + 57)
    im, d = new()
    d.rectangle((0, 0, W, 64), fill=12)
    # casas ao fundo (telhados de telha, paredes caiadas)
    house(d, -10, 60, 26, 70, 14, rnd=rnd, door=False)
    house(d, 70, 170, 30, 70, 16, wall=6, roof=7, rnd=rnd, door=False)
    house(d, 180, 266, 24, 70, 14, wall=5, roof=7, rnd=rnd, door=False)
    d.ellipse((150, 30, 190, 62), fill=13)
    # escombros: terra, tijolos, telhas e ripas
    d.rectangle((0, 64, W, 136), fill=8)
    for _ in range(900):
        x, y = rnd.randrange(W), rnd.randrange(64, 136)
        d.point((x, y), fill=rnd.choice([8, 9, 9, 7, 3]))
    for _ in range(140):
        x, y = rnd.randrange(0, W), rnd.randrange(66, 132)
        w, h = rnd.randrange(4, 9), rnd.randrange(2, 4)
        d.rectangle((x, y, x + w, y + h), fill=rnd.choice([7, 7, 9, 10, 6]))
    for _ in range(40):
        x, y = rnd.randrange(0, W), rnd.randrange(60, 126)
        d.line((x, y, x + rnd.randrange(-30, 30), y + rnd.randrange(-14, 14)), fill=rnd.choice([10, 9, 11, 6]))
    # tambores metálicos à direita
    for tx in (206, 226, 216):
        ty = 92 if tx != 216 else 104
        d.rectangle((tx, ty, tx + 16, ty + 22), fill=4)
        d.line((tx, ty + 6, tx + 16, ty + 6), fill=3); d.line((tx, ty + 15, tx + 16, ty + 15), fill=3)
        d.ellipse((tx, ty - 3, tx + 16, ty + 3), fill=5)
    # máquina amarela (canto inferior esquerdo)
    d.polygon([(0, 104), (30, 96), (52, 112), (52, 136), (0, 136)], fill=10)
    d.polygon([(0, 104), (30, 96), (34, 100), (0, 110)], fill=11)
    d.ellipse((6, 118, 28, 136), fill=3)
    d.rectangle((40, 100, 46, 120), fill=11)
    return im

def abadia():
    """Abadia de Goiás, 1997. Ref.: FOTO-0010 (depósito definitivo, foto recente: monte coberto
    de grama no cerrado). Em 1997 a cobertura vegetal era provavelmente menor (reconstituição)."""
    rnd = random.Random(1997)
    im, d = new()
    # céu com nuvens
    d.rectangle((0, 0, W, 70), fill=12)
    for _ in range(10):
        cx, cy = rnd.randrange(W), rnd.randrange(4, 40)
        w = rnd.randrange(24, 60)
        d.ellipse((cx - w // 2, cy - 5, cx + w // 2, cy + 6), fill=6)
        d.ellipse((cx - w // 3, cy - 8, cx + w // 4, cy + 2), fill=15)
    # cerrado no horizonte
    d.rectangle((0, 66, W, 136), fill=9)
    for x0, r in ((40, 7), (150, 6), (200, 5)):
        d.line((x0, 70, x0, 58), fill=8)
        d.ellipse((x0 - r * 2, 50, x0 + r * 2, 60), fill=13)
    # monte do depósito, coberto de grama
    d.polygon([(20, 92), (60, 56), (200, 54), (246, 90)], fill=11)
    d.polygon([(150, 55), (200, 54), (246, 90), (170, 92)], fill=9)
    for _ in range(500):
        x, y = rnd.randrange(24, 244), rnd.randrange(55, 92)
        if im.getpixel((x, y)) in (11, 9):
            d.point((x, y), fill=rnd.choice([10, 9, 11, 14]))
    # postes de monitoramento no topo
    for x in (96, 132, 178):
        d.line((x, 56, x, 44), fill=3)
        d.point((x, 43), fill=4)
    d.line((200, 56, 228, 80), fill=5)
    # campo de cerrado seco em primeiro plano
    d.rectangle((0, 92, W, 136), fill=10)
    for _ in range(900):
        x, y = rnd.randrange(W), rnd.randrange(92, 136)
        d.line((x, y, x + rnd.choice([-1, 0, 1]), y - rnd.randrange(1, 4)), fill=rnd.choice([9, 11, 10, 8]))
    # cerca de arame em primeiro plano
    d.line((0, 112, W, 112), fill=3); d.line((0, 118, W, 118), fill=3)
    for x in range(0, W, 16):
        d.rectangle((x, 106, x + 1, 126), fill=8)
    return im

def limpeza_fv2():
    """Ilustração documental: limpeza do Ferro-velho II, Rua 6. Ref.: FOTO-0009 (AIEA, "Junkyard II on 6th Street")."""
    rnd = random.Random(62)
    im, d = new()
    d.rectangle((0, 0, W, H), fill=4)
    # telhado de telhas onduladas à esquerda
    d.polygon([(0, 0), (90, 0), (60, 70), (0, 96)], fill=5)
    for i in range(0, 100, 5):
        d.line((0, i, 90 - i // 2, max(0, i - 60)), fill=4)
    # muro e casa ao fundo
    d.rectangle((90, 0, W, 40), fill=3)
    d.rectangle((120, 4, 180, 30), fill=5)
    # entulho no chão
    for _ in range(900):
        d.point((rnd.randrange(W), rnd.randrange(30, H)), fill=rnd.choice([2, 3, 4, 8, 5]))
    for _ in range(30):
        x, y = rnd.randrange(W), rnd.randrange(40, H)
        d.polygon([(x, y), (x + rnd.randrange(6, 24), y + rnd.randrange(-4, 5)), (x + rnd.randrange(3, 14), y + rnd.randrange(4, 10))],
                  fill=rnd.choice([1, 2, 3]))
    # estrutura metálica (vigas)
    for x0 in (70, 96, 122):
        d.line((x0, 136, x0 + 60, 0), fill=6)
    d.line((60, 80, 200, 70), fill=6)
    # caçamba preta
    d.rectangle((176, 70, 212, 94), fill=1)
    d.rectangle((178, 72, 210, 76), fill=3)
    # tambor
    d.rectangle((210, 98, 226, 122), fill=5)
    d.ellipse((210, 95, 226, 101), fill=6)
    # técnicos de macacão branco (genéricos)
    for (tx, ty) in ((60, 20), (200, 46), (34, 110), (122, 108)):
        d.ellipse((tx - 3, ty, tx + 3, ty + 6), fill=15)
        d.rectangle((tx - 5, ty + 7, tx + 5, ty + 22), fill=15)
        d.rectangle((tx - 4, ty + 23, tx + 4, ty + 34), fill=6)
        d.point((tx, ty + 3), fill=3)
    return im

SCENES = {"title": title, "igr_ext": igr_ext, "igr_int": igr_int, "rua57": rua57, "involucro": involucro, "rua26a": rua26a, "redacao": redacao, "brilho": brilho, "ruap19": ruap19, "rua6": rua6, "visa": visa, "estadio": estadio, "demolicao": demolicao, "abadia": abadia, "limpeza_fv2": limpeza_fv2, "sacola": sacola}

if __name__ == "__main__":
    import os, sys
    out = sys.argv[1] if len(sys.argv) > 1 else "art"
    os.makedirs(out, exist_ok=True)
    for k, f in SCENES.items():
        im = f()
        im.save(os.path.join(out, k + ".png"))
        im.resize((W * 3, H * 3), Image.NEAREST).save(os.path.join(out, k + "_x3.png"))
