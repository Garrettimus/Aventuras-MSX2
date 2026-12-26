# -*- coding: utf-8 -*-
"""Roteiro de BRASIROOMS (São Paulo, agosto de 1986).

Um vigia do Edifício Copan, um professor de física recém-chegado da
Universidade Miskatonic e uma caixa de fitas VHS gravadas entre 1983 e 1987.
O Copan, o Castelinho da Rua Apa, o Programa Nuclear Paralelo e a origem da
foto dos Backrooms são fatos, com fontes nas fichas. A Atalaia Sondagens,
Ivan, David, Romero e o poço sob o Copan são ficção.

Etiquetas: {F} FATO, {D} DIVERG, {R} RECONST, {X} FICÇÃO.
"""

VERBS = ["IR", "EXAMINAR", "CONVERSAR", "PEGAR", "USAR", "CONSULTAR"]
ITEMS = [
    ("CADERNO",   "Caderno de anotações"),
    ("MAPA",      "Mapa do Copan"),
    ("PE",        "Pé de cabra", "TEM_PE"),
    ("FITAS",     "Caixa de fitas VHS", "TEM_FITAS"),
    ("FILMADORA", "Filmadora do Ivan", "TEM_FILM"),
]
IMAGES = ["cracha", "jornal"]
START_ROOM = "PORTARIA"

UI = {
    "DATA": "AGO/1986",
    "MAPA_T": "MAPA - EDIFÍCIO COPAN",
    "CRED_T": "Ficção com fatos documentados",
    "CRED_CONTOS": "Garrettimus e I.A. - 2026",
}

TITLE_LINES = [
    "BRASIROOMS",
    "São Paulo, 1986",
    "",
    "Adventure de horror em 5 capítulos",
    "(c) 2026 - Garrettimus e I.A.",
]

PROLOGUE = [
    "Este jogo é ficção. A empresa, a equipe das fitas e o poço sob o Copan "
    "não existiram.\nCada informação vem marcada:\n"
    "{F} documentado, com fonte\n{D} as versões divergem\n"
    "{R} reconstituição\n{X} criado para a narrativa",

    "O Edifício Copan, o Castelinho da Rua Apa, o Programa Nuclear Paralelo e "
    "a foto que deu origem aos Backrooms são fatos, contados nas fichas.",

    "{X} ...Ninguém nunca me perguntou como a caixa foi parar ali. Eu era o "
    "vigia da noite. Eu só queria terminar o turno.",

    "{X} Agosto de 1986. Centro de São Paulo. Há poucos meses os moradores "
    "do Copan tomaram conta do prédio, e a nova administração contratou "
    "vigias. Você é um deles.",

    "{X} Você é David. Turno da meia-noite às seis. Há três noites, alguma "
    "coisa zumbe no subsolo.",
]

DOCS = {
    "DOC_PARALELO": ("FICHA 1 - O PROGRAMA PARALELO",
        "{F} Em 1979 começou, sob o governo militar, um programa nuclear "
        "secreto, à margem do acordo com a Alemanha que construía as usinas de "
        "Angra. Teve um ramo na Aeronáutica e outro na Marinha.\n"
        "{F} Em 1986, uma reportagem da Folha de S.Paulo revelou poços e "
        "cisternas na Serra do Cachimbo, no Pará, e no Raso da Catarina, na "
        "Bahia, que pareciam feitos para testes nucleares.\n"
        "{F} O poço do Cachimbo, de codinome Tango, foi aberto em 1984: 320 "
        "metros de fundo e 1,2 metro de diâmetro. Oficialmente, nenhuma "
        "explosão aconteceu ali.\n"
        "{F} Em 1990, o poço foi lacrado com cal numa cerimônia "
        "presidencial.\n"
        "{X} A Atalaia Sondagens e o poço sob o Copan são ficção.\n"
        "Fontes: Gazeta do Povo; Congresso em Foco; Diário do Comércio "
        "(Acervo Nacional)."),
    "DOC_COPAN": ("FICHA 2 - O EDIFÍCIO COPAN",
        "{F} O Copan foi encomendado em 1950 pela Companhia Pan-Americana de "
        "Hotéis, que deu o nome ao prédio. O projeto é de Oscar Niemeyer.\n"
        "{F} O plano original tinha um hotel e outros blocos. O projeto mudou "
        "no caminho, e Niemeyer acabou se afastando da obra.\n"
        "{F} A estrutura ficou pronta em 1961; em 1963 os primeiros moradores "
        "já estavam no prédio. A inauguração é de 1966.\n"
        "{F} Em 1986, os próprios moradores passaram a administrar o edifício, "
        "no lugar da imobiliária.\n"
        "{X} A sala sob a ala do hotel é ficção.\n"
        "Fontes: Alesp; Gazeta SP; Quanto Custa Viajar."),
    "DOC_VHS": ("FICHA 3 - AS FITAS",
        "{F} O formato VHS foi lançado pela JVC em 1976 e ganhou a disputa com "
        "o Betamax da Sony nos anos 1980.\n"
        "{F} Nos anos 80 surgiram as filmadoras portáteis: em 1982 a JVC "
        "lançou o VHS-C, com cassetes compactos, e em 1983 a Sony lançou a "
        "Betamovie, câmera e gravador numa peça só.\n"
        "{F} As filmadoras da época podiam gravar a data e a hora sobre a "
        "imagem.\n"
        "{X} As fitas da Atalaia, gravadas entre 1983 e 1987, são ficção."),
    "DOC_FOTO": ("FICHA 4 - A FOTO",
        "{F} Em 2019, uma foto anônima de salas amarelas, de carpete úmido e "
        "luz fluorescente, foi postada no 4chan. O texto que a acompanhava "
        "criou a lenda dos Backrooms: um labirinto sem fim atrás da "
        "realidade.\n"
        "{F} Por anos ninguém soube de onde vinha a foto. Em maio de 2024, "
        "um grupo de internautas achou o original numa página arquivada de "
        "março de 2003.\n"
        "{F} A foto foi feita durante a reforma de uma antiga loja de móveis "
        "em Oshkosh, Wisconsin, que virava uma loja de hobby com pista de "
        "carrinhos de controle remoto.\n"
        "{X} Em 1986, ela ainda não existia.\n"
        "Fontes: Internet Archive; Wikipedia; PBS Wisconsin; PetaPixel."),
    "DOC_CASTELINHO": ("FICHA 5 - O CASTELINHO",
        "{F} O Castelinho da Rua Apa, na esquina com a Avenida São João, foi "
        "construído a partir de 1912, em estilo de castelo francês, com "
        "escadas de mármore.\n"
        "{F} Em 12 de maio de 1937, Maria Cândida Guimarães dos Reis, de 73 "
        "anos, e os filhos Álvaro, de 45, e Armando, de 43, foram encontrados "
        "mortos a tiros dentro da casa.\n"
        "{D} O crime nunca foi totalmente esclarecido. Laudos posteriores "
        "contestaram a versão da época: parte das balas não era da única "
        "arma achada no local.\n"
        "{F} A casa passou décadas abandonada, com fama de mal-assombrada. "
        "Foi tombada em 2004.\n"
        "Fontes: Gazeta SP; Atlas Obscura; Metrópoles; The Line Up."),
    "MEMORIA": ("BRASIROOMS",
        "Ficção. Os fatos marcados {F} vêm de fontes públicas, citadas em "
        "cada ficha.\n\n"
        "Em memória de Maria Cândida, Álvaro e Armando Guimarães dos Reis.\n\n"
        "Agradecimentos a Kane Parsons e a todos que contribuem com o lore "
        "dos Backrooms, da foto de 2002 e do post anônimo de 2019 em "
        "diante.\n"
        "Prof. Romero: \"The Transition of Juan Romero\", de H. P. Lovecraft "
        "(1919).\nDavid: um amigo do autor.\n\n"
        "Roteiro, motor e cenários: Garrettimus e I.A.\n\n"
        "(c) 2026 - Garrettimus"),
}

NOTES = {
    # cap 1
    "N_ZUMBIDO":  "{X} Livro: zumbido no subsolo há três noites.",
    "N_CACHIMBO": "{F} Folha, 1986: poços na Serra do Cachimbo.",
    "N_PAREDE":   "{X} Subsolo: parede úmida, quente. Luz pela fresta.",
    "N_SEMLUZ":   "{X} O circuito do subsolo está desligado. O zumbido não.",
    "N_ROMERO":   "{X} Prof. Romero: físico, vizinho, voltou da Miskatonic.",
    "N_HOTEL":    "{F} O Copan nasceu como projeto de hotel, em 1950.",
    "N_PLANTA":   "{X} Planta antiga: uma sala sob a ala do hotel. Sumiu.",
    # cap 2
    "N_FITAS":    "{X} Caixa: fitas VHS de 1983-04 a 1987-02.",
    "N_1987":     "{X} Uma fita tem data de fevereiro de 1987.",
    "N_ATALAIA":  "{X} Atalaia Sondagens S.A., Projeto 2-T.",
    "N_IVAN":     "{X} Crachá de I. Beck. A voz das fitas: Ivan.",
    "N_LACRE":    "{X} Porta de chapa lacrada: \"Projeto 2-T. Não abrir.\"",
    "N_T1":       "{X} 1983: a sala tinha um poço. Uma sonda descia nele.",
    "N_T2":       "{X} 1984: 320 metros. Lá embaixo há luz.",
    # cap 3
    "N_TANGO":    "{X} Romero: 320 m, como o Tango. 2-T: o segundo Tango.",
    "N_T3":       "{X} Ivan: na sétima luminária, vire à direita.",
    "N_T4":       "{X} 1986: uma sala estrangeira. E a escada da Rua Apa.",
    "N_FITA_ALI": "{X} Julho de 1986. Ivan ainda gravava. Quem trouxe a fita?",
    # cap 4
    "N_IGUAL":    "{X} As portas devolvem ao mesmo corredor.",
    "N_TOMADA":   "{X} Uma tomada americana. Carpete, divisórias, fluorescente.",
    "N_FOTO":     "{F} Uma foto assim só seria tirada em 2002, em Oshkosh.",
    "N_ESCADA":   "{F} Castelinho da Rua Apa: escada de mármore, 1912.",
    "N_1937":     "{F} 12/5/1937: três mortes no Castelinho. Nunca esclarecidas.",
    "N_FILM":     "{X} A filmadora do Ivan, num degrau. Ainda tem bateria.",
    # cap 5
    "N_VOZ":      "{X} A voz da última fita é a sua.",
    "N_LIVRO87":  "{X} Livro da portaria, fevereiro de 1987: sua letra.",
}

DEFAULTS = {
    "EXAMINAR":  "Nada que mereça anotação.",
    "CONVERSAR": "Ninguém responde.",
    "PEGAR":     "Não há motivo para levar isso.",
    "USAR":      "Isso não ajuda agora.",
    "CONSULTAR": "Não há nada para ler aí.",
}

ROM = ("ROMERO", "Prof. Romero", 100, 112, 50, 16)

ROOMS = {
    # ---------------- o Copan, 1986
    "PORTARIA": {"name": "Copan - portaria", "scene": "portaria", "date": "20/08/86",
        "hotspots": [
            ("LIVRO",    "livro de ocorrências", 16, 48, 28, 14),
            ("TV",       "televisão da guarita", 46, 40, 28, 20),
            ("JORNAL",   "jornal do dia", 10, 62, 60, 20),
            ("RUA",      "porta de vidro", 86, 24, 84, 70),
            ("ELEVADOR", "elevador", 190, 26, 54, 74),
            ("ESC_S",    "escada do subsolo", 0, 100, 40, 28),
        ]},
    "SUBSOLO": {"name": "Copan - subsolo", "scene": "subsolo", "date": "20/08/86",
        "hotspots": [
            ("PAREDE",  "parede úmida", 172, 26, 60, 90),
            ("QUADRO",  "quadro de força", 58, 40, 34, 42),
            ("CAIXA_F", "caixa de ferramentas", 100, 46, 40, 50),
            ("RALO",    "ralo", 96, 112, 30, 12),
            ("VOLTA_P", "escada para a portaria", 0, 30, 40, 60),
        ]},
    "APTO": {"name": "Apartamento do Romero", "scene": "apto", "date": "20/08/86",
        "hotspots": [
            ("ROMERO",  "Prof. Romero", 60, 100, 50, 20),
            ("ESTANTE", "estante de livros", 46, 18, 54, 78),
            ("VIDEO",   "TV e videocassete", 112, 40, 52, 40),
            ("PLANTA",  "planta do Copan", 176, 84, 76, 20),
            ("JANELA",  "janela", 140, 20, 72, 50),
            ("ELEV",    "elevador", 214, 20, 40, 60),
        ]},
    "SALA": {"name": "A sala atrás da parede", "scene": "sala", "date": "20/08/86",
        "hotspots": [
            ("CAIXA",   "caixa de fitas", 94, 96, 68, 28),
            ("ESTANTE", "estante de aço", 70, 22, 118, 70),
            ("CRACHA",  "crachá no chão", 28, 114, 18, 12),
            ("PORTA_CH", "porta de chapa", 206, 30, 32, 70),
            ROM,
            ("VOLTA",   "buraco na parede", 0, 30, 40, 70),
        ]},
    "POCO": {"name": "O poço", "scene": "poco", "date": "21/08/86",
        "hotspots": [
            ("DEGRAUS", "degraus na parede", 184, 20, 40, 100),
            ("LUZ",     "a luz, lá embaixo", 100, 54, 56, 32),
            ROM,
            ("SOBE",    "subir de volta", 0, 10, 50, 30),
        ]},
    # ---------------- os Backrooms
    "NIVEL0": {"name": "O corredor amarelo", "scene": "nivel0", "date": "??/??/??",
        "hotspots": [
            ("LUMIN",   "luminárias", 90, 10, 76, 30),
            ("PORTA_E", "porta à esquerda", 30, 40, 20, 60),
            ("PORTA_D", "porta à direita", 196, 44, 20, 56),
            ("PAPEL",   "papel de parede", 0, 50, 30, 50),
            ("FUNDO_C", "fundo do corredor", 104, 46, 48, 30),
            ROM,
        ]},
    "OSHKOSH": {"name": "A sala de carpete", "scene": "oshkosh", "date": "??/??/??",
        "hotspots": [
            ("CARPETE", "carpete", 20, 86, 160, 34),
            ("DIVIS",   "divisórias", 20, 40, 80, 36),
            ("TOMADA",  "tomada na parede", 226, 50, 16, 12),
            ("VAO",     "vão entre divisórias", 100, 40, 30, 44),
            ("VOLTA_N", "o corredor", 200, 64, 56, 30),
            ROM,
        ]},
    "CASTELINHO": {"name": "A escada de mármore", "scene": "castelinho", "date": "??/??/??",
        "hotspots": [
            ("ESCADA_M", "escada de mármore", 20, 50, 130, 76),
            ("VITRAL",  "vitral", 150, 6, 46, 54),
            ("FILM",    "filmadora num degrau", 90, 80, 30, 14),
            ("TOPO",    "o alto da escada", 100, 34, 90, 16),
            ROM,
        ]},
    "GUARITA": {"name": "Copan - portaria?", "scene": "guarita", "date": "03/02/87",
        "hotspots": [
            ("LIVRO",    "livro de ocorrências", 16, 48, 28, 14),
            ("RUA",      "porta de vidro", 86, 24, 84, 70),
            ("ELEVADOR", "elevador", 190, 26, 54, 74),
            ("BALCAO",   "balcão da guarita", 10, 60, 70, 40),
        ]},
}

MAP = [
    ("POR", "Copan - portaria",       None,    "PORTARIA", "CAP4"),
    ("SUB", "Copan - subsolo",        None,    "SUBSOLO",  "CAP4"),
    ("APT", "Apartamento do Romero",  "SUBIU", "APTO",     "CAP4"),
    ("SAL", "A sala atrás da parede", "CAP2",  "SALA",     "CAP4"),
    ("COR", "O corredor amarelo",     "CAP4",  "NIVEL0",   "CAP5"),
    ("OSH", "A sala de carpete",      "ACHOU_OSH", "OSHKOSH", "CAP5"),
    ("CAS", "A escada de mármore",    "CAP5",  "CASTELINHO"),
    ("GUA", "Copan - portaria?",      "SUBIU_T", "GUARITA"),
]
END_TEXT = "FIM"

# Fitas: (cena, legenda, segundos, rolagem). "APAGA" = a luz vai embora e a fita se perde.
TAPES = [
    {"id": "T1", "label": "FITA 1983-04", "date": "11 ABR 1983 21:05",
     "steps": [
        ("fita_sala", "- Fita um. Onze de abril. Sondagem dois,\n  Edifício Copan. Atalaia Sondagens.", 6, 120),
        (None, "- A sonda desceu oitenta metros e voltou\n  quente. O pessoal da Aeronáutica não gosta.", 6),
        ("fita_sala", "- Não é o solo. O zumbido vem lá de baixo.\n  Quem fala é o Ivan. Ivan Beck.", 6, 30),
     ],
     "after": "{X} Chiado. A fita para.\f{X} Romero, baixinho: - Atalaia. "
              "Aeronáutica. Um poço no meio do centro de São Paulo, David."},
    {"id": "T2", "label": "FITA 1984-11", "date": "07 NOV 1984 02:40",
     "steps": [
        ("poco", "- Trezentos e vinte metros. Igual ao do\n  Pará, disse o coronel. Nem um a mais.", 6, 120),
        (None, "- Lá embaixo tem luz. Não devia ter luz.\n  E tem cheiro de carpete molhado.", 6),
        ("poco", "- Vou descer amanhã. Com a filmadora.", 4, 20),
        ("APAGA", None, 2),
     ],
     "after": "{X} Romero desliga a TV e fica um tempo olhando a tela "
              "apagada.\f{X} - Trezentos e vinte metros. Você leu o jornal, "
              "David? Fale comigo."},
    {"id": "T3", "label": "FITA 1985-03", "date": "14 MAR 1985 23:41",
     "steps": [
        ("fita1", "- Fita três. Catorze de março. Estamos\n  a uns duzentos metros da abertura.", 6, 120),
        ("fita2", "- O zumbido aumenta aqui. Sempre o\n  mesmo papel de parede. Sempre.", 5, 40),
        (None, "- Para voltar: conte as luminárias. Na\n  sétima, vire à direita. Só na sétima.", 6),
        ("fita3", "- Tem uma porta. Não estava no mapa de ontem.", 5, 60),
        ("fita4", "- ...", 3, 20),
        (None, "- Quem abriu? Quem abriu essa porta?", 3),
        ("fita5", None, 1, 10),
        ("APAGA", None, 2),
     ],
     "after": "{X} A fita acaba no chiado. Ninguém diz nada por um bom "
              "tempo."},
    {"id": "T4", "label": "FITA 1986-07", "date": "30 JUL 1986 04:12",
     "steps": [
        ("oshkosh", "- Não sei que dia é. A data da câmera\n  diz julho. De oitenta e seis.", 6, 120),
        (None, "- Essa sala não é daqui. As tomadas são\n  americanas. Parece... uma loja vazia.", 6),
        ("castelinho", "- E agora isto. Uma escada de mármore.\n  Um vitral. Eu conheço. É a Rua Apa.", 6, 60),
        (None, "- Faz quanto tempo que eu estou aqui?", 4),
        ("APAGA", None, 2),
     ],
     "after": "{X} Julho de 1986. Um mês atrás.\f{X} Se o Ivan ainda gravava "
              "lá dentro um mês atrás... quem pôs esta fita na caixa?"},
    {"id": "T5", "label": "FITA 1987-02", "date": "03 FEV 1987 05:58",
     "steps": [
        ("fita_copan", "- Fita... sei lá qual. Fevereiro. Aqui é\n  o David. O vigia do Copan.", 6, 120),
        (None, "- O professor foi na frente. Subiu a\n  escada e não voltou.", 5),
        ("fita_copan", "- Se alguém achar isso: é a sétima. Não\n  a sexta. A sétima luminária.", 6, 30),
        (None, "- Eu vou deixar a fita na caixa. Ela sabe\n  o caminho.", 5),
        ("APAGA", None, 2),
     ],
     "after": "{X} Você reconheceu a voz na primeira palavra.\f{X} É a sua."},
]

R = []
def rule(**k): R.append(k)

LATE = []
def romero(room, text):
    LATE.append(dict(room=room, hot="ROMERO", verb="CONVERSAR", text=text))
    rule(room=room, hot="ROMERO", verb="EXAMINAR",
         text="{X} O professor Romero: óculos, paletó de veludo, a lanterna "
              "na mão. Fala inglês melhor do que português, desde Arkham.")

# =================================================================== CAPÍTULO 1
rule(room="PORTARIA", verb="ENTRAR", forbid=["CHEGOU_POR"], set=["CHEGOU_POR"],
     text="CAPÍTULO 1 - O ZUMBIDO\f"
          "{X} Copan, duas da manhã. A avenida vazia, as ondas de concreto "
          "da fachada apagadas. Na guarita, você, o livro de ocorrências e "
          "uma televisão que só pega chiado.\f"
          "{X} E de novo, lá embaixo, o zumbido. Como lâmpada fluorescente. "
          "Só que mais grave. E não pára.\f"
          "Setas escolhem. Direita ou ESPAÇO confirma. Esquerda volta. ESC, "
          "na lista de verbos, salva o jogo no disquete.")
rule(room="PORTARIA", hot="LIVRO", verb="CONSULTAR", forbid=["LEU_LIVRO"], set=["LEU_LIVRO"],
     notes=["N_ZUMBIDO"],
     text="{X} Três noites seguidas, três letras diferentes: \"zumbido no "
          "subsolo\". \"Zumbido, casa de máquinas.\" \"Zumbido. Cheiro de "
          "carpete molhado.\"\f{X} No Copan não tem carpete no subsolo.")
rule(room="PORTARIA", hot="LIVRO", verb="CONSULTAR",
     text="{X} \"Zumbido no subsolo.\" Três noites. Hoje é a quarta.")
rule(room="PORTARIA", hot="LIVRO", verb="EXAMINAR",
     text="O livro de ocorrências da portaria. Para ler: CONSULTAR.")
rule(room="PORTARIA", hot="JORNAL", verb="CONSULTAR", forbid=["LEU_JORNAL"],
     set=["LEU_JORNAL"], notes=["N_CACHIMBO"], image="jornal", doc="DOC_PARALELO",
     text="{R} O jornal de dias atrás, esquecido no balcão. Na primeira "
          "página: um poço na Serra do Cachimbo, no Pará, que seria para um "
          "teste atômico.\f{X} O governo nega. Você dobra o jornal e ouve o "
          "zumbido de novo.")
rule(room="PORTARIA", hot="JORNAL", verb="CONSULTAR", image="jornal",
     text="{R} O poço na Serra do Cachimbo. O governo nega tudo.")
rule(room="PORTARIA", hot="JORNAL", verb="EXAMINAR",
     text="Um jornal dobrado. Para ler: CONSULTAR.")
rule(room="PORTARIA", hot="TV", verb="EXAMINAR",
     text="{X} A televisãozinha da guarita. Fora do ar, só chiado. Às "
          "vezes, no chiado, parece haver um corredor.")
rule(room="PORTARIA", hot="TV", verb="USAR",
     text="{X} Você troca de canal. Chiado em todos.")
rule(room="PORTARIA", hot="RUA", verb="EXAMINAR",
     text="{R} A Avenida Ipiranga, vazia. Um ônibus passa sem ninguém "
          "dentro. As ondas da fachada do Copan refletem a luz da rua.")
rule(room="PORTARIA", hot="RUA", verb="IR",
     text="{X} O turno vai até as seis. E o zumbido é problema seu.")
rule(room="PORTARIA", hot="ESC_S", verb="IR", go="SUBSOLO")
rule(room="PORTARIA", hot="ESC_S", verb="EXAMINAR",
     text="A escada de serviço desce para a casa de máquinas.")
rule(room="PORTARIA", hot="ELEVADOR", verb="IR", req=["VIU_PAREDE"], set=["SUBIU"], go="APTO")
rule(room="PORTARIA", hot="ELEVADOR", verb="IR",
     text="{X} Subir para quê? O barulho é lá embaixo.")
rule(room="PORTARIA", hot="ELEVADOR", verb="EXAMINAR",
     text="{X} O elevador do bloco. No 17º andar mora o professor Romero, "
          "o vizinho que sempre pergunta se está tudo bem.")

rule(room="SUBSOLO", verb="ENTRAR", forbid=["CHEGOU_SUB"], set=["CHEGOU_SUB"],
     text="{X} A casa de máquinas do subsolo. Canos, o quadro de força, o "
          "cheiro de graxa. E, mais forte aqui, o zumbido.")
rule(room="SUBSOLO", hot="PAREDE", verb="EXAMINAR", forbid=["VIU_PAREDE"], set=["VIU_PAREDE"],
     notes=["N_PAREDE"],
     text="{X} A parede do fundo está molhada. Morna. O reboco cede sob "
          "o dedo.\f{X} Por uma fresta, uma linha de luz. Amarela, "
          "fluorescente. Do outro lado não devia haver nada além de terra.\f"
          "{X} Isso é coisa para alguém que entenda. O professor do 17º.")
rule(room="SUBSOLO", hot="PAREDE", verb="EXAMINAR",
     text="{X} A fresta. A luz amarela. O zumbido vem dali.")
rule(room="SUBSOLO", hot="QUADRO", verb="EXAMINAR", forbid=["VIU_QUADRO"], set=["VIU_QUADRO"],
     notes=["N_SEMLUZ"],
     text="{X} Você confere: o disjuntor da casa de máquinas está desligado "
          "desde a reforma. Não há nenhuma lâmpada ligada neste subsolo.\f"
          "{X} Então de onde vem o zumbido de reator?")
rule(room="SUBSOLO", hot="QUADRO", verb="EXAMINAR",
     text="{X} Tudo desligado. Ainda assim, o zumbido.")
rule(room="SUBSOLO", hot="CAIXA_F", verb="EXAMINAR",
     text="A caixa de ferramentas da manutenção. Em cima, um pé de cabra.")
rule(room="SUBSOLO", hot="CAIXA_F", verb="PEGAR", forbid=["TEM_PE"], set=["TEM_PE"],
     text="Você pega o pé de cabra.")
rule(room="SUBSOLO", hot="CAIXA_F", verb="PEGAR", text="Você já está com o pé de cabra.")
rule(room="SUBSOLO", hot="RALO", verb="EXAMINAR",
     text="{X} Do ralo sobe um ar morno, com cheiro de carpete molhado.")
rule(room="SUBSOLO", hot="PAREDE", verb="USAR", item="PE", req=["ROM_VEM"], forbid=["CAP2"],
     set=["CAP2"], go="SALA",
     text="{X} Romero segura a lanterna. Você enfia o pé de cabra na "
          "fresta e puxa. O reboco cai em placas, como papel molhado.\f"
          "{X} Atrás não há terra. Há uma sala.")
rule(room="SUBSOLO", hot="PAREDE", verb="USAR", item="PE", req=["CAP2"], go="SALA")
rule(room="SUBSOLO", hot="PAREDE", verb="USAR", item="PE",
     text="{X} Quebrar uma parede do Copan sozinho, de madrugada? Melhor "
          "ter alguém que entenda do assunto ao lado.")
rule(room="SUBSOLO", hot="PAREDE", verb="IR", req=["CAP2"], go="SALA")
rule(room="SUBSOLO", hot="VOLTA_P", verb="IR", go="PORTARIA")
rule(room="SUBSOLO", hot="VOLTA_P", verb="EXAMINAR", text="A escada de volta à portaria.")

rule(room="APTO", verb="ENTRAR", forbid=["CHEGOU_APT"], set=["CHEGOU_APT"],
     notes=["N_ROMERO"],
     text="{X} O professor Romero abre a porta de pijama, mas acordado: "
          "ainda está no fuso de Massachusetts. Voltou há uma semana de uma "
          "temporada na Universidade Miskatonic, em Arkham.\f"
          "{X} - David! Entre, entre. Problema no prédio?")
romero("APTO", "{X} Romero: - Fale, rapaz. Você está pálido.")
rule(room="APTO", hot="ROMERO", verb="CONVERSAR", req=["VIU_PAREDE"], forbid=["ROM_VEM"],
     set=["ROM_VEM"],
     text="{X} Você conta: a parede úmida, morna, a luz amarela, o zumbido "
          "sem energia.\f{X} Romero já está calçando os sapatos. - "
          "Fluorescente sem corrente. Parede quente. Isso eu tenho que ver.\f"
          "{X} - Antes, olhe ali na mesa. Eu sempre quis saber o que tinha "
          "embaixo deste prédio.")
rule(room="APTO", hot="ROMERO", verb="CONVERSAR", req=["VIU_T2", "LEU_JORNAL"], forbid=["CAP3"],
     set=["CAP3"], notes=["N_TANGO"],
     text="CAPÍTULO 3 - TANGO\f"
          "{X} Romero pega o jornal da sua mão. - Trezentos e vinte metros. "
          "Cachimbo. No relatório que eu li, o poço de lá tinha um "
          "codinome: Tango.\f"
          "{X} - Projeto 2-T, David. O segundo Tango. Abriram outro poço "
          "igual. Aqui, embaixo de cinco mil pessoas dormindo.\f"
          "{X} - Vamos ver o resto das fitas. E depois aquela porta de "
          "chapa.")
rule(room="APTO", hot="ROMERO", verb="CONVERSAR", req=["CAP3"],
     text="{X} Romero: - As fitas, David. Todas. Depois, a porta.")
rule(room="APTO", hot="ROMERO", verb="CONVERSAR", req=["VIU_T2"],
     text="{X} Romero: - Trezentos e vinte metros... Isso me lembra "
          "alguma coisa. Tinha um jornal na portaria? Leia de novo.")
rule(room="APTO", hot="ROMERO", verb="CONVERSAR", req=["CAP2"],
     text="{X} Romero: - Ponha as fitas no videocassete. Na ordem.")
rule(room="APTO", hot="ESTANTE", verb="EXAMINAR",
     text="{X} Livros de física, e uma prateleira inteira trazida de "
          "Arkham. Um volume de capa sem título, que Romero vira de costas "
          "quando vê você olhando.")
rule(room="APTO", hot="PLANTA", verb="CONSULTAR", forbid=["VIU_PLANTA"], set=["VIU_PLANTA"],
     notes=["N_HOTEL", "N_PLANTA"], doc="DOC_COPAN",
     text="{R} Uma cópia da planta original do Copan, dos anos 50, que "
          "Romero achou num sebo.\f{X} O projeto tinha um hotel. Sob a ala "
          "do hotel, uma sala técnica no subsolo, ao lado da casa de "
          "máquinas. Na planta nova, ela não existe.")
rule(room="APTO", hot="PLANTA", verb="CONSULTAR",
     text="{X} A sala sob a ala do hotel, que sumiu da planta nova.")
rule(room="APTO", hot="PLANTA", verb="EXAMINAR",
     text="Uma planta enrolada. Para ler: CONSULTAR.")
rule(room="APTO", hot="JANELA", verb="EXAMINAR",
     text="{R} O centro de São Paulo, de madrugada. O Edifício Itália, "
          "logo ali. Daqui de cima, o zumbido não se ouve.")
rule(room="APTO", hot="VIDEO", verb="EXAMINAR",
     text="{X} A TV e o videocassete do professor, trazidos dos Estados "
          "Unidos. Para assistir a uma fita: USAR, caixa de fitas, TV e "
          "videocassete.")
# as fitas, na ordem
rule(room="APTO", hot="VIDEO", verb="USAR", item="FITAS", forbid=["VIU_T1"], set=["VIU_T1"],
     notes=["N_T1"], special="FITA:T1",
     text="{X} A primeira fita da caixa: 1983-04. Romero apaga a luz.")
rule(room="APTO", hot="VIDEO", verb="USAR", item="FITAS", forbid=["VIU_T2"], set=["VIU_T2"],
     notes=["N_T2"], special="FITA:T2",
     text="{X} A segunda: 1984-11.")
rule(room="APTO", hot="VIDEO", verb="USAR", item="FITAS", req=["VIU_T2"], forbid=["CAP3"],
     text="{X} Romero segura a terceira fita no ar. - Espere. Antes, "
          "converse comigo. Trezentos e vinte metros...")
rule(room="APTO", hot="VIDEO", verb="USAR", item="FITAS", forbid=["VIU_T3"], set=["VIU_T3"],
     notes=["N_T3"], special="FITA:T3",
     text="{X} A terceira: 1985-03. Na etiqueta, numa letra apressada: "
          "\"para voltar\".")
rule(room="APTO", hot="VIDEO", verb="USAR", item="FITAS", forbid=["VIU_T4"], set=["VIU_T4"],
     notes=["N_T4", "N_FITA_ALI"], special="FITA:T4",
     text="{X} A quarta: 1986-07. A etiqueta está seca. A caixa inteira "
          "está úmida, menos esta fita.")
rule(room="APTO", hot="VIDEO", verb="USAR", item="FITAS",
     text="{X} Sobra a de 1987-02. O videocassete se recusa a puxá-la. A "
          "fita está morna, como a parede do subsolo.\f"
          "{X} Romero: - Esta não é para este aparelho, David. Talvez "
          "para outro. Lá embaixo.")
rule(room="APTO", hot="ELEV", verb="IR", go="PORTARIA")
rule(room="APTO", hot="ELEV", verb="EXAMINAR", text="O elevador, de volta à portaria.")

# =================================================================== CAPÍTULO 2
rule(room="SALA", verb="ENTRAR", forbid=["CHEGOU_SAL"], set=["CHEGOU_SAL"],
     text="CAPÍTULO 2 - A CAIXA\f"
          "{X} Uma sala de concreto, do tamanho de uma garagem. Uma lâmpada "
          "fluorescente acesa no teto, sem fio nenhum ligado a ela.\f"
          "{X} Estantes de aço, latas de filme, um gravador de rolo. E no "
          "chão, no meio, uma caixa de papelão amarelo cheia de fitas.")
romero("SALA", "{X} Romero: - Não toque na porta de chapa. Ainda não.")
rule(room="SALA", hot="ROMERO", verb="CONVERSAR", req=["TEM_FITAS"], forbid=["VIU_T1"],
     text="{X} Romero: - Lá em cima eu tenho videocassete. Vamos ver o que "
          "tem nessas fitas.")
rule(room="SALA", hot="CAIXA", verb="EXAMINAR", forbid=["VIU_CAIXA"], set=["VIU_CAIXA"],
     notes=["N_FITAS", "N_1987"],
     text="{X} Fitas VHS com etiquetas à mão: 1983-04. 1984-11. 1985-03. "
          "1986-07.\f{X} E uma última: 1987-02. Hoje é agosto de 1986.")
rule(room="SALA", hot="CAIXA", verb="EXAMINAR",
     text="{X} 1983-04, 1984-11, 1985-03, 1986-07. E 1987-02.")
rule(room="SALA", hot="CAIXA", verb="PEGAR", forbid=["TEM_FITAS"], set=["TEM_FITAS"],
     text="{X} A caixa é mais pesada do que parece. E está úmida, menos "
          "num canto.")
rule(room="SALA", hot="CAIXA", verb="PEGAR", text="A caixa está com você.")
rule(room="SALA", hot="ESTANTE", verb="EXAMINAR",
     text="{R} Equipamento dos anos 80: um gravador de rolo, latas de "
          "filme, um videocassete sem tampa, caixas de arquivo vazias. Tudo "
          "com a mesma etiqueta: PROJ. 2-T.")
rule(room="SALA", hot="CRACHA", verb="EXAMINAR", forbid=["VIU_CRACHA"], set=["VIU_CRACHA"],
     notes=["N_ATALAIA", "N_IVAN"], image="cracha",
     text="{X} Um crachá de plástico, com o logotipo de um poço visto de "
          "cima. Atalaia Sondagens S.A. Acesso: nível 2. Projeto 2-T.\f"
          "{X} A foto se apagou com a umidade. Sobrou o nome: I. Beck.")
rule(room="SALA", hot="CRACHA", verb="EXAMINAR", image="cracha",
     text="{X} Atalaia Sondagens. I. Beck.")
rule(room="SALA", hot="CRACHA", verb="PEGAR", image="cracha",
     text="{X} Você deixa o crachá onde estava. Parece errado tirar.")
rule(room="SALA", hot="PORTA_CH", verb="EXAMINAR", forbid=["VIU_LACRE"], set=["VIU_LACRE"],
     notes=["N_LACRE"],
     text="{X} Uma porta de chapa de aço, soldada nas bordas. Um lacre de "
          "papel, quase desfeito: \"PROJ. 2-T - NÃO ABRIR\".\f"
          "{X} A chapa está quente. O zumbido mora atrás dela.")
rule(room="SALA", hot="PORTA_CH", verb="EXAMINAR",
     text="{X} \"Não abrir.\" A chapa, quente.")
rule(room="SALA", hot="PORTA_CH", verb="USAR", item="PE", req=["VIU_T4"], forbid=["ABRIU"],
     set=["ABRIU"], go="POCO",
     text="{X} Romero ajuda. A solda velha cede de uma vez, com um "
          "estalo, e uma lufada morna sobe do escuro.\f"
          "{X} Atrás da porta, uma boca redonda no chão. Degraus de ferro "
          "descem pela parede. Lá embaixo, muito embaixo, luz amarela.")
rule(room="SALA", hot="PORTA_CH", verb="USAR", item="PE", req=["CAP3"],
     text="{X} Romero segura seu braço. - Primeiro as fitas. Todas que "
          "puder. Não quero descer sem saber o que o Ivan viu.")
rule(room="SALA", hot="PORTA_CH", verb="USAR", item="PE",
     text="{X} Romero: - Não. Ainda não sabemos o que é isso.")
rule(room="SALA", hot="PORTA_CH", verb="IR", req=["ABRIU"], go="POCO")
rule(room="SALA", hot="PORTA_CH", verb="IR", text="A porta está soldada.")
rule(room="SALA", hot="VOLTA", verb="IR", go="SUBSOLO")
rule(room="SALA", hot="VOLTA", verb="EXAMINAR", text="O buraco na parede, de volta ao subsolo.")

# =================================================================== CAPÍTULO 3 (o poço)
rule(room="POCO", verb="ENTRAR", forbid=["CHEGOU_POC"], set=["CHEGOU_POC"],
     text="{X} O poço. Redondo, de concreto, um metro e pouco de largura. "
          "Igualzinho à fita.\f{X} Romero aponta a lanterna para baixo. A "
          "luz dela não chega lá. A outra luz, a amarela, chega até aqui.")
romero("POCO", "{X} Romero: - Trezentos e vinte metros, David. Devagar.")
rule(room="POCO", hot="DEGRAUS", verb="EXAMINAR",
     text="{X} Degraus de ferro chumbados na parede, a cada palmo. Novos "
          "demais para 1984.")
rule(room="POCO", hot="LUZ", verb="EXAMINAR",
     text="{X} Lá embaixo, um retângulo de luz amarela. E o cheiro: "
          "carpete molhado.")
rule(room="POCO", hot="DEGRAUS", verb="IR", forbid=["CAP4"], set=["CAP4"], go="NIVEL0",
     text="{X} Vocês descem. Cem degraus, duzentos. Você para de contar.\f"
          "{X} Num certo ponto, o concreto do poço vira papel de parede. "
          "Você não percebe quando.")
rule(room="POCO", hot="DEGRAUS", verb="IR", go="NIVEL0")
rule(room="POCO", hot="LUZ", verb="IR", go="NIVEL0")
rule(room="POCO", hot="SOBE", verb="IR", go="SALA")
rule(room="POCO", hot="SOBE", verb="EXAMINAR", text="A boca do poço, lá em cima.")

# =================================================================== CAPÍTULO 4
rule(room="NIVEL0", verb="ENTRAR", forbid=["CHEGOU_NIV"], set=["CHEGOU_NIV"],
     text="CAPÍTULO 4 - O CASTELINHO\f"
          "{X} Um corredor amarelo. Papel de parede amarelo, carpete úmido, "
          "fileiras de luminárias zumbindo. Não há degraus atrás de vocês. "
          "Só mais corredor.\f"
          "{X} Romero, num fio de voz: - O poço não acaba, David. Ele vira "
          "isto.")
romero("NIVEL0", "{X} Romero: - Lembre da fita três. O Ivan deixou o caminho.")
rule(room="NIVEL0", hot="LUMIN", verb="EXAMINAR", req=["VIU_T3"], forbid=["CONTOU"],
     set=["CONTOU"],
     text="{X} Você conta as luminárias, como o Ivan mandou. Uma. Duas. "
          "Três... a sexta pisca. A sétima está acesa, firme.\f"
          "{X} Bem debaixo da sétima, à direita, uma porta.")
rule(room="NIVEL0", hot="LUMIN", verb="EXAMINAR",
     text="{X} Fileiras e fileiras de luminárias. Todas iguais.")
rule(room="NIVEL0", hot="PORTA_E", verb="IR", forbid=["IGUAL"], set=["IGUAL"],
     notes=["N_IGUAL"],
     text="{X} Vocês passam pela porta. Do outro lado: o mesmo corredor. "
          "A mesma mancha no carpete. A mesma luminária piscando.")
rule(room="NIVEL0", hot="PORTA_E", verb="IR",
     text="{X} O mesmo corredor. Outra vez.")
rule(room="NIVEL0", hot="PORTA_D", verb="IR", req=["CONTOU"], set=["ACHOU_OSH"], go="OSHKOSH")
rule(room="NIVEL0", hot="PORTA_D", verb="IR",
     text="{X} A porta dá no mesmo corredor. Ou num corredor igual. Não "
          "há como saber.")
rule(room="NIVEL0", hot="FUNDO_C", verb="IR",
     text="{X} Vocês andam até o fundo. Leva meia hora. O fundo continua "
          "à mesma distância.")
rule(room="NIVEL0", hot="FUNDO_C", verb="EXAMINAR",
     text="{X} O corredor some num ponto escuro. O zumbido vem de lá.")
rule(room="NIVEL0", hot="PAPEL", verb="EXAMINAR",
     text="{X} Papel de parede amarelo, com um zigue-zague em faixas. Em "
          "alguns pontos, por baixo do papel, se vê concreto. Concreto do "
          "Copan.")
rule(room="NIVEL0", hot="PORTA_E", verb="EXAMINAR", text="Uma porta comum, de madeira.")
rule(room="NIVEL0", hot="PORTA_D", verb="EXAMINAR", text="Outra porta comum. Ou a mesma.")

rule(room="OSHKOSH", verb="ENTRAR", forbid=["CHEGOU_OSH"], set=["CHEGOU_OSH"],
     text="{X} Uma sala aberta, enorme. Carpete encharcado, divisórias "
          "com papel de parede, luminárias até perder de vista.\f"
          "{X} Romero para. - Isto não é brasileiro. Olhe as luminárias. "
          "Olhe a tomada.")
romero("OSHKOSH", "{X} Romero: - Eu morei um ano nos Estados Unidos. Isto é "
                  "uma loja de lá. Vazia.")
rule(room="OSHKOSH", hot="TOMADA", verb="EXAMINAR", forbid=["VIU_TOMADA"], set=["VIU_TOMADA"],
     notes=["N_TOMADA", "N_FOTO"], doc="DOC_FOTO",
     text="{X} Uma tomada americana, de dois pinos chatos, sozinha numa "
          "divisória.\f{X} Você nunca viu uma sala assim. Mas tem a "
          "sensação, absurda, de que um dia muita gente vai ver.")
rule(room="OSHKOSH", hot="TOMADA", verb="EXAMINAR",
     text="{X} A tomada americana. Ninguém liga nada nela há muito tempo.")
rule(room="OSHKOSH", hot="CARPETE", verb="EXAMINAR",
     text="{X} O carpete afunda e solta água a cada passo. Água morna.")
rule(room="OSHKOSH", hot="DIVIS", verb="EXAMINAR",
     text="{X} Divisórias baixas, de escritório, cobertas de papel de "
          "parede. Não dividem nada.")
rule(room="OSHKOSH", hot="VAO", verb="EXAMINAR",
     text="{X} Um vão entre duas divisórias. Do outro lado, a luz muda: "
          "fica mais quente. E há um cheiro de cera de igreja.")
rule(room="OSHKOSH", hot="VAO", verb="IR", req=["VIU_TOMADA"], forbid=["CAP5_PRE"],
     set=["CAP5_PRE"], go="CASTELINHO")
rule(room="OSHKOSH", hot="VAO", verb="IR", req=["VIU_TOMADA"], go="CASTELINHO")
rule(room="OSHKOSH", hot="VAO", verb="IR",
     text="{X} Romero: - Espere. Quero entender onde estamos. Olhe aquela "
          "parede.")
rule(room="OSHKOSH", hot="VOLTA_N", verb="IR", go="NIVEL0")
rule(room="OSHKOSH", hot="VOLTA_N", verb="EXAMINAR", text="O corredor amarelo, por onde vocês vieram.")

rule(room="CASTELINHO", verb="ENTRAR", forbid=["CHEGOU_CAS"], set=["CHEGOU_CAS"],
     text="{X} Uma escada de mármore, larga, subindo em curva. No alto, "
          "um vitral em ogiva. E em toda volta, o papel de parede amarelo, "
          "como se tivesse crescido por cima.\f"
          "{X} Você conhece esta escada. Passou mil vezes em frente à casa, "
          "de ônibus, pela Avenida São João.")
romero("CASTELINHO", "{X} Romero sussurra: - Ele pega o que a gente lembra, "
                     "David. Pega e guarda.")
rule(room="CASTELINHO", hot="ESCADA_M", verb="EXAMINAR", forbid=["VIU_ESCADA"],
     set=["VIU_ESCADA"], notes=["N_ESCADA", "N_1937"], doc="DOC_CASTELINHO",
     text="{X} O Castelinho da Rua Apa. A casa abandonada da esquina, "
          "com as janelas quebradas, onde dizem que se ouvem vozes.\f"
          "{X} Mas aqui está inteira. Limpa. Como antes de 1937.")
rule(room="CASTELINHO", hot="ESCADA_M", verb="EXAMINAR",
     text="{X} A escada de mármore do Castelinho, coberta de papel amarelo "
          "até o corrimão.")
rule(room="CASTELINHO", hot="VITRAL", verb="EXAMINAR",
     text="{R} Um vitral em ogiva, de casa rica dos anos 1910. Atrás dele "
          "não há rua, nem céu. Só luz fluorescente.")
rule(room="CASTELINHO", hot="FILM", verb="EXAMINAR", req=["TEM_FILM"],
     text="{X} O degrau onde estava a filmadora. Para ver a última fita: "
          "USAR, caixa de fitas, aqui.")
rule(room="CASTELINHO", hot="FILM", verb="EXAMINAR",
     text="{X} Uma filmadora portátil, largada num degrau. A luzinha de "
          "bateria ainda acesa.")
rule(room="CASTELINHO", hot="FILM", verb="PEGAR", req=["VIU_ESCADA"], forbid=["TEM_FILM"],
     set=["TEM_FILM", "CAP5"], notes=["N_FILM"],
     text="CAPÍTULO 5 - A ÚLTIMA FITA\f"
          "{X} A filmadora do Ivan. No adesivo, o poço visto de cima. A "
          "bateria marca cheia, depois de dois anos.\f"
          "{X} O compartimento está vazio. Cabe uma fita.")
rule(room="CASTELINHO", hot="FILM", verb="PEGAR", req=["TEM_FILM"],
     text="A filmadora está com você.")
rule(room="CASTELINHO", hot="FILM", verb="PEGAR",
     text="{X} Você está olhando para a escada. Não consegue tirar os "
          "olhos dela.")
rule(room="CASTELINHO", hot="TOPO", verb="EXAMINAR",
     text="{X} No alto da escada, uma porta. Pela fresta de baixo, a luz "
          "é branca. Não amarela.")
rule(room="CASTELINHO", hot="TOPO", verb="IR", req=["VIU_T5"], forbid=["SUBIU_T"],
     set=["SUBIU_T"], go="GUARITA",
     text="{X} Romero sobe na frente. - Vem, David. Tem luz branca.\f"
          "{X} Ele abre a porta e passa. Quando você chega ao alto, a porta "
          "está aberta, e Romero não está do outro lado.")
rule(room="CASTELINHO", hot="TOPO", verb="IR", req=["SUBIU_T"], go="GUARITA")
rule(room="CASTELINHO", hot="TOPO", verb="IR", req=["TEM_FILM"],
     text="{X} Antes de subir, você olha a caixa nos seus braços. Uma fita "
          "sobrou. E agora você tem onde tocá-la.")
rule(room="CASTELINHO", hot="TOPO", verb="IR",
     text="{X} Romero segura seu braço. - Aquela filmadora no degrau. É "
          "do Ivan.")
rule(room="CASTELINHO", hot="FILM", verb="USAR", item="FITAS", req=["TEM_FILM"], forbid=["VIU_T5"],
     set=["VIU_T5"], notes=["N_VOZ"], special="FITA:T5",
     text="{X} A fita de 1987-02 entra na filmadora sem resistência. Você "
          "encosta o olho no visor.")

# =================================================================== CAPÍTULO 5
rule(room="GUARITA", verb="ENTRAR", forbid=["CHEGOU_GUA"], set=["CHEGOU_GUA"],
     text="{X} A portaria do Copan. O balcão, o livro, a televisãozinha, o "
          "elevador.\f{X} Só que a luz é amarela. E o zumbido está em toda "
          "parte, agora, até dentro da sua cabeça.")
rule(room="GUARITA", hot="LIVRO", verb="CONSULTAR", forbid=["LEU_87"], set=["LEU_87"],
     notes=["N_LIVRO87"],
     text="{X} A última página do livro de ocorrências. Data: 3 de "
          "fevereiro de 1987. A letra é a sua.\f"
          "{X} \"Professor Romero subiu e não voltou. Vigia de plantão: "
          "David. Fita deixada na caixa, para quem vier.\"")
rule(room="GUARITA", hot="LIVRO", verb="CONSULTAR",
     text="{X} 3 de fevereiro de 1987. Sua letra.")
rule(room="GUARITA", hot="LIVRO", verb="EXAMINAR",
     text="O livro de ocorrências. Para ler: CONSULTAR.")
rule(room="GUARITA", hot="RUA", verb="EXAMINAR",
     text="{X} Do outro lado do vidro não há Avenida Ipiranga. Há papel de "
          "parede amarelo, até onde a vista alcança.")
rule(room="GUARITA", hot="RUA", verb="IR",
     text="{X} A porta de vidro não abre. Do outro lado, só papel de "
          "parede.")
rule(room="GUARITA", hot="ELEVADOR", verb="IR",
     text="{X} Você aperta o botão. O painel mostra um andar que não "
          "existe e não se mexe.")
rule(room="GUARITA", hot="ELEVADOR", verb="EXAMINAR",
     text="{X} O elevador, parado num andar sem número.")
rule(room="GUARITA", hot="BALCAO", verb="EXAMINAR",
     text="{X} O balcão da guarita. Em cima dele, espaço exato para uma "
          "filmadora apoiada, apontando para você mesmo.")
rule(room="GUARITA", hot="BALCAO", verb="USAR", item="FILMADORA", req=["LEU_87"],
     special="FIMJOGO",
     text="{X} Você apoia a filmadora no balcão, vira a lente para si, e "
          "aperta REC.\f"
          "{X} - Fita... sei lá qual. Fevereiro. Aqui é o David. O vigia do "
          "Copan.\f"
          "{X} Você sabe o resto de cor. Já ouviu.\f"
          "{X} Em 21 de agosto de 1986, às seis da manhã, o vigia da noite "
          "não passou o turno. A parede do subsolo estava inteira, seca, sem "
          "fresta nenhuma.\f"
          "{X} Meses depois, a nova administração achou atrás dela, numa "
          "obra, uma caixa de papelão amarelo. Cheia de fitas.\f"
          "{F} Em 1990, o poço Tango, na Serra do Cachimbo, foi lacrado com "
          "cal. Oficialmente, nenhum teste nuclear aconteceu no Brasil.\f"
          "{F} A foto das salas amarelas foi feita em 2002 e postada sem "
          "nome em 2019. Muita gente reconheceu o lugar. Ninguém sabia dizer "
          "de onde.")
rule(room="GUARITA", hot="BALCAO", verb="USAR", item="FILMADORA",
     text="{X} Ainda não. Antes, você precisa saber o que vai dizer. Olhe "
          "o livro.")

R.extend(LATE)

# =================================================================== inventário
rule(room="INV", hot="CADERNO", verb="EXAMINAR", text="Suas anotações ficam em CADERNO.")
rule(room="INV", hot="MAPA", verb="EXAMINAR", text="Use o verbo MAPA.")
rule(room="INV", hot="PE", verb="EXAMINAR", text="Um pé de cabra da manutenção do Copan.")
rule(room="INV", hot="FITAS", verb="EXAMINAR", doc="DOC_VHS",
     text="{X} A caixa de fitas da Atalaia: 1983-04, 1984-11, 1985-03, "
          "1986-07 e 1987-02.")
rule(room="INV", hot="FILMADORA", verb="EXAMINAR",
     text="{X} A filmadora portátil do Ivan Beck. Bateria cheia. Cabe uma "
          "fita.")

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
