# -*- coding: utf-8 -*-
"""Roteiro de O FANTOMA (interior de São Paulo, junho de 1968).

Inspirado em "The Statement of Randolph Carter" (H. P. Lovecraft, 1920) e com
os personagens Eliot Coverlaft e Richard, do conto "Linha por Linha", de
M. V. Garrett. Lugar, pessoas e vítimas do sanatório são fictícios; as fichas
trazem fatos documentados, com fontes.

Etiquetas: {F} FATO, {D} DIVERG, {R} RECONST, {X} FICÇÃO.
"""

VERBS = ["IR", "EXAMINAR", "CONVERSAR", "PEGAR", "USAR", "CONSULTAR"]
ITEMS = [
    ("CADERNO", "Caderno de anotações"),
    ("MAPA",    "Mapa de Bom Jesus"),
    ("LIVRO",   "Livro de remessa", "LIVRO"),
]
IMAGES = ["fantoma_perto", "ultima"]
START_ROOM = "VILA"

UI = {
    "DATA": "JUN/1968",
    "MAPA_T": "MAPA - BOM JESUS DA SERRA",
    "CRED_T": "Ficção com fatos documentados",
    "CRED_CONTOS": "Personagens: M. V. Garrett",
}

TITLE_LINES = [
    "O FANTOMA",
    "Interior de São Paulo, 1968",
    "",
    "Adventure de horror em 5 capítulos",
    "(c) 2026 - Garrettimus e I.A.",
]

PROLOGUE = [
    "Este jogo é ficção. O sanatório, a cidade e as pessoas de 1968 não "
    "existiram.\nCada informação vem marcada:\n"
    "{F} documentado, com fonte\n{D} as versões divergem\n"
    "{R} reconstituição\n{X} criado para a narrativa",

    "Os fatos sobre telefoto, fantomas de radioterapia e hospitais "
    "psiquiátricos seguem fontes públicas. A história é inspirada em \"The "
    "Statement of Randolph Carter\", de H. P. Lovecraft (1920).",

    "{X} ...Eu fiquei em cima, com o telefone e o receptor. Ele desceu. As "
    "fotos chegavam devagar, linha por linha, e cada uma dizia que ele "
    "tinha razão. Até a última.",

    "{X} Junho de 1968. Bom Jesus da Serra, interior de São Paulo. O velho "
    "sanatório, fechado há dois anos, vai ser demolido. Na cidade, todos "
    "falam do Fantoma.",

    "{X} Você é Ricardo, operador de telefoto do jornal da região. O jornal "
    "contratou um físico para desmentir a lenda de uma vez por todas. Ele "
    "insiste em chamar você de Richard.",
]

DOCS = {
    "DOC_TELEFOTO": ("FICHA 1 - A TELEFOTO",
        "{F} Desde 1950, maletas portáteis de transmissão de fotos eram "
        "equipamento básico dos repórteres fotográficos. Por ondas curtas e "
        "com tempo bom, uma foto levava uns 12 minutos.\n"
        "{F} A cópia gira num tambor; um feixe de luz lê a foto linha por "
        "linha, e o claro e o escuro viram som.\n"
        "{F} Um manual de fac-símile da época descreve uma portadora de "
        "áudio de 1.800 ciclos, em AM, com o tambor dando uma volta por "
        "segundo.\n"
        "{F} Em 1959 a Polaroid lançou o filme instantâneo Type 47, de ASA "
        "3.000: fotos em preto e branco em interiores, sem flash.\n"
        "{X} O jornal tem um receptor; o físico levará a câmera instantânea e "
        "o transmissor, ligados ao fio do telefone de campanha.\n"
        "Fontes: Google Arts & Culture (DPA/Muirhead); manual TM 11-2258; "
        "Harvard Business School (Polaroid)."),
    "DOC_FANTOMA": ("FICHA 2 - O FANTOMA",
        "{F} Fantoma (em inglês, phantom) é um objeto usado para calibração e "
        "controle de qualidade em raios X, tomografia e radioterapia. Imita o "
        "corpo humano e permite verificar a dose de radiação.\n"
        "{F} O fantoma antropomórfico RANDO foi construído e descrito por "
        "Alderson e colegas em 1962.\n"
        "{F} Ele é um esqueleto humano envolto numa borracha sintética que "
        "atenua a radiação como o tecido humano.\n"
        "{F} Vem cortado na horizontal em fatias de 2,5 cm, com furos onde se "
        "põem os dosímetros.\n"
        "{F} Versões posteriores trocaram o osso verdadeiro por material "
        "equivalente.\n"
        "Fontes: Wikipedia (Fantoma); DeWerd e Kissick, The Phantoms of "
        "Medical and Health Physics; arXiv 2005.03508; RSD."),
    "DOC_CORPOS": ("FICHA 3 - OS CORPOS SEM NOME",
        "{F} Em hospitais psiquiátricos superlotados, muitos internos morriam "
        "sem família que reclamasse o corpo.\n"
        "{F} No Juquery, em Franco da Rocha, os internos passaram de 7.099 em "
        "1957 para 14.438 em 1968.\n"
        "{F} Do Hospital Colônia de Barbacena (MG), 1.853 corpos de internos "
        "foram comercializados para escolas da área da saúde, para aulas de "
        "anatomia.\n"
        "{F} Movimentos da luta antimanicomial pedem reparação a pelo menos 15 "
        "instituições de MG, RJ e SP que receberam esses cadáveres. Em 2026, "
        "UFMG e UFJF pediram desculpas publicamente.\n"
        "{X} O Sanatório de Bom Jesus da Serra é fictício. Os nomes do livro, "
        "também.\n"
        "Fontes: Redalyc; Agência Brasil; UFJF; MPF."),
    "DOC_COBALTO": ("FICHA 4 - A BOMBA DE COBALTO",
        "{F} A partir dos anos 1950, o cobalto-60 passou a ser muito usado em "
        "aparelhos de radioterapia que dirigem um feixe de raios gama ao "
        "tumor.\n"
        "{F} O primeiro tratamento de câncer com cobalto-60 foi feito em 27 de "
        "outubro de 1951, em London, no Canadá.\n"
        "{F} Em São Paulo, o setor de radioterapia do Hospital Alemão Oswaldo "
        "Cruz foi construído nos anos 1960 e começou com cobalto-60.\n"
        "{X} O anexo do sanatório teve uma unidade de cobalto. A fonte foi "
        "retirada quando ele fechou. Assim diz o inventário.\n"
        "Fontes: Wikipedia (Cobalt therapy); Western University; Varian."),
    "MEMORIA": ("O FANTOMA",
        "Ficção. Os fatos marcados {F} vêm de fontes públicas, citadas em "
        "cada ficha.\n\n"
        "Em memória das pessoas que morreram internadas em hospitais "
        "psiquiátricos brasileiros, muitas delas sem nome.\n\n"
        "Inspirado em \"The Statement of Randolph Carter\" (1920), de H. P. "
        "Lovecraft.\nPersonagens Eliot Coverlaft e Richard: conto \"Linha "
        "por Linha\", de M. V. Garrett.\n\n"
        "Roteiro, motor e cenários: Garrettimus e I.A.\n\n"
        "(c) 2026 - Garrettimus"),
}

NOTES = {
    # lendas
    "L_GRITOS": "{D} Lenda: gritos à noite, vindos de todos os pavilhões.",
    "L_LUZ":    "{D} Lenda: uma luz que anda pelos pavilhões de madrugada.",
    "L_HOMEM":  "{D} Lenda: um homem em fatias que anda. \"É homem de verdade.\"",
    "L_CONTA":  "{D} Lenda: ele conta os vivos e volta para buscar.",
    "N_ELIOT":  "{X} Eliot Coverlaft: físico inglês. Despreza os relatos.",
    # cap 1
    "N_TELE":   "{F} Telefoto: o claro e o escuro viram tom, linha por linha.",
    "N_PLANTA": "{X} Planta: tubulação das caldeiras passa sob os pavilhões.",
    "N_ARQ":    "{X} Arquivo: prontuários e óbitos. Falta um livro.",
    "N_FECHOU": "{X} Sanatório fechado em 1966. Demolição marcada.",
    # cap 2
    "N_CHAMINE": "{X} A chaminé das caldeiras está quebrada no alto.",
    "DESM1":    "{X} Desmentido: os gritos são o vento silvando nos canos.",
    "N_TREM":   "{X} Horário: trem noturno passa às 23h10, rente ao muro.",
    "DESM2":    "{X} Desmentido: a luz é o farol do trem nas janelas.",
    "N_CAMAS":  "{X} Enfermaria: 80 camas onde cabiam 30.",
    # cap 3
    "N_LIVRO":  "{X} Livro de remessa: corpos enviados à faculdade.",
    "N_NUMEROS": "{X} Etiquetas com números, não nomes.",
    "N_0731":   "{X} Remessa 0731: Sebastião R., interno. Destino: o Anexo.",
    "N_DESPREZO": "{X} Eliot: \"Indigentes servem à ciência, Richard.\"",
    "N_AVISO":  "{X} Aviso: Anexo de Radiologia, no subsolo. Acesso restrito.",
    # cap 4
    "N_PLACA":  "{X} Placa no subsolo: Perigo - Radiação.",
    "N_FONTE":  "{X} A bomba de cobalto está sem a fonte. Retirada em 1966.",
    "N_FANTOMA": "{X} Na mesa, um fantoma em fatias. Borracha e osso.",
    "N_MONTAGEM": "{X} Inventário: fantoma montado ali, sobre a remessa 0731.",
    "N_SEBASTIAO": "{X} O esqueleto do fantoma é de Sebastião R.",
    "N_33":     "{X} Inventário: 33 fatias. Na mesa: 34.",
    # cap 5
    "N_SILENCIO": "{X} Eliot parou de falar. As fotos continuam chegando.",
    "N_MESA":   "{X} A mesa da outra sala também tem marcas de fatias.",
    "N_ARRASTE": "{X} Marcas no chão: algo foi arrastado. Ou andou.",
}

DEFAULTS = {
    "EXAMINAR":  "Nada que mereça anotação.",
    "CONVERSAR": "Não há com quem conversar ali.",
    "PEGAR":     "Não há motivo para levar isso.",
    "USAR":      "Isso não ajuda agora.",
    "CONSULTAR": "Nada sobre isso nos papéis.",
}

FIO = ("FIO", "telefone de campanha", 2, 116, 16, 12)
ARQ = ("ARQUIVO", "caixas do arquivo", 20, 116, 16, 12)

ROOMS = {
    # ---------------- Ricardo, na cidade e na casa do zelador
    "VILA": {"name": "Bom Jesus - a praça", "scene": "vila", "date": "14/06/68",
        "hotspots": [
            ("LAVADEIRA", "lavadeira, no tanque", 12, 84, 50, 30),
            ("COVEIRO",   "coveiro, no cemitério", 70, 56, 50, 40),
            ("ATENDENTE", "ex-atendente, no bar", 128, 60, 50, 44),
            ("CARRO",     "o carro do jornal", 182, 90, 70, 30),
            ("SANAT",     "sanatório, no morro", 190, 14, 60, 34),
        ]},
    "PORTAO": {"name": "Casa do zelador", "scene": "portao", "date": "14/06/68",
        "hotspots": [
            ("RECEPTOR", "receptor de telefoto", 20, 60, 70, 40),
            ("PLANTA",   "planta do sanatório", 100, 16, 56, 34),
            ("JANELA",   "janela, o sanatório", 170, 16, 70, 44),
            ("PORTAO_G", "portão do sanatório", 196, 66, 56, 50),
            FIO, ARQ,
        ]},
    # ---------------- o que Eliot fotografa
    "ENTRADA": {"name": "Sanatório - portaria", "scene": "entrada", "date": "14/06/68",
        "hotspots": [
            ("BALCAO", "balcão da portaria", 30, 70, 90, 30),
            ("CORR",   "corredor dos pavilhões", 140, 30, 50, 70),
            ("PORTA_C", "porta das caldeiras", 206, 40, 40, 66),
            FIO, ARQ,
        ]},
    "CALDEIRAS": {"name": "Casa das caldeiras", "scene": "caldeiras", "date": "14/06/68",
        "hotspots": [
            ("CALDEIRA", "caldeira", 20, 40, 100, 70),
            ("CANOS",    "canos no chão", 120, 96, 120, 20),
            ("CHAMINE",  "chaminé", 150, 8, 40, 60),
            ("VOLTA_E",  "porta da portaria", 210, 40, 40, 66),
            FIO, ARQ,
        ]},
    "ENFERMARIA": {"name": "Pavilhão 3 - enfermaria", "scene": "enfermaria", "date": "14/06/68",
        "hotspots": [
            ("CAMAS",   "camas", 10, 60, 150, 50),
            ("JANELAS", "janelas", 20, 16, 140, 36),
            ("PORTA_N", "porta do necrotério", 170, 40, 34, 66),
            ("CORR_C",  "corredor das celas", 214, 36, 40, 70),
            ("VOLTA_E", "volta à portaria", 100, 108, 50, 16),
            FIO, ARQ,
        ]},
    "CORREDOR": {"name": "Corredor das celas", "scene": "corredor", "date": "14/06/68",
        "hotspots": [
            ("CELAS",  "portas das celas", 10, 30, 90, 80),
            ("JANELA", "janela alta", 140, 14, 40, 26),
            ("PAREDE", "parede manchada", 190, 40, 60, 50),
            ("VOLTA",  "volta à enfermaria", 110, 100, 60, 20),
            FIO, ARQ,
        ]},
    "NECROTERIO": {"name": "Necrotério", "scene": "necroterio", "date": "14/06/68",
        "hotspots": [
            ("GAVETAS",   "gavetas", 10, 30, 100, 76),
            ("MESA",      "mesa de pedra", 116, 74, 80, 30),
            ("ETIQUETAS", "etiquetas nos ganchos", 130, 24, 60, 30),
            ("PORTA_A",   "porta da anatomia", 212, 36, 40, 70),
            ("VOLTA",     "volta à enfermaria", 100, 108, 60, 16),
            FIO, ARQ,
        ]},
    "ANATOMIA": {"name": "Sala de anatomia", "scene": "anatomia", "date": "14/06/68",
        "hotspots": [
            ("MESAS",  "mesas de dissecção", 20, 70, 160, 36),
            ("VIDROS", "vidros na estante", 10, 20, 80, 44),
            ("QUADRO", "quadro de avisos", 110, 20, 50, 34),
            ("ESC",    "escada para baixo", 200, 40, 50, 70),
            ("VOLTA",  "volta ao necrotério", 100, 108, 60, 16),
            FIO, ARQ,
        ]},
    "ESCADA": {"name": "Escada do subsolo", "scene": "escada", "date": "14/06/68",
        "hotspots": [
            ("DEGRAUS", "degraus", 60, 60, 120, 50),
            ("PLACA",   "placa na parede", 20, 24, 40, 30),
            ("PORTA_CO", "porta de chumbo", 180, 30, 60, 76),
            ("VOLTA",   "volta à anatomia", 90, 12, 60, 20),
            FIO, ARQ,
        ]},
    "COBALTO": {"name": "Sala da bomba de cobalto", "scene": "cobalto", "date": "14/06/68",
        "hotspots": [
            ("CABECOTE", "cabeçote da bomba", 60, 10, 90, 50),
            ("MACA",     "maca de tratamento", 50, 70, 120, 30),
            ("PAINEL",   "painel de comando", 10, 30, 36, 50),
            ("PORTA_F",  "porta do fundo", 200, 36, 50, 70),
            ("VOLTA",    "volta à escada", 100, 108, 60, 16),
            FIO, ARQ,
        ]},
    "FANTOMA_S": {"name": "Sala do fantoma", "scene": "sala_fantoma", "date": "14/06/68",
        "hotspots": [
            ("FANTOMA", "o fantoma, na mesa", 50, 50, 150, 50),
            ("FATIAS",  "as fatias", 60, 74, 130, 20),
            ("PLAQUETA", "plaqueta na mesa", 196, 86, 40, 16),
            ("PORTA_X", "porta entreaberta", 220, 20, 34, 76),
            ("VOLTA",   "volta à sala do cobalto", 100, 108, 60, 16),
            FIO, ARQ,
        ]},
    "FUNDO": {"name": "A sala do fundo", "scene": "fundo", "date": "15/06/68",
        "hotspots": [
            ("MESA_F",  "a outra mesa", 40, 60, 160, 40),
            ("MARCAS",  "marcas no chão", 60, 100, 140, 16),
            ("ESCURO",  "o escuro, ao fundo", 190, 10, 60, 70),
            FIO, ARQ,
        ]},
}

MAP = [
    ("VIL", "Bom Jesus - a praça",      None,     "VILA",     "LINHA"),
    ("POR", "Casa do zelador",          "PARTIR", "PORTAO",   "CAP3"),
    ("ENT", "Sanatório - portaria",     "CAP2",   "ENTRADA",  "CAP3"),
    ("CAL", "Casa das caldeiras",       "CAP2",   "CALDEIRAS", "CAP3"),
    ("ENF", "Pavilhão 3 - enfermaria",  "CAP2",   "ENFERMARIA", "CAP4"),
    ("COR", "Corredor das celas",       "CAP2",   "CORREDOR", "CAP3"),
    ("NEC", "Necrotério",               "CAP3",   "NECROTERIO", "CAP5"),
    ("ANA", "Sala de anatomia",         "CAP3",   "ANATOMIA", "CAP5"),
    ("ESC", "Escada do subsolo",        "CAP4",   "ESCADA",   "CAP5"),
    ("COB", "Sala da bomba de cobalto", "CAP4",   "COBALTO",  "CAP5"),
    ("FAN", "Sala do fantoma",          "CAP4",   "FANTOMA_S"),
    ("FUN", "A sala do fundo",          "CAP5",   "FUNDO"),
]
END_TEXT = "FIM"

R = []
def rule(**k): R.append(k)

def fio_default(room, text):
    rule(room=room, hot="FIO", verb="CONVERSAR", text=text)
    rule(room=room, hot="FIO", verb="EXAMINAR",
         text="O telefone de campanha. O fio desce até onde Eliot está. Para "
              "falar: CONVERSAR.")
def arq_default(room, text="{X} Prontuários, óbitos, folhas soltas. Nada sobre o que "
                         "Eliot está vendo agora."):
    rule(room=room, hot="ARQUIVO", verb="CONSULTAR", text=text)
    rule(room=room, hot="ARQUIVO", verb="EXAMINAR",
         text="As caixas do arquivo do sanatório, ao seu lado. Para ler: "
              "CONSULTAR.")

# =================================================================== CAPÍTULO 1
rule(room="VILA", verb="ENTRAR", forbid=["CHEGOU_VIL"], set=["CHEGOU_VIL"],
     notes=["N_ELIOT", "N_FECHOU"],
     text="CAPÍTULO 1 - A LENDA\f"
          "{X} Bom Jesus da Serra, fim de tarde. No alto do morro, o sanatório, "
          "fechado desde 1966. A demolição começa na segunda-feira.\f"
          "{X} Ao seu lado desce do carro do jornal Eliot Coverlaft: físico, "
          "terno de linho, cachimbo, um sotaque britânico tão forte que metade "
          "da praça não entende o que ele diz.\f"
          "{X} - Muito bem, Richard. Ouça o que essa gente conta. Depois eu "
          "explico tudo.\f"
          "Setas escolhem. Direita ou ESPAÇO confirma. Esquerda volta. ESC, "
          "na lista de verbos, salva o jogo no disquete.")
rule(room="VILA", hot="LAVADEIRA", verb="CONVERSAR", forbid=["REL1"], set=["REL1"],
     notes=["L_GRITOS"],
     text="{X} A lavadeira não para de esfregar. - O senhor é do jornal? "
          "Então escreve: de noite, quando venta, ele grita. De todos os "
          "pavilhões ao mesmo tempo.\f"
          "{X} - Meu irmão ficou lá onze anos. Saiu num caixão de ninguém.")
rule(room="VILA", hot="LAVADEIRA", verb="CONVERSAR",
     text="{X} - Já falei, moço. Escuta o vento hoje à noite.")
rule(room="VILA", hot="COVEIRO", verb="CONVERSAR", forbid=["REL2"], set=["REL2"],
     notes=["L_LUZ"],
     text="{X} O coveiro apoia na pá. - Tem uma luz que anda lá dentro de "
          "madrugada. De janela em janela. Eu vejo daqui.\f"
          "{X} - E outra coisa: os mortos de lá não vinham para cá. Iam de "
          "caminhão. Para a cidade grande.")
rule(room="VILA", hot="COVEIRO", verb="CONVERSAR",
     text="{X} - A luz. De madrugada. Pergunta para quem trabalhou lá.")
rule(room="VILA", hot="ATENDENTE", verb="CONVERSAR", req=["REL2"], forbid=["REL3"],
     set=["REL3"], notes=["L_HOMEM", "L_CONTA"],
     text="{X} O ex-atendente do sanatório bebe devagar. - O Fantoma? Eu vi. "
          "No porão do anexo. Um homem cortado em fatias, uma em cima da "
          "outra. E ele anda.\f"
          "{X} - E não é boneco, moço. É homem de verdade. Ele conta os vivos. "
          "E volta para buscar.")
rule(room="VILA", hot="ATENDENTE", verb="CONVERSAR", req=["REL3"],
     text="{X} - Não sobe lá de noite. Só isso que eu digo.")
rule(room="VILA", hot="ATENDENTE", verb="CONVERSAR",
     text="{X} O homem do bar olha para o morro e não responde. Talvez "
          "fale depois que você ouvir os outros.")
rule(room="VILA", hot="CARRO", verb="CONVERSAR", req=["REL1", "REL3"], forbid=["PARTIR"],
     set=["PARTIR"],
     text="{X} Eliot bate o cachimbo no para-lama. - Gritos, luzes, um homem "
          "em fatias. Superstição de gente simples, Richard. Pobres, sem "
          "instrução. Nada mais.\f"
          "{X} - Esta noite eu entro lá com a câmera. Você fica na casa do "
          "zelador, com o receptor e o telefone. Cada foto que eu mandar vai "
          "desmentir uma dessas histórias.\f"
          "Mapa atualizado.")
rule(room="VILA", hot="CARRO", verb="CONVERSAR",
     text="{X} Eliot: - Ainda não, Richard. Ouça todos. Quero desmentir a "
          "lenda inteira, não um pedaço.")
rule(room="VILA", hot="SANAT", verb="EXAMINAR",
     text="{R} Três pavilhões de tijolo, a chaminé das caldeiras e, atrás, "
          "o anexo de radiologia. Todas as janelas escuras.")
rule(room="VILA", hot="SANAT", verb="IR", req=["PARTIR"], go="PORTAO")
rule(room="VILA", hot="SANAT", verb="IR",
     text="Eliot ainda não terminou de ouvir a cidade.")
rule(room="VILA", hot="LAVADEIRA", verb="EXAMINAR", text="Uma mulher de lenço, as mãos vermelhas de sabão.")
rule(room="VILA", hot="COVEIRO", verb="EXAMINAR", text="O cemitério da cidade, colado à praça.")
rule(room="VILA", hot="ATENDENTE", verb="EXAMINAR", text="O bar da praça. Um homem sozinho no balcão.")
rule(room="VILA", hot="CARRO", verb="EXAMINAR",
     text="{X} O carro do jornal, com a maleta do transmissor, a câmera "
          "instantânea e o rolo de fio no porta-malas.")

rule(room="PORTAO", verb="ENTRAR", forbid=["CHEGOU_POR"], set=["CHEGOU_POR"],
     text="{X} A casa do zelador, junto ao portão. Lampião, mesa, caixas do "
          "arquivo empilhadas para a demolição.\f"
          "{X} Você monta o receptor. Eliot prende o rolo de fio nas costas e "
          "testa o telefone: - Can you hear me, Richard? Ótimo.")
rule(room="PORTAO", hot="RECEPTOR", verb="EXAMINAR", forbid=["RX"], set=["RX"],
     notes=["N_TELE"], doc="DOC_TELEFOTO",
     text="{X} Receptor ligado. Papel no tambor. Agora é esperar as fotos.")
rule(room="PORTAO", hot="RECEPTOR", verb="EXAMINAR",
     text="{X} Receptor pronto. Cada foto vai levar um bom tempo para "
          "chegar.")
rule(room="PORTAO", hot="PLANTA", verb="EXAMINAR", set=["PLANTA"], notes=["N_PLANTA"],
     text="{R} A planta do sanatório: três pavilhões, necrotério, anatomia "
          "e o anexo, com um subsolo.\f"
          "{X} Uma linha tracejada liga a casa das caldeiras a todos os "
          "pavilhões: a tubulação de vapor, sob o chão.")
rule(room="PORTAO", hot="JANELA", verb="EXAMINAR",
     text="{X} O sanatório, escuro, contra o céu. O vento começa a soprar.")
rule(room="PORTAO", hot="PORTAO_G", verb="EXAMINAR", text="O portão de ferro, aberto. Depois dele, o caminho até a portaria.")
rule(room="PORTAO", hot="FIO", verb="CONVERSAR", req=["RX", "PLANTA"], forbid=["LINHA"],
     set=["LINHA"],
     text="{X} Eliot: - Fio esticado, câmera carregada, filme de ASA 3.000. "
          "Eu fotografo, revelo, ponho no tambor e mando. Você me guia pela "
          "planta.\f"
          "{X} - Quando eu disser \"transmitindo\", fique quieto e olhe.\f"
          "Para mandá-lo entrar: IR, portão do sanatório.")
rule(room="PORTAO", hot="FIO", verb="CONVERSAR", req=["LINHA"],
     text="{X} Eliot: - Estou no portão, Richard. Mande-me entrar.")
rule(room="PORTAO", hot="FIO", verb="CONVERSAR",
     text="{X} Eliot: - Antes, prepare o receptor e estude a planta. Não "
          "quero descer às cegas.")
rule(room="PORTAO", hot="FIO", verb="EXAMINAR", text="O telefone de campanha, ligado ao fio que Eliot leva.")
rule(room="PORTAO", hot="PORTAO_G", verb="IR", req=["LINHA"], set=["CAP2"], go="ENTRADA")
rule(room="PORTAO", hot="PORTAO_G", verb="IR", text="Eliot ainda está se preparando.")
rule(room="PORTAO", hot="ARQUIVO", verb="CONSULTAR", forbid=["ARQ"], set=["ARQ"],
     notes=["N_ARQ"],
     text="{X} Prontuários, livros de óbitos, folhas de pagamento. Falta "
          "um volume na sequência: o livro de remessa.")
arq_default("PORTAO", "{X} Prontuários, livros de óbitos, folhas de pagamento. Falta "
            "um volume na sequência: o livro de remessa.")

# =================================================================== CAPÍTULO 2
rule(room="ENTRADA", verb="ENTRAR", forbid=["CHEGOU_ENT"], set=["CHEGOU_ENT"],
     text="CAPÍTULO 2 - OS PAVILHÕES\f"
          "{X} Pelo telefone: - Transmitindo.\f"
          "{X} O tambor gira. O som sobe e desce, linha por linha. A portaria "
          "do sanatório aparece, de cima para baixo.\f"
          "{X} - Can you see it, Richard? Pó, papel e mais nada. Vamos aos "
          "gritos primeiro.")
rule(room="ENTRADA", hot="BALCAO", verb="EXAMINAR",
     text="{X} Eliot lê o livro de visitas. Última entrada: dezembro de "
          "1966. Depois, nada.")
rule(room="ENTRADA", hot="CORR", verb="IR", go="ENFERMARIA")
rule(room="ENTRADA", hot="CORR", verb="EXAMINAR", text="O corredor que leva aos pavilhões.")
rule(room="ENTRADA", hot="PORTA_C", verb="IR", go="CALDEIRAS")
rule(room="ENTRADA", hot="PORTA_C", verb="EXAMINAR", text="Uma porta de ferro: CALDEIRAS.")
fio_default("ENTRADA", "{X} Eliot: - Para onde, Richard? Você tem a planta.")
arq_default("ENTRADA")

rule(room="CALDEIRAS", hot="CHAMINE", verb="EXAMINAR", set=["CHAMINE"], notes=["N_CHAMINE"],
     text="{X} Eliot aponta a lanterna para cima. A chaminé tem um rombo no "
          "alto. O vento entra assobiando.")
rule(room="CALDEIRAS", hot="CANOS", verb="EXAMINAR", req=["CHAMINE", "PLANTA"],
     forbid=["DESM1"], set=["DESM1"], notes=["DESM1"],
     text="{X} Eliot encosta o ouvido num cano. - Ouça, Richard.\f"
          "{X} Pelo telefone, um silvo longo, que sobe e desce com o vento. O "
          "mesmo cano passa sob os três pavilhões, como na planta.\f"
          "{X} - Aí estão os gritos. Vento numa chaminé quebrada e canos "
          "vazios. Primeira lenda: desmentida.")
rule(room="CALDEIRAS", hot="CANOS", verb="EXAMINAR",
     text="{X} Canos grossos que somem no chão. Por onde passam?")
rule(room="CALDEIRAS", hot="CALDEIRA", verb="EXAMINAR",
     text="{X} A caldeira, fria há dois anos. Ferrugem e fuligem.")
rule(room="CALDEIRAS", hot="VOLTA_E", verb="IR", go="ENTRADA")
rule(room="CALDEIRAS", hot="VOLTA_E", verb="EXAMINAR", text="De volta à portaria.")
fio_default("CALDEIRAS", "{X} Eliot: - Ouve o vento? Comece por aí.")
arq_default("CALDEIRAS")

rule(room="ENFERMARIA", hot="CAMAS", verb="EXAMINAR", notes=["N_CAMAS"],
     text="{X} Camas de ferro coladas umas nas outras. Eliot conta oitenta, "
          "numa sala feita para trinta.\f"
          "{X} - Lotação excessiva. Coisa de província.")
rule(room="ENFERMARIA", hot="JANELAS", verb="EXAMINAR",
     text="{X} Janelas altas, com grades. Algumas sem vidro.")
rule(room="ENFERMARIA", hot="CORR_C", verb="IR", go="CORREDOR")
rule(room="ENFERMARIA", hot="CORR_C", verb="EXAMINAR", text="O corredor das celas de isolamento.")
rule(room="ENFERMARIA", hot="PORTA_N", verb="IR", req=["CAP3"], go="NECROTERIO")
rule(room="ENFERMARIA", hot="PORTA_N", verb="IR",
     text="{X} Eliot: - Depois, Richard. Primeiro as luzes.")
rule(room="ENFERMARIA", hot="PORTA_N", verb="EXAMINAR", text="Uma porta dupla: NECROTÉRIO.")
rule(room="ENFERMARIA", hot="VOLTA_E", verb="IR", go="ENTRADA")
rule(room="ENFERMARIA", hot="VOLTA_E", verb="EXAMINAR", text="De volta à portaria.")
rule(room="ENFERMARIA", hot="FIO", verb="CONVERSAR", req=["DESM1", "DESM2"], forbid=["CAP3"],
     set=["CAP3"],
     text="{X} Eliot ri pelo telefone. - Duas lendas, duas explicações. Vento "
          "e um trem. É isso que essa gente chama de Fantoma.\f"
          "{X} - Agora o necrotério. Se existe um \"homem em fatias\", é lá que "
          "a imaginação deles começou.\f"
          "CAPÍTULO 3 - O LIVRO\fMapa atualizado.")
fio_default("ENFERMARIA", "{X} Eliot: - Gritos e luzes, Richard. Desmentimos um de cada "
            "vez.")
arq_default("ENFERMARIA")

rule(room="CORREDOR", hot="JANELA", verb="EXAMINAR", req=["TREM"], forbid=["DESM2"],
     set=["DESM2"], notes=["DESM2"],
     text="{X} 23h10. Você avisa pelo telefone. Eliot fica olhando a janela "
          "alta.\f"
          "{X} Um apito distante. E uma luz branca entra pela janela, corre "
          "pela parede, salta para a janela seguinte, e a seguinte.\f"
          "{X} - O farol do trem, Richard. Rente ao muro. Segunda lenda: "
          "desmentida.")
rule(room="CORREDOR", hot="JANELA", verb="EXAMINAR",
     text="{X} Uma janela alta, voltada para o muro dos fundos. Do outro "
          "lado, a linha do trem.")
rule(room="CORREDOR", hot="CELAS", verb="EXAMINAR",
     text="{X} Portas de madeira com visor. Por dentro, riscos nas paredes, "
          "contando dias.")
rule(room="CORREDOR", hot="PAREDE", verb="EXAMINAR",
     text="{X} Uma mancha clara que corta a parede em diagonal, onde a luz "
          "bateu por anos.")
rule(room="CORREDOR", hot="VOLTA", verb="IR", go="ENFERMARIA")
rule(room="CORREDOR", hot="VOLTA", verb="EXAMINAR", text="De volta à enfermaria.")
rule(room="CORREDOR", hot="ARQUIVO", verb="CONSULTAR", forbid=["TREM"], set=["TREM"],
     notes=["N_TREM"],
     text="{X} Entre os papéis, um recorte de jornal amarelado: o horário "
          "da ferrovia. O noturno passa às 23h10, rente ao muro do sanatório.\f"
          "Faltam poucos minutos.")
fio_default("CORREDOR", "{X} Eliot: - Daqui eu vejo uma janela só. Alta. O que há do "
            "outro lado do muro?")
arq_default("CORREDOR")

# =================================================================== CAPÍTULO 3
rule(room="NECROTERIO", verb="ENTRAR", forbid=["CHEGOU_NEC"], set=["CHEGOU_NEC"],
     text="{X} - Transmitindo.\f"
          "{X} Gavetas de metal, uma mesa de pedra com um ralo no centro. "
          "Eliot assobia uma marcha.")
rule(room="NECROTERIO", hot="ETIQUETAS", verb="EXAMINAR", notes=["N_NUMEROS"],
     text="{X} Etiquetas de papelão presas em ganchos. Só números: 0698, "
          "0702, 0715... Nenhum nome.")
rule(room="NECROTERIO", hot="GAVETAS", verb="EXAMINAR",
     text="{X} Vazias. Eliot abre todas, uma a uma, para a foto.")
rule(room="NECROTERIO", hot="MESA", verb="EXAMINAR",
     text="{X} Pedra fria, um ralo, uma calha. Nada mais.")
rule(room="NECROTERIO", hot="ARQUIVO", verb="CONSULTAR", forbid=["LIVRO"],
     set=["LIVRO"], notes=["N_LIVRO", "N_0731"], doc="DOC_CORPOS",
     text="{X} No fundo de uma caixa, o volume que faltava: \"Livro de "
          "Remessa de Cadáveres\".\f"
          "{X} Números, datas, \"sem família\". Destino: a faculdade. E, "
          "desde 1963, outro destino: \"Anexo\".\f"
          "{X} Remessa 0731, de 1964: Sebastião R., interno, 41 anos. "
          "Destino: Anexo de Radiologia.")
rule(room="NECROTERIO", hot="FIO", verb="CONVERSAR", req=["LIVRO"], forbid=["DESPREZO"],
     set=["DESPREZO"], notes=["N_DESPREZO"],
     text="{X} Você lê o livro para Eliot. Ele demora a responder.\f"
          "{X} - Procedimento legal, Richard. Indigentes servem à ciência. É o "
          "mínimo que podiam fazer.\f"
          "{X} - \"Homem de verdade\". Claro que a lavadeira sabe de corpos. "
          "Isso não faz de nenhum deles um fantasma.")
fio_default("NECROTERIO", "{X} Eliot: - Gavetas vazias. O que dizem os seus papéis?")
rule(room="NECROTERIO", hot="PORTA_A", verb="IR", go="ANATOMIA")
rule(room="NECROTERIO", hot="PORTA_A", verb="EXAMINAR", text="A porta da sala de anatomia.")
rule(room="NECROTERIO", hot="VOLTA", verb="IR", go="ENFERMARIA")
rule(room="NECROTERIO", hot="VOLTA", verb="EXAMINAR", text="De volta à enfermaria.")
arq_default("NECROTERIO", "{X} Você já está com o livro de remessa.")

rule(room="ANATOMIA", hot="MESAS", verb="EXAMINAR",
     text="{X} Quatro mesas de mármore. Numa delas, uma serra de fita "
          "enferrujada.")
rule(room="ANATOMIA", hot="VIDROS", verb="EXAMINAR",
     text="{X} Vidros com peças em formol, rotulados à mão. Eliot faz uma "
          "foto e pede desculpas a ninguém.")
rule(room="ANATOMIA", hot="QUADRO", verb="EXAMINAR", set=["AVISO"], notes=["N_AVISO"],
     text="{X} Um aviso datilografado: \"Anexo de Radiologia - subsolo. "
          "Acesso restrito ao pessoal autorizado. 1964\".")
rule(room="ANATOMIA", hot="FIO", verb="CONVERSAR", req=["AVISO", "DESPREZO"], forbid=["CAP4"],
     set=["CAP4"],
     text="{X} Eliot: - O subsolo. Onde o ex-atendente viu o tal homem em "
          "fatias. Vamos acabar com isso, Richard.\f"
          "CAPÍTULO 4 - O SUBSOLO\fMapa atualizado.")
fio_default("ANATOMIA", "{X} Eliot: - Mármore e formol. O que mais há aqui?")
rule(room="ANATOMIA", hot="ESC", verb="IR", req=["CAP4"], go="ESCADA")
rule(room="ANATOMIA", hot="ESC", verb="IR", text="{X} Eliot: - Para baixo? Por quê?")
rule(room="ANATOMIA", hot="ESC", verb="EXAMINAR", text="Uma escada estreita, descendo.")
rule(room="ANATOMIA", hot="VOLTA", verb="IR", go="NECROTERIO")
rule(room="ANATOMIA", hot="VOLTA", verb="EXAMINAR", text="De volta ao necrotério.")
arq_default("ANATOMIA")

# =================================================================== CAPÍTULO 4
rule(room="ESCADA", hot="PLACA", verb="EXAMINAR", notes=["N_PLACA"],
     text="{X} Uma placa esmaltada: PERIGO - RADIAÇÃO. Eliot: - Nenhum, "
          "Richard. A fonte foi retirada. Eu li o inventário no carro.")
rule(room="ESCADA", hot="DEGRAUS", verb="EXAMINAR",
     text="{X} Degraus de cimento. No pó, as pegadas de Eliot descendo. Só as "
          "dele.")
rule(room="ESCADA", hot="PORTA_CO", verb="IR", go="COBALTO")
rule(room="ESCADA", hot="PORTA_CO", verb="EXAMINAR", text="Uma porta revestida de chumbo, entreaberta.")
rule(room="ESCADA", hot="VOLTA", verb="IR", go="ANATOMIA")
rule(room="ESCADA", hot="VOLTA", verb="EXAMINAR", text="De volta à anatomia.")
fio_default("ESCADA", "{X} Eliot, mais baixo: - O fio ainda dá, Richard?")
arq_default("ESCADA")

rule(room="COBALTO", hot="CABECOTE", verb="EXAMINAR", set=["FONTE"], notes=["N_FONTE"],
     text="{X} O cabeçote da bomba de cobalto, pendurado sobre a maca. O "
          "compartimento da fonte está aberto. Vazio.")
rule(room="COBALTO", hot="CABECOTE", verb="CONSULTAR", doc="DOC_COBALTO",
     text="{X} Inventário de 1966: \"Fonte recolhida\". Assinatura ilegível.")
rule(room="COBALTO", hot="MACA", verb="EXAMINAR",
     text="{X} A maca de tratamento, com tiras de couro.")
rule(room="COBALTO", hot="PAINEL", verb="EXAMINAR",
     text="{X} O painel de comando, com um contador de tempo parado em 00:00.")
rule(room="COBALTO", hot="PORTA_F", verb="IR", go="FANTOMA_S")
rule(room="COBALTO", hot="PORTA_F", verb="EXAMINAR", text="Uma porta para uma sala menor.")
rule(room="COBALTO", hot="VOLTA", verb="IR", go="ESCADA")
rule(room="COBALTO", hot="VOLTA", verb="EXAMINAR", text="De volta à escada.")
fio_default("COBALTO", "{X} Eliot: - Uma unidade de cobalto. Coisa moderna para uma "
            "cidade destas.")
arq_default("COBALTO")

rule(room="FANTOMA_S", verb="ENTRAR", forbid=["CHEGOU_FAN"], set=["CHEGOU_FAN"],
     text="{X} - Transmitindo.\f"
          "{X} O som do receptor muda: mais lento, mais grave. Na mesa, alguma "
          "coisa comprida, com forma de gente, deitada.")
rule(room="FANTOMA_S", hot="FANTOMA", verb="EXAMINAR", forbid=["VIU_F"], set=["VIU_F"],
     notes=["N_FANTOMA"], image="fantoma_perto", doc="DOC_FANTOMA",
     text="{X} Eliot fotografa de perto. A foto chega devagar: uma cabeça, "
          "um tronco, fatias empilhadas como pães.\f"
          "{X} - Ah! Ha! Um fantoma, Richard! Um simulador de radioterapia, "
          "como o americano de 1962. Borracha, para medir a dose. Aí está o "
          "seu homem em fatias!")
rule(room="FANTOMA_S", hot="FANTOMA", verb="EXAMINAR",
     text="{X} O fantoma, na mesa. Pelos furos das fatias aparece o branco "
          "do osso.")
rule(room="FANTOMA_S", hot="PLAQUETA", verb="EXAMINAR",
     text="{X} Uma plaqueta de latão: \"Montagem: Anexo de Radiologia, "
          "1964\". Não foi importado. Foi feito aqui.")
rule(room="FANTOMA_S", hot="ARQUIVO", verb="CONSULTAR", req=["VIU_F", "LIVRO"],
     forbid=["MONTAGEM"], set=["MONTAGEM"], notes=["N_MONTAGEM", "N_SEBASTIAO"],
     text="{X} O inventário do anexo, de 1964: \"Fantoma antropomórfico, "
          "montagem local sobre esqueleto natural. Origem: remessa 0731\".\f"
          "{X} Você abre o livro de remessa. 0731: Sebastião R., interno, 41 "
          "anos.\f"
          "{X} O homem em fatias tem nome.")
rule(room="FANTOMA_S", hot="FATIAS", verb="EXAMINAR", req=["MONTAGEM"], forbid=["CONTA"],
     set=["CONTA"], notes=["N_33"],
     text="{X} Você pede que Eliot conte as fatias. Ele conta em voz alta, "
          "com o sotaque cada vez mais cortado.\f"
          "{X} - ...trinta e três. Trinta e quatro.\f"
          "{X} O inventário diz trinta e três.")
rule(room="FANTOMA_S", hot="FATIAS", verb="EXAMINAR",
     text="{X} Fatias de dois dedos de espessura, com furos para os "
          "dosímetros.")
rule(room="FANTOMA_S", hot="FIO", verb="CONVERSAR", req=["CONTA"], forbid=["CAP5"],
     set=["CAP5"],
     text="{X} - Um indigente, Richard. Ninguém. E uma fatia a mais é um erro "
          "de datilógrafo.\f"
          "{X} - Há uma porta entreaberta ao fundo. Vou fotografar e subir. "
          "Chega de província por hoje.\f"
          "CAPÍTULO 5 - O FIO\fMapa atualizado.")
rule(room="FANTOMA_S", hot="FIO", verb="CONVERSAR", req=["MONTAGEM"],
     text="{X} Eliot: - E daí que tem nome? Conte as fatias, se quer "
          "precisão.")
fio_default("FANTOMA_S", "{X} Eliot, satisfeito: - Leia-me o que os seus papéis dizem "
            "desta coisa.")
rule(room="FANTOMA_S", hot="PORTA_X", verb="IR", req=["CAP5"], go="FUNDO")
rule(room="FANTOMA_S", hot="PORTA_X", verb="IR", text="{X} Eliot: - Um momento. Ainda estou aqui.")
rule(room="FANTOMA_S", hot="PORTA_X", verb="EXAMINAR", text="Uma porta entreaberta. Do outro lado, escuro.")
rule(room="FANTOMA_S", hot="VOLTA", verb="IR", go="COBALTO")
rule(room="FANTOMA_S", hot="VOLTA", verb="EXAMINAR", text="De volta à sala do cobalto.")
arq_default("FANTOMA_S")

# =================================================================== CAPÍTULO 5
rule(room="FUNDO", verb="ENTRAR", forbid=["CHEGOU_FUN"], set=["CHEGOU_FUN"],
     notes=["N_SILENCIO"],
     text="{X} Não há \"transmitindo\". A foto chega mesmo assim, linha por "
          "linha.\f"
          "{X} Pelo telefone, só um chiado. Às vezes, uma respiração. Não sabe "
          "dizer de quem.")
rule(room="FUNDO", hot="MESA_F", verb="EXAMINAR", forbid=["ULT1"], set=["ULT1"],
     notes=["N_MESA"], image="ultima",
     text="{X} Mais uma foto, sem ninguém pedir. Outra mesa. Vazia.\f"
          "{X} No tampo, marcas retangulares no pó, em fila. Do tamanho de "
          "fatias. Muitas.")
rule(room="FUNDO", hot="MESA_F", verb="EXAMINAR",
     text="{X} A mesa vazia, com as marcas no pó.")
rule(room="FUNDO", hot="MARCAS", verb="EXAMINAR", forbid=["ULT2"], set=["ULT2"],
     notes=["N_ARRASTE"],
     text="{X} No chão, uma faixa limpa no pó, da mesa até o escuro. Algo foi "
          "arrastado. Ou andou.")
rule(room="FUNDO", hot="ESCURO", verb="EXAMINAR",
     text="{X} O fundo da sala não aparece em nenhuma foto. O flash não "
          "chega lá.")
rule(room="FUNDO", hot="FIO", verb="CONVERSAR", req=["ULT1", "ULT2"], forbid=["CHAMOU"],
     set=["CHAMOU"],
     text="{X} - Eliot? Eliot, responda.\f"
          "{X} Silêncio. O receptor recomeça a girar sozinho. Uma linha. "
          "Outra.\f"
          "{X} - ELIOT!\f"
          "Chame mais uma vez.")
rule(room="FUNDO", hot="FIO", verb="CONVERSAR", req=["CHAMOU"], special="FIMJOGO",
     text="{X} - Eliot... pelo amor de Deus, responda!\f"
          "{X} Do fundo do fio sobe uma voz que não é a dele. Grave, "
          "devagar, como de alguém que aprende a falar de novo.\f"
          "{X} - Ricardo.\f"
          "{X} Ninguém naquela noite o chamou assim.\f"
          "{X} - MEU NOME É SEBASTIÃO. O INGLÊS AGORA ESTÁ NO LIVRO.\f"
          "{X} ...Na segunda-feira, as máquinas derrubaram o sanatório. Eliot "
          "Coverlaft nunca foi encontrado. No livro de remessa, numa letra que "
          "ninguém reconheceu, havia uma linha nova: 0812.\f"
          "{F} O fantoma RANDO, de 1962, tinha um esqueleto humano verdadeiro.\f"
          "{F} Milhares de pessoas morreram internadas em hospitais "
          "psiquiátricos brasileiros, e muitos corpos foram parar em escolas "
          "de medicina, sem nome.")
fio_default("FUNDO", "{X} Só chiado.")
arq_default("FUNDO", "{X} Suas mãos tremem demais para ler.")

# =================================================================== inventário
rule(room="INV", hot="CADERNO", verb="EXAMINAR", text="Suas anotações ficam em CADERNO.")
rule(room="INV", hot="MAPA", verb="EXAMINAR", text="Use o verbo MAPA.")
rule(room="INV", hot="LIVRO", verb="EXAMINAR", doc="DOC_CORPOS",
     text="{X} O Livro de Remessa de Cadáveres, de capa preta.")

CAP_START = {1: 0}
PASSWORDS = {}
CHAPTER_ROOM = {}
RULES = R

FLAGS = []
def _f(x):
    if x and x not in FLAGS: FLAGS.append(x)
for _k in R:
    for _x in _k.get("set", []) + _k.get("req", []) + _k.get("forbid", []): _f(_x)
for _m in MAP:
    _f(_m[2]); _f(_m[4] if len(_m) > 4 else None)
for _it in ITEMS:
    if len(_it) > 2: _f(_it[2])
_setters = {x for k in R for x in k.get("set", [])}
_orphans = [f for f in FLAGS if f not in _setters]
assert not _orphans, "flags nunca marcadas: %s" % _orphans
