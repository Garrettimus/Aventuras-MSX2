# -*- coding: utf-8 -*-
"""Roteiro técnico do Capítulo 1 — O equipamento abandonado.

Dados independentes de plataforma. O compilador (tools/build.py) transforma
este arquivo em tabelas para cada motor (MSX2 agora; Spectrum/C64/Apple II depois).

Categorias (Documento-mestre, 2.1):
  [FATO]     fato documentado, com fonte
  [DIVERG]   fontes divergem
  [RECONST]  reconstituição visual/espacial
  [FICÇÃO]   criado para conduzir a narrativa
Marcadores no texto: {F} {D} {R} {X}  -> etiqueta colorida.

Posição de Helena na cronologia (decisão de 05/12/2026):
  A investigação é retrospectiva: Helena visita os locais a partir de outubro
  de 1987, quando os fatos já podem ser reconstruídos por documentos,
  fotografias e depoimentos.
  1. Helena não presencia a retirada do equipamento nem a violação da blindagem.
  2. O equipamento não aparece intacto na sala, como se aguardasse a retirada.
  3. As informações sobre setembro chegam por registros posteriores; Helena
     nunca é testemunha do que não presenciou.
  Os locais (inclusive a Rua 57) são lugares de memória e investigação, não
  reconstituições de visitas fictícias anteriores ao acidente.
"""

# --- Flags -----------------------------------------------------------------
FLAGS = [
    "RELATO",
    "FACHADA",      # examinou a fachada
    "DOC1",         # consultou a Ficha 1
    "MORADOR",      # conversou com o morador
    "ENTRADA",      # entrada liberada
    "FOTO",         # fotografou a fachada
    "VAZIO",        # examinou o lugar do equipamento
    "DOC2",         # consultou a Ficha 2
    "RUA57",        # Rua 57 liberada no mapa
    "CHEGOU_INT",   # já entrou no interior
    "CHEGOU_EXT",   # já chegou ao exterior
]

IMAGES = []   # ilustrações documentais (não são salas)

VERBS = ["IR", "EXAMINAR", "CONVERSAR", "PEGAR", "USAR", "CONSULTAR"]

# Itens de inventário (Documento-mestre 10.1)
ITEMS = [
    ("CADERNO", "Caderno de anotações"),
    ("CAMERA",  "Câmera fotográfica"),
    ("CRACHA",  "Crachá de imprensa"),
    ("MAPA",    "Mapa de Goiânia"),
]

# --- Textos de abertura ----------------------------------------------------
START_ROOM = "IGR_EXT"
UI = {"DATA": "OUT/1987", "MAPA_T": "MAPA DE GOIÂNIA (esquemático)",
      "CREDITO": "Cenário provisório. Ref.: CRCN-CO/CNEN"}

TITLE_LINES = [
    "O PERIGO INVISÍVEL",
    "Goiânia, 1987",
    "",
    "Adventure histórico em 7 capítulos",
    "(c) 2026 - Garrettimus e I.A.",
]

PROLOGUE = [
    # Aviso editorial
    "Este jogo reconstrói um acidente real. Quatro pessoas morreram em "
    "decorrência da contaminação e centenas foram atingidas.",

    "Cada informação vem marcada:\n"
    "{F} documentado, com fonte\n"
    "{D} as fontes discordam\n"
    "{R} reconstituição\n"
    "{X} criado para a narrativa",

    "Os cenários são ilustrações próprias, feitas a partir de fotografias "
    "de referência. Não são fotografias nem registros literais.",

    # Apresentação do protagonista
    "Goiânia, outubro de 1987.\n"
    "Desde 29 de setembro, a cidade sabe que uma fonte radioativa circulou "
    "por casas e ferros-velhos.",

    "{X} Você é Helena Prado, repórter de um jornal da cidade. Helena e o "
    "jornal não existiram.",

    "{X} Sua pauta: reconstruir o caminho do material desde a origem, com "
    "documentos e visitas aos locais. Sem pôr na boca de ninguém palavras "
    "que não estejam registradas.",
]

# --- Documentos (CONSULTAR) ------------------------------------------------
DOCS = {
    "DOC1": ("FICHA 1 - O INSTITUTO (IGR)",
        "{F} 1971: o IGR passa a operar na Avenida Paranaíba, região "
        "central de Goiânia.\n"
        "{F} 1985: o instituto muda de endereço. Um equipamento de "
        "radioterapia permanece em sala remanescente, sem segurança "
        "adequada.\n"
        "{D} Uma dissertação da UFG (Santos, 2017) situa a venda do imóvel "
        "em 1984; as fontes oficiais citam a mudança em 1985.\n"
        "{F} O prédio foi parcialmente demolido. Algumas dependências "
        "continuaram de pé.\n"
        "{F} No equipamento havia uma fonte de césio-137 na forma de "
        "cloreto de césio: cerca de 93 a 100 g, conforme a fonte; "
        "atividade inicial de 50,9 TBq.\n"
        "Não foi um acidente de usina nuclear. Foi um acidente "
        "radiológico com uma fonte de uso médico.\n"
        "Fontes: Gov. de Goiás; MPF; AIEA; Santos (UFG, 2017). Datas a "
        "conferir nas fontes "
        "primárias.\n"
        "Ficha montada para o jogo a partir das fontes. Não reproduz um "
        "documento de 1987."),
    "DOC2": ("FICHA 2 - A RETIRADA",
        "{F} Roberto Santos Alves e Wagner Mota Pereira retiraram parte "
        "do equipamento do antigo IGR. Sabiam que havia chumbo no "
        "aparelho, que poderia ser vendido como sucata.\n"
        "{D} Data: fontes do Governo de Goiás indicam tentativas de "
        "retirada entre 10 e 13 de setembro de 1987. O MPF usa 13/9 como "
        "data de referência.\n"
        "{F} As peças foram levadas em um carrinho de mão até a casa de "
        "Roberto, na Rua 57, Setor Central.\n"
        "{D} A desmontagem e a violação da proteção da fonte aparecem em "
        "sequências diferentes conforme o relato.\n"
        "Fontes: Gov. de Goiás; MPF, linha do tempo.\n"
        "Ficha montada para o jogo a partir das fontes. Não reproduz um "
        "documento de 1987."),
    "RELATO": ("RELATO DE ROBERTO SANTOS ALVES",
        "{F} Décadas depois, numa exposição sobre o acidente, Roberto "
        "contou como foi a retirada.\n"
        "{F} Ele diz que não arrombou portas nem janelas: o lugar estava "
        "abandonado.\n"
        "{F} Era fim de tarde, com muito sol. A peça pesava tanto que o "
        "carrinho de mão entortou.\n"
        "{F} O trajeto, nas palavras dele: passaram pela porta do Estádio "
        "Olímpico, desceram abaixo da Avenida Oeste e seguiram pelas ruas "
        "55 e 80 até a casa, na Rua 57.\n"
        "{F} Foi lá, segundo Roberto, que a peça foi aberta.\n"
        "É um depoimento dado muitos anos depois. A memória de quem viveu "
        "o fato é um registro importante, mas pode divergir de outros "
        "documentos.\n"
        "Fonte: exposição Mãos de Césio 137, citada em SES-GO, Césio 137 - "
        "37 anos (2024)."),
}

# --- Notas do caderno ------------------------------------------------------
NOTES = {
    "N_LOCAL":  "{F} Antigo IGR: Avenida Paranaíba, Setor Central.",
    "N_FACH":   "{R} Restam paredes ocre, aberturas sem portas e mato alto.",
    "N_FOTO":   "{X} Fotografei o que resta do imóvel.",
    "N_1971":   "{F} 1971: IGR passa a operar na Av. Paranaíba.",
    "N_1985":   "{F} 1985: IGR muda; equipamento fica no imóvel.",
    "N_CS":     "{F} Fonte de césio-137 (cloreto de césio), cerca de 93 a 100 g.",
    "N_MOR":    "{X} Morador: imóvel abandonado desde a mudança.",
    "N_VAZIO":  "{F} O equipamento não está mais no imóvel.",
    "N_RET":    "{F} Roberto S. Alves e Wagner M. Pereira retiram parte do equipamento.",
    "N_DATA":   "{D} Retirada: 10 a 13/9 (Gov. GO) ou 13/9 (MPF).",
    "N_R57":    "{F} Destino: casa de Roberto, Rua 57, em carrinho de mão.",
    "N_ROBERTO": "{F} Roberto, anos depois: o carrinho entortou; o caminho passou pelo Estádio Olímpico.",
    "N_SEQ":    "{D} A sequência da desmontagem varia entre relatos.",
    "N_SALA":   "{F} Sala do aparelho identificada em foto (Assoc. das Vítimas, s/d).",
    "N_VENDA":  "{D} Venda do imóvel em 1984 (Santos, 2017) x mudança em 1985.",
    "N_FAIXA":  "{R} Na sala: faixa clara com furos na parede. Origem não identificada.",
}

# --- Respostas padrão por verbo -------------------------------------------
DEFAULTS = {
    "EXAMINAR":  "Nada que mereça anotação.",
    "CONVERSAR": "Não há com quem conversar ali.",
    "PEGAR":     "Não há motivo para levar isso.",
    "USAR":      "Isso não ajuda agora.",
    "CONSULTAR": "Nenhum registro sobre isso na sua pasta.",
}

# --- Localidades -----------------------------------------------------------
# Hotspots: (id, nome, x, y, w, h)   área de cenário = 256 x 136
ROOMS = {
    "IGR_EXT": {
        "name": "Antigo IGR - Av. Paranaíba",
        "scene": "igr_ext",
        "hotspots": [
            ("PAREDE",  "paredes do antigo IGR", 64, 40, 120, 60),
            ("ABERTURA","abertura grande", 150, 52, 50, 50),
            ("JANELA",  "janela pequena", 66, 54, 14, 14),
            ("MATO",    "mato alto", 0, 92, 256, 44),
            ("PREDIO",  "prédio ao fundo", 0, 0, 40, 70),
            ("MORADOR", "morador", 214, 64, 20, 50),
        ],
    },
    "IGR_INT": {
        "name": "Sala remanescente",
        "scene": "igr_int",
        "hotspots": [
            ("LOCAL",   "lugar do equipamento", 110, 104, 100, 14),
            ("FAIXA",   "faixa clara na parede", 132, 40, 28, 64),
            ("PAREDES", "paredes", 60, 34, 60, 60),
            ("ENTULHO", "laje e entulho", 0, 104, 90, 32),
            ("LUZ",     "luz à esquerda", 0, 46, 30, 16),
            ("SAIDA",   "saída", 228, 20, 28, 100),
        ],
    },
}

# --- Mapa (Documento-mestre 13) -------------------------------------------
# (id, nome, flag que libera ou None, destino: sala | "FIM" | None)
MAP = [
    ("RED",   "Redação do jornal (ficção)",  "REDACAO", "REDACAO"),
    ("IGR",   "Antigo IGR, Av. Paranaíba",   None,    "IGR_EXT"),
    ("R57",   "Rua 57 - casa de Roberto",    "RUA57", "RUA57"),
    ("FV1",   "Ferro-velho, Rua 26-A",       "RUA26A", "RUA26A"),
    ("FV2",   "Ferro-velho, Rua P-19",       "RUAP19", "RUAP19"),
    ("FV3",   "Ferro-velho de Ivo, Rua 6",   "RUA6", "RUA6"),
    ("RIV",   "Casa de Ivo, Rua 6",          "RUA6", "RUA6"),
    ("VS",    "Vigilância Sanitária",        "VIGILANCIA", "VISA"),
    ("EST",   "Estádio Olímpico",            "ESTADIO", "ESTADIO"),
    ("DEM",   "Rua 57 - fim de 1987",        "DEMOLICAO", "DEMOL"),
    ("ABA",   "Abadia de Goiás (1997)",      "ABADIA", "ABADIA"),
    ("R97",   "Redação - 1997",              "R97", "REDACAO97"),
]

END_TEXT = (
    "FIM DO PROTÓTIPO\n\n"
    "Capítulo 7 - O legado\n"
    "Abadia de Goiás e a memória do acidente.\n\n"
    "Em produção."
)

# --- Regras ----------------------------------------------------------------
# Cada regra: dict com
#   room, hot, verb, item(opc), req[](flags exigidas), forbid[](flags proibidas)
#   set[], notes[], text, doc, go, special
# A primeira regra que casa é executada.  verb "ENTRAR" = ao chegar na sala.
R = []
def rule(**k): R.append(k)

# Chegada
rule(room="IGR_EXT", verb="ENTRAR", forbid=["CHEGOU_EXT"], set=["CHEGOU_EXT"],
     notes=["N_LOCAL"],
     text="Avenida Paranaíba. Aqui funcionou o Instituto Goiano de "
          "Radioterapia. Restam paredes de pé no meio do mato.\f"
          "Setas para cima e para baixo escolhem. Direita ou ESPAÇO "
          "confirma. Esquerda volta à lista de verbos.\f"
          "Na lista de verbos, ESC ou o botão B abre o menu para salvar o "
          "jogo no disquete.")
rule(room="IGR_INT", verb="ENTRAR", forbid=["CHEGOU_INT"], set=["CHEGOU_INT"],
     text="{R} Uma das dependências que ficaram de pé. Paredes claras, "
          "piso coberto de entulho.")

# --- Exterior
rule(room="IGR_EXT", hot="PAREDE", verb="EXAMINAR", set=["FACHADA"], notes=["N_FACH"],
     text="{R} Paredes pintadas de ocre, descascadas. As aberturas não têm "
          "mais portas nem janelas. O mato cresceu até a altura do peito.")
rule(room="IGR_EXT", hot="PAREDE", verb="CONSULTAR", set=["DOC1"],
     notes=["N_1971", "N_1985", "N_VENDA", "N_CS"], doc="DOC1",
     text="Você guarda a ficha. O equipamento ficou numa sala que "
          "sobrou do prédio.")
rule(room="IGR_EXT", hot="PAREDE", verb="USAR", item="CAMERA", set=["FOTO"],
     notes=["N_FOTO"], text="Você fotografa o que restou do imóvel.")
rule(room="IGR_EXT", hot="ABERTURA", verb="CONSULTAR", set=["DOC1"],
     notes=["N_1971", "N_1985", "N_VENDA", "N_CS"], doc="DOC1",
     text="Você guarda a ficha. O equipamento ficou numa sala que "
          "sobrou do prédio.")
rule(room="IGR_EXT", hot="ABERTURA", verb="USAR", item="CAMERA", set=["FOTO"],
     notes=["N_FOTO"], text="Você fotografa o que restou do imóvel.")

rule(room="IGR_EXT", hot="ABERTURA", verb="EXAMINAR", req=["ENTRADA"],
     text="A abertura dá para a sala que ficou de pé. Dá para entrar.")
rule(room="IGR_EXT", hot="ABERTURA", verb="EXAMINAR", req=["DOC1", "MORADOR"],
     set=["ENTRADA"],
     text="A abertura maior dá para uma das salas que ficaram de pé. "
          "Pela ficha, foi numa sala assim que o equipamento ficou.\f"
          "Entrada liberada. Use IR para entrar.")
rule(room="IGR_EXT", hot="ABERTURA", verb="EXAMINAR", req=["DOC1"],
     text="Lá dentro está escuro. Antes de entrar, convém saber se "
          "alguém da vizinhança conhece o lugar.")
rule(room="IGR_EXT", hot="ABERTURA", verb="EXAMINAR",
     text="Uma abertura larga, sem porta. Antes de entrar, convém rever o "
          "que se sabe sobre o imóvel (CONSULTAR).")
rule(room="IGR_EXT", hot="ABERTURA", verb="IR", req=["ENTRADA"], go="IGR_INT")
rule(room="IGR_EXT", hot="ABERTURA", verb="IR",
     text="Ainda não. Examine a abertura primeiro.")

rule(room="IGR_EXT", hot="JANELA", verb="EXAMINAR",
     text="{R} Um vão quadrado no alto da parede. Só se vê escuro.")
rule(room="IGR_EXT", hot="MATO", verb="EXAMINAR",
     text="{R} Capim alto e terra revolvida. Ninguém cuida do terreno há "
          "tempo.")
rule(room="IGR_EXT", hot="MATO", verb="PEGAR",
     text="Nada aqui deve sair do lugar.")
rule(room="IGR_EXT", hot="PREDIO", verb="EXAMINAR",
     text="{R} Um prédio alto ao fundo. A cidade cresceu em volta do "
          "terreno abandonado.")

rule(room="IGR_EXT", hot="MORADOR", verb="EXAMINAR",
     text="{X} Um morador da rua. Personagem fictício.")
rule(room="IGR_EXT", hot="MORADOR", verb="CONVERSAR", req=["MORADOR"],
     text="{X} Morador: - Já falei o que sei, moça.")
rule(room="IGR_EXT", hot="MORADOR", verb="CONVERSAR", set=["MORADOR"],
     notes=["N_MOR"],
     text="{X} Morador: - O instituto? Saiu daqui faz uns dois anos. "
          "Derrubaram uma parte e largaram o resto.\f"
          "{X} - Agora todo mundo vem perguntar. Eu não sei de mais nada.\f"
          "{X} - Se quer ver, a entrada é pela abertura grande. Mas eu não "
          "entro aí.")
rule(room="IGR_EXT", hot="MORADOR", verb="USAR", item="CRACHA",
     text="{X} Morador: - Imprensa, é? Pode perguntar.")
rule(room="IGR_EXT", hot="MORADOR", verb="USAR", item="CAMERA",
     text="Você não fotografa quem não pediu para ser fotografado.")

# --- Interior
rule(room="IGR_INT", hot="LOCAL", verb="EXAMINAR", set=["VAZIO"],
     notes=["N_VAZIO", "N_SALA"],
     text="{F} Uma fotografia da Associação das Vítimas do Césio 137 "
          "identifica esta como a sala onde se encontrava o aparelho. Data da "
          "foto não informada.\f"
          "Agora não há nada aqui.\f"
          "Para saber o que aconteceu, CONSULTAR os registros.")
rule(room="IGR_INT", hot="LOCAL", verb="CONSULTAR", req=["VAZIO"],
     set=["DOC2", "RUA57"], notes=["N_RET", "N_DATA", "N_R57", "N_SEQ"],
     doc="DOC2",
     text="O equipamento foi retirado do imóvel. Os registros apontam "
          "para a Rua 57.\f"
          "Mapa atualizado. Abra o MAPA para seguir a investigação.")
rule(room="IGR_INT", hot="LOCAL", verb="CONSULTAR",
     text="Primeiro, observe o lugar (EXAMINAR).")
rule(room="IGR_INT", hot="LOCAL", verb="USAR", item="CAMERA",
     text="Você fotografa o espaço vazio.")
rule(room="IGR_INT", hot="PAREDES", verb="EXAMINAR",
     text="{R} Paredes claras, manchadas. Uma marca escura desce do alto "
          "até o chão.")
rule(room="IGR_INT", hot="FAIXA", verb="EXAMINAR", notes=["N_FAIXA"],
     text="{R} Uma faixa mais clara na parede, do chão até perto do teto, "
          "com furos e marcas. Algo esteve preso ali.\f"
          "A fotografia de referência não diz o que era. O jogo não vai "
          "inventar.")
rule(room="IGR_INT", hot="FAIXA", verb="USAR", item="CAMERA",
     text="Você fotografa a faixa e os furos na parede.")
rule(room="IGR_INT", hot="ENTULHO", verb="EXAMINAR",
     text="{R} Uma laje de concreto caída e entulho da demolição parcial.")
rule(room="IGR_INT", hot="ENTULHO", verb="PEGAR",
     text="Não. Nada deste lugar vira lembrança.")
rule(room="IGR_INT", hot="LUZ", verb="EXAMINAR",
     text="{R} Luz entra por uma abertura fora de vista, à esquerda.")
rule(room="IGR_INT", hot="SAIDA", verb="EXAMINAR", req=["DOC2"],
     text="A saída para o terreno. Por aqui a peça deixou o prédio, num "
          "carrinho de mão. Há um relato de quem a levou (CONSULTAR).")
rule(room="IGR_INT", hot="SAIDA", verb="EXAMINAR",
     text="A saída para o terreno.")
rule(room="IGR_INT", hot="SAIDA", verb="CONSULTAR", req=["DOC2"],
     set=["RELATO"], notes=["N_ROBERTO"], doc="RELATO",
     text="Helena anota o caminho. A peça atravessou a cidade em plena "
          "luz do dia, sem que ninguém soubesse o que era.")
rule(room="IGR_INT", hot="SAIDA", verb="CONSULTAR",
     text="Antes, é preciso saber quem retirou a peça e para onde ela "
          "foi (CONSULTAR o local da sala).")
rule(room="IGR_INT", hot="SAIDA", verb="IR", go="IGR_EXT")

# --- Inventário (room = "INV")
rule(room="INV", hot="CADERNO", verb="EXAMINAR",
     text="Seu caderno. As anotações ficam em CADERNO.")
rule(room="INV", hot="CADERNO", verb="CONSULTAR", special="CADERNO")
rule(room="INV", hot="CADERNO", verb="IR", special="CADERNO")
rule(room="INV", hot="CAMERA", verb="EXAMINAR",
     text="Câmera com filme. Para fotografar: USAR, câmera, e depois o "
          "objeto.")
rule(room="INV", hot="CAMERA", verb="USAR", special="SELECT")
rule(room="INV", hot="CRACHA", verb="EXAMINAR",
     text="{X} Crachá de imprensa: Helena Prado, repórter.")
rule(room="INV", hot="CRACHA", verb="USAR", special="SELECT")
rule(room="INV", hot="MAPA", verb="EXAMINAR",
     text="Mapa de Goiânia, para marcar os locais. Use o verbo MAPA.")
rule(room="INV", hot="MAPA", verb="CONSULTAR", special="MAPA")
rule(room="INV", hot="MAPA", verb="IR", special="MAPA")
import os as _os, re as _re
CAP_START = {1: 0}   # índice da primeira regra de cada capítulo (para as senhas)
for _n, _cap in enumerate(("cap2.py", "cap3.py", "cap4.py", "cap5.py", "cap6.py", "cap7.py"), start=2):
    CAP_START[_n] = len(R)
    exec(open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), _cap), encoding="utf-8").read())

PASSWORDS = {}   # versão em disquete: o jogo é salvo no disco
RULES = R
