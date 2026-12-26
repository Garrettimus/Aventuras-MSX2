# -*- coding: utf-8 -*-
"""Roteiro técnico de ZONA DO SILÊNCIO (lado oculto da Lua, 2043).

Motor e compilador herdados de Césio-137 e de A Frequência do Outro Lado.
Este arquivo traz as definições comuns e o Capítulo 1; os capítulos 2 a 5
estão em cap2.py ... cap5.py e são executados no fim deste arquivo.

Categorias:
  [FATO]     fato documentado, com fonte
  [DIVERG]   fontes divergem
  [RECONST]  reconstituição visual/espacial
  [FICÇÃO]   criado para a narrativa
Marcadores no texto: {F} {D} {R} {X}  -> etiqueta colorida.

Regras:
  1. Todas as pessoas de 2043 são fictícias. A ficção vem dos contos
     "E Quando o Céu se Abriu" e "Linha por Linha", de M. V. Garrett:
     a ambientação da base, a criatura e as mortes do primeiro; a
     transmissão linha por linha e a criatura do fundo, do segundo.
  2. Pessoas reais citadas nas fichas aparecem sem nome e só no papel
     que tiveram; nenhuma fala é atribuída a elas.
  3. Os cenários não mostram pessoas: só lugares e objetos.

Fontes das fichas: NASA, JPL, Wikipedia (Luna 3, LK, N1-L3, Daedalus,
Mare Tranquillitatis pit), Astronomy, Planetary Society, Space.com,
Science Museum, History.com, ARRL/ARISS.
"""

# --- Verbos e itens -------------------------------------------------------
VERBS = ["IR", "EXAMINAR", "CONVERSAR", "PEGAR", "USAR", "CONSULTAR"]

ITEMS = [
    ("CADERNO",   "Tablet de campo"),
    ("KIT",       "Kit de ferramentas"),
    ("MAPA",      "Mapa orbital de Dédalo"),
    ("DIARIO_LK", "Diário de bordo do LK", "DIARIO_LK"),
    ("ESTOJOS",   "Estojos de 9x18 mm", "ESTOJOS"),
    ("GRAVADOR",  "Gravador de Carlos", "GRAVADOR"),
    ("REPETIDOR", "Repetidor de rádio", "REPETIDOR"),
]

IMAGES = ["luna3", "verde_hab", "lab_verde", "sstv1", "sstv2", "sstv3", "sstv4", "sstv_fim"]

START_ROOM = "POUSO"

UI = {
    "DATA": "MAR/2043",
    "MAPA_T": "MAPA - CRATERA DÉDALO E ARREDORES",
    "CRED_T": "Ficção com fatos documentados",
    "CRED_CONTOS": "Contos: M. V. Garrett",
}

# --- Textos de abertura ----------------------------------------------------
TITLE_LINES = [
    "ZONA DO SILÊNCIO",
    "Lado oculto da Lua, 2043",
    "",
    "Adventure de horror em 5 capítulos",
    "(c) 2026 - Garrettimus e I.A.",
]

PROLOGUE = [
    "Este jogo é ficção. As pessoas e as missões de 2043 não existiram.\n"
    "Cada informação vem marcada:\n"
    "{F} documentado, com fonte\n"
    "{D} as fontes discordam\n"
    "{R} reconstituição\n"
    "{X} criado para a narrativa",

    "Os fatos sobre a Lua, as sondas e o programa lunar soviético seguem "
    "fontes públicas. O que acontece em Dédalo é ficção, inspirada em dois "
    "contos de M. V. Garrett: \"E Quando o Céu se Abriu\" e \"Linha por "
    "Linha\".",

    "{F} 7 de outubro de 1959. A sonda soviética Luna 3 fotografa pela "
    "primeira vez a face da Lua que nunca se vê da Terra. As fotos chegam "
    "por rádio, linha por linha.",

    "{X} ...Escrevo como as imagens chegavam: devagar, linha por linha. Se "
    "alguém ler isto, não espere a última se formar.",

    "{X} Março de 2043. Há dez dias a Base Dédalo, uma colônia de cinco "
    "cientistas no centro do lado oculto, parou de responder.",

    "{X} Você é Rafael Antunes, engenheiro de comunicações da Agência "
    "Espacial Brasileira, tripulante do módulo de resgate Orfeu. Rafael, o "
    "Orfeu e a base não existiram.",
]

# --- Documentos (CONSULTAR) ------------------------------------------------
DOCS = {
    "DOC_LADO": ("FICHA 1 - O LADO OCULTO",
        "{F} A Lua leva o mesmo tempo para girar em torno de si e para dar a "
        "volta na Terra. Por isso vemos sempre a mesma face.\n"
        "{F} Do lado oculto, pelo mesmo motivo, a Terra nunca aparece no céu.\n"
        "{F} O lado oculto não é escuro: recebe tanto sol quanto o outro. O "
        "dia e a noite lunares duram cerca de duas semanas cada.\n"
        "{F} 7/10/1959: a Luna 3 fotografa o lado oculto. O filme é revelado a "
        "bordo, lido por um feixe de luz e enviado por rádio, linha por linha. "
        "Chegam 17 imagens com ruído.\n"
        "{F} Dezembro de 1968: a tripulação da Apollo 8 é a primeira a ver o "
        "lado oculto com os próprios olhos. Atrás da Lua, perde o rádio.\n"
        "{F} 3/1/2019: a chinesa Chang'e 4 faz o primeiro pouso no lado "
        "oculto. Fala com a Terra pelo satélite Queqiao, posto além da Lua.\n"
        "{F} A cratera Dédalo, de uns 93 km, fica perto do centro do lado "
        "oculto. Protegida do rádio da Terra, já foi proposta para um grande "
        "radiotelescópio.\n"
        "Fontes: NASA; Astronomy; Planetary Society; Wikipedia."),
    "DOC_URSS": ("FICHA 2 - O PROGRAMA LUNAR SOVIÉTICO",
        "{F} Nos anos 1960, a URSS negava disputar a Lua com os EUA. Em "
        "segredo, mantinha dois programas tripulados: um para contornar a Lua "
        "e outro para pousar.\n"
        "{F} O pouso usaria o foguete N1 e o LK, módulo lunar para um único "
        "cosmonauta.\n"
        "{F} O N1 foi lançado quatro vezes, de 1969 a 1972. Falhou nas "
        "quatro.\n"
        "{F} O LK voou três vezes sem tripulação, em órbita da Terra, em 1970 "
        "e 1971: Kosmos 379, 398 e 434. Nunca foi à Lua.\n"
        "{F} O plano previa mandar antes um LK reserva vazio e jipes robôs "
        "Lunokhod, que serviriam de farol para o pouso.\n"
        "{F} O programa parou em 1974 e foi cancelado em 1976. Só em 1989 a "
        "URSS admitiu publicamente que ele existira.\n"
        "Fontes: Wikipedia (LK, N1-L3); Science Museum; History.com."),
    "DOC_PERDIDOS": ("FICHA 3 - OS COSMONAUTAS PERDIDOS",
        "{F} No fim dos anos 1950, dois irmãos radioamadores italianos "
        "montaram uma estação de escuta num bunker abandonado perto de Turim "
        "e passaram a acompanhar os satélites.\n"
        "{D} Nos anos 1960, divulgaram gravações que seriam de cosmonautas "
        "soviéticos em missões secretas que deram errado: pedidos de ajuda, "
        "batimentos cardíacos que enfraquecem.\n"
        "{D} Os irmãos sempre defenderam as gravações. Historiadores do "
        "programa espacial as contestam, e nenhum documento aberto depois "
        "confirmou um cosmonauta perdido.\n"
        "{X} No jogo, o piloto do LK é um cosmonauta que nunca existiu "
        "oficialmente.\n"
        "Fontes: Wikipedia; Space.com; Skeptoid."),
    "DOC_SSTV": ("FICHA 4 - VARREDURA LENTA",
        "{F} A televisão de varredura lenta (SSTV) manda uma imagem parada "
        "por rádio, como som: o tom muda com o brilho de cada ponto, linha "
        "por linha. Uma imagem leva minutos.\n"
        "{F} A Luna 3 usou o mesmo princípio para mandar as fotos do lado "
        "oculto em 1959.\n"
        "{F} Radioamadores do mundo todo recebem imagens SSTV enviadas da "
        "Estação Espacial Internacional, nos eventos do programa ARISS.\n"
        "{F} Em 1991, a antena principal da sonda Galileo, que abria como um "
        "guarda-chuva, abriu só em parte. A missão a Júpiter teve de usar a "
        "antena de baixo ganho, muito mais lenta.\n"
        "{X} Os trajes da Base Dédalo têm um modo de emergência: quando nenhum "
        "canal funciona, a câmera do capacete manda imagens em varredura "
        "lenta.\n"
        "Fontes: Astronomy; ARRL/ARISS; NASA/JPL."),
    "DOC_DIARIO1": ("DIÁRIO DE CARLOS DISCH - PARTE 1",
        "{X} 1/3. Esteban e Ramón voltaram do levantamento do fosso K7, a "
        "noroeste. Lá no fundo, sob a beirada, há um módulo de pouso com CCCP "
        "pintado à mão. Trouxeram uma pistola antiga e uma caixa de balas.\n"
        "{X} 3/3. Esteban viu uma luz esverdeada sobre a borda da cratera, a "
        "noroeste. Todos vimos. A intensidade variava; o brilho pulsava. Meia "
        "hora. Depois apagou. Era uma da manhã.\n"
        "{X} 4/3, madrugada. Acordamos com um clarão verde que não feria os "
        "olhos e passeava por cada canto do alojamento, como se estudasse o "
        "lugar. Um cheiro abominável. E uma coisa de mais de dois metros, de "
        "membros compridos e finos, dedos longos. Parecia ter dois polegares.\n"
        "{X} Juana se levantou devagar e foi até ela: calma, estamos em paz. "
        "A coisa apontou-lhe o dedo, que emitia um pulso contínuo. A pele, a "
        "carne e os músculos de Juana escorreram até os pés. O esqueleto "
        "ficou de pé um instante e desabou. A luz levou o sangue. Depois, a "
        "coisa sumiu dentro dela.\n"
        "{X} 4/3, manhã. A antena da base amanheceu apontada para o chão. "
        "Nenhum de nós mexeu nela. O rádio só dá estática."),
    "DOC_DIARIO2": ("GRAVADOR DE CARLOS - PARTE 2",
        "{X} 4/3, tarde. Esteban pegou o jipe e partiu para o depósito de "
        "emergência ao norte, para tentar a sorte. Não quis passar nem mais "
        "uma noite aqui.\n"
        "{X} 5/3. Turnos de vigia de uma hora. Cada um num módulo. Santiago se "
        "escondeu no depósito. Escondido, não importa: foi encontrado.\n"
        "{X} O feixe acertou-o na cabeça. Ele subiu do chão, os olhos "
        "estouraram e todo o sangue foi sugado pelas órbitas, pela luz, até o "
        "dedo da coisa. Atiramos cadeiras, caixas. Ramón disparou a pistola "
        "do módulo russo. Só ouvimos metal: estampidos e ricochetes.\n"
        "{X} 6/3. Ramón sumiu. O traje dele está no suporte. Lá fora, nenhuma "
        "pegada nova.\n"
        "{X} 7/3. Sou físico de rádio. Não acredito no sobrenatural. Há um "
        "sinal sob o chão, a noroeste: pulsa a cada trinta segundos, em "
        "varredura lenta. Alucinação? Anomalia magnética? A coisa existe? "
        "Onde estão todos? Escurece. Hoje eu devo descobrir."),
    "DOC_LK": ("DIÁRIO DE BORDO DO LK - TRADUÇÃO",
        "{X} Escrito a lápis, em russo. Sem data. A primeira página foi "
        "arrancada. Dana traduz em voz alta.\n"
        "{X} Dia 1. Pouso no ponto R-7. Sem rádio com a Terra, como previsto. "
        "O sinal que a sonda gravou em órbita existe: pulsa a cada trinta "
        "segundos, embaixo de mim.\n"
        "{X} Dia 2. Saí duas vezes. O fosso. Lá no fundo, uma claridade verde "
        "que não fere os olhos.\n"
        "{X} Dia 3. Acordei e o módulo não está onde pousei. Está dentro do "
        "fosso, sob a beirada. Eu estava dentro.\n"
        "{X} Dia 4. Eles não falam. Apontam.\n"
        "{X} Dia 5. O combustível de subida está intacto, mas não há céu sobre "
        "mim. Deixo a pistola. Vou descer para ver.\n"
        "{X} Na última página, só um desenho: uma figura alta, de dedos "
        "longos. Dana conta os polegares. Dois."),
    "MEMORIA": ("ZONA DO SILÊNCIO",
        "Ficção. Os fatos marcados {F} vêm de fontes públicas: NASA, JPL, "
        "Wikipedia, Astronomy, Planetary Society, Space.com e ARRL.\n\n"
        "Baseado nos contos \"E Quando o Céu se Abriu\" e \"Linha por "
        "Linha\", de M. V. Garrett.\n\n"
        "Roteiro, motor e cenários: Garrettimus e I.A.\n"
        "Inspiração: Cesar Chiozzo\n\n"
        "(c) 2026 - Garrettimus"),
}

# --- Notas do caderno ------------------------------------------------------
NOTES = {
    "N_SILENCIO": "{X} Base Dédalo muda há dez dias. Cinco colonos.",
    "N_SEMTERRA": "{F} Do lado oculto a Terra nunca aparece no céu.",
    "N_NOITE":   "{F} Dia e noite lunares: cerca de duas semanas cada.",
    "N_PEGADAS": "{F} Sem vento nem chuva, marcas no regolito duram décadas.",
    "N_TRAJES":  "{X} Cinco suportes de traje, três trajes. Faltam dois.",
    "N_CICLOS":  "{X} Eclusa: 4/3 sai González; 7/3, 03:12, sai Carlos Disch.",
    "N_OSSOS":   "{X} No alojamento, um esqueleto limpo. Sem tecido, sem sangue.",
    "N_JUANA":   "{X} É Juana Ortiz, geóloga da base.",
    "N_LUTA":    "{X} Cadeiras e caixas atiradas contra a parede.",
    "N_CHEIRO":  "{X} Cheiro doce e podre. Não é o cheiro da poeira lunar.",
    "N_POEIRA":  "{F} Astronautas das Apollo: a poeira lunar cheira a pólvora queimada.",
    "N_ENLACE":  "{X} O enlace com o satélite de retransmissão está mudo.",
    "N_RELE":    "{F} Do lado oculto, só se fala com a Terra por um satélite.",
    "N_ANTENA":  "{X} A antena da base aponta 12 graus abaixo do horizonte.",
    "N_DEDOS":   "{X} No aro da antena, marcas de dedos longos demais.",
    "N_JIPE":    "{X} O jipe da base saiu para noroeste. Só há trilha de ida.",
    "N_ROXO":    "{X} As plantas da estufa cresceram roxas e retorcidas.",
    "N_SENHA":   "{X} Senha de Carlos: o dia em que vimos o outro lado.",
    "N_LUNA3":   "{F} Luna 3: primeira foto do lado oculto, 7/10/1959.",
    "N_K7":      "{X} Diário: módulo soviético no fundo do fosso K7.",
    "N_LUZ1":    "{X} 3/3, 01h: luz verde pulsando sobre a borda, meia hora.",
    "N_COISA":   "{X} Coisa de 2 m, dedos longos, dois polegares. Aponta.",
    "N_HOUSTON": "{X} Houston manda procurar os outros quatro.",
}

# --- Respostas padrão por verbo -------------------------------------------
DEFAULTS = {
    "EXAMINAR":  "Nada que mereça anotação.",
    "CONVERSAR": "Não há com quem conversar ali. Use o canal da tripulação.",
    "PEGAR":     "Não há motivo para levar isso.",
    "USAR":      "Isso não ajuda agora.",
    "CONSULTAR": "Nenhum registro sobre isso no seu tablet.",
}

RADIO = ("RADIO", "canal da tripulação", 2, 116, 18, 12)

# --- Localidades -----------------------------------------------------------
# Hotspots: (id, nome, x, y, w, h)   área de cenário = 256 x 136 (visível: y 8 a 128)
ROOMS = {
    "POUSO": {
        "name": "Dédalo - pouso do Orfeu",
        "scene": "pouso", "date": "14/03/43",
        "hotspots": [
            ("BASE",    "módulos da Base Dédalo", 150, 62, 74, 30),
            ("MASTRO",  "mastro da antena", 226, 26, 26, 64),
            ("ORFEU",   "módulo Orfeu", 22, 52, 76, 54),
            ("PEGADAS", "pegadas no regolito", 104, 102, 96, 22),
            ("SOL",     "sol baixo", 2, 34, 28, 22),
            ("CEU",     "céu negro", 96, 10, 120, 30),
            RADIO,
        ],
    },
    "ECLUSA": {
        "name": "Base Dédalo - eclusa",
        "scene": "eclusa", "date": "14/03/43",
        "hotspots": [
            ("TRAJES",  "suporte de trajes", 74, 30, 92, 80),
            ("PAINEL",  "painel da eclusa", 176, 48, 26, 30),
            ("P_HAB",   "porta do alojamento", 206, 36, 22, 66),
            ("P_LAB",   "porta do rádio", 230, 36, 22, 66),
            ("P_EST",   "corredor da estufa", 180, 86, 22, 26),
            ("SAIDA",   "escotilha externa", 6, 30, 58, 72),
            RADIO,
        ],
    },
    "HAB": {
        "name": "Base Dédalo - alojamento",
        "scene": "hab", "date": "14/03/43",
        "hotspots": [
            ("CHAO",     "algo no chão", 98, 96, 64, 22),
            ("CATRES",   "catres", 6, 40, 78, 66),
            ("CADEIRAS", "cadeiras e caixas", 166, 88, 52, 28),
            ("ARMARIO",  "armário de Carlos", 222, 30, 32, 80),
            ("FILTRO",   "filtro de ar", 58, 10, 40, 14),
            ("SAIDA",    "porta da eclusa", 180, 30, 30, 52),
            ("P_DEP",    "porta do depósito", 86, 40, 20, 64),
            RADIO,
        ],
    },
    "LAB": {
        "name": "Base Dédalo - rádio",
        "scene": "lab", "date": "14/03/43",
        "hotspots": [
            ("CONSOLE",  "console de comunicação", 16, 58, 76, 40),
            ("TERMINAL", "terminal de Carlos", 98, 62, 48, 32),
            ("RECEPTOR", "receptor do telescópio", 158, 26, 54, 74),
            ("MAPA_P",   "mapa de Dédalo", 98, 14, 56, 32),
            ("VIGIA",    "vigia", 218, 18, 34, 34),
            ("SAIDA",    "porta da eclusa", 222, 62, 32, 50),
            RADIO,
        ],
    },
    "MASTRO": {
        "name": "Base - mastro da antena",
        "scene": "mastro", "date": "14/03/43",
        "hotspots": [
            ("ANTENA",  "antena de alto ganho", 96, 12, 64, 40),
            ("MOTOR",   "motor de apontamento", 116, 80, 28, 22),
            ("GARAGEM", "abrigo do jipe", 178, 58, 74, 40),
            ("TRILHAS", "trilhas de pneus", 6, 98, 104, 26),
            ("VOLTAR",  "caminho do pouso", 140, 108, 60, 18),
            RADIO,
        ],
    },
    "ESTUFA": {
        "name": "Base Dédalo - estufa",
        "scene": "estufa", "date": "14/03/43",
        "hotspots": [
            ("PLANTAS", "canteiros", 18, 44, 140, 54),
            ("LUZES",   "lâmpadas de cultivo", 18, 10, 200, 16),
            ("BANCADA", "bancada de Ramón", 168, 70, 74, 30),
            ("SAIDA",   "corredor da eclusa", 226, 30, 28, 50),
            RADIO,
        ],
    },
}

# --- Mapa ------------------------------------------------------------------
# (id, nome, flag que libera ou None, destino, flag que esconde [opcional])
MAP = [
    ("POU", "Dédalo - pouso do Orfeu",       None,          "POUSO",  "CAP3"),
    ("ECL", "Base - eclusa",                 "EQUIPE",      "ECLUSA", "CAP3"),
    ("HAB", "Base - alojamento",             "CHEGOU_ECL",  "HAB",    "CAP3"),
    ("LAB", "Base - rádio",                  "CHEGOU_ECL",  "LAB",    "CAP3"),
    ("EST", "Base - estufa",                 "CHEGOU_ECL",  "ESTUFA", "CAP3"),
    ("MAS", "Base - mastro da antena",       "EQUIPE",      "MASTRO", "CAP3"),
    ("PLA", "Planície a noroeste",           "CAP2",        "PLANICIE", "CAP3"),
    ("BOR", "Borda do fosso K7",             "PEGADAS_V",   "BORDA",  "CAP3"),
    ("FOS", "Fundo do fosso K7",             "CHEGOU_FOS",  "FOSSO",  "CAP3"),
    ("LKI", "Interior do LK",                "CHEGOU_LK",   "LK",     "CAP3"),
    ("RDN", "Base - rádio, à noite",         "CAP3",        "LAB_N",  "CAP4"),
    ("HBN", "Base - alojamento, noite",    "CAP3",        "HAB_N",  "CAP4"),
    ("DEP", "Base - depósito, à noite",      "CAP3",        "DEPOSITO", "CAP4"),
    ("ECN", "Base - eclusa, à noite",        "DORMIU",      "ECLUSA_N", "CAP4"),
    ("FSN", "Fosso K7, à noite",             "CAP4",        "FOSSO_N", "CAP5"),
    ("PAS", "A passagem",                    "ABERTA",      "PASSAGEM", "CAP5"),
    ("RD5", "Base - rádio, últ. noite",    "CAP5",        "LAB5"),
    ("ORF", "Orfeu - cabine",                "PARTIDA",     "ORFEU"),
]

END_TEXT = "FIM"

# --- Regras ----------------------------------------------------------------
R = []
def rule(**k): R.append(k)

def radio_default(room, text):
    rule(room=room, hot="RADIO", verb="CONVERSAR", text=text)
    rule(room=room, hot="RADIO", verb="EXAMINAR",
         text="O canal da tripulação, no rádio do traje. Para falar: "
              "CONVERSAR.")

# ---------------------------------------------------------------- Pouso
rule(room="POUSO", verb="ENTRAR", forbid=["CHEGOU_POU"], set=["CHEGOU_POU"],
     notes=["N_SILENCIO"],
     text="CAPÍTULO 1 - SILÊNCIO\f"
          "{X} O Orfeu pousa no fundo da cratera Dédalo, a 600 metros da base. "
          "Nenhuma luz de boas-vindas. Nenhuma voz no rádio.\f"
          "{F} Dédalo, cratera de uns 93 km perto do centro do lado oculto, "
          "fica protegida das emissões de rádio da Terra.\f"
          "{X} Por isso a colônia foi instalada aqui: cinco cientistas "
          "montando um radiotelescópio. Há dez dias, silêncio.\f"
          "Setas para cima e para baixo escolhem. Direita ou ESPAÇO "
          "confirma. Esquerda volta à lista de verbos.\f"
          "Na lista de verbos, ESC ou o botão B abre o menu para salvar o "
          "jogo no disquete.")
rule(room="POUSO", hot="RADIO", verb="CONVERSAR", forbid=["EQUIPE"], set=["EQUIPE"],
     text="{X} Dana Whitaker, a comandante: - Rafael, comunicação é com "
          "você. Descubra por que a base ficou muda.\f"
          "{X} - Ingrid e eu vamos com você. Kenji fica no Orfeu, de olho no "
          "relógio: faltam umas trinta horas para o pôr do sol.\f"
          "Mapa atualizado. Use MAPA para se deslocar.")
rule(room="POUSO", hot="RADIO", verb="CONVERSAR", req=["CAP2"],
     text="{X} Dana: - Houston deu a última posição do jipe deles. "
          "Planície a noroeste. Pegamos o nosso.")
rule(room="POUSO", hot="RADIO", verb="CONVERSAR",
     text="{X} Kenji Mori, no Orfeu: - Daqui vejo as luzes da base. Todas "
          "acesas. E nenhuma janela com gente.")
rule(room="POUSO", hot="RADIO", verb="EXAMINAR",
     text="O canal da tripulação, no rádio do traje. Para falar: CONVERSAR.")
rule(room="POUSO", hot="BASE", verb="EXAMINAR",
     text="{X} Cinco módulos cilíndricos meio enterrados no regolito, para "
          "proteger da radiação. As luzes estão acesas.")
rule(room="POUSO", hot="BASE", verb="IR", req=["EQUIPE"], go="ECLUSA")
rule(room="POUSO", hot="BASE", verb="IR",
     text="Antes, combine com a equipe pelo canal da tripulação.")
rule(room="POUSO", hot="MASTRO", verb="EXAMINAR",
     text="{X} O mastro da antena de alto ganho da base, que fala com o "
          "satélite de retransmissão.")
rule(room="POUSO", hot="MASTRO", verb="IR", req=["EQUIPE"], go="MASTRO")
rule(room="POUSO", hot="MASTRO", verb="IR",
     text="Antes, combine com a equipe pelo canal da tripulação.")
rule(room="POUSO", hot="ORFEU", verb="EXAMINAR",
     text="{X} O Orfeu, módulo de pouso da missão de resgate. Quatro "
          "tripulantes, quatro dias de autonomia na superfície.")
rule(room="POUSO", hot="PEGADAS", verb="EXAMINAR", set=["PEGADAS"], notes=["N_PEGADAS"],
     text="{X} Pegadas de botas por toda parte: semanas de trabalho dos "
          "colonos.\f"
          "{F} Sem vento nem chuva, marcas assim não se apagam. As trilhas "
          "das Apollo ainda aparecem em fotos da sonda LRO, décadas depois.")
rule(room="POUSO", hot="SOL", verb="EXAMINAR", notes=["N_NOITE"],
     text="{F} O dia lunar dura cerca de duas semanas terrestres; a noite, "
          "outras duas.\f"
          "{X} Em Dédalo é fim de tarde: o sol está baixo e as sombras se "
          "esticam por centenas de metros.")
rule(room="POUSO", hot="CEU", verb="EXAMINAR", notes=["N_SEMTERRA"],
     text="{F} Céu negro, mesmo com sol. E sem a Terra: do lado oculto ela "
          "nunca aparece.\f"
          "{X} Pela primeira vez na vida, você não tem para onde olhar de "
          "volta.")

# ---------------------------------------------------------------- Eclusa
rule(room="ECLUSA", verb="ENTRAR", forbid=["CHEGOU_ECL"], set=["CHEGOU_ECL"],
     text="{X} A eclusa completa o ciclo. Pressão normal, ar respirável. "
          "Vocês tiram os capacetes.\f"
          "{X} Ninguém vem receber vocês. O interfone toca em todos os "
          "módulos. Ninguém atende.\f"
          "Mapa atualizado.")
rule(room="ECLUSA", hot="TRAJES", verb="EXAMINAR", set=["TRAJES"], notes=["N_TRAJES"],
     text="{X} Cinco suportes com nomes: Ortiz, Villa, Ibarra, González, "
          "Disch. Três trajes pendurados.\f"
          "{X} Faltam os de Esteban González e de Carlos Disch.")
rule(room="ECLUSA", hot="PAINEL", verb="EXAMINAR",
     text="{X} O registro de ciclos da eclusa. Para ler: CONSULTAR.")
rule(room="ECLUSA", hot="PAINEL", verb="CONSULTAR", set=["CICLOS"], notes=["N_CICLOS"],
     text="{X} 4/3, 10h41: saída, traje de E. González.\f"
          "{X} 7/3, 03h12: saída, traje de C. Disch.\f"
          "{X} Depois disso, nenhum ciclo. Ninguém voltou.")
for _h, _d in (("P_HAB", "HAB"), ("P_LAB", "LAB"), ("P_EST", "ESTUFA")):
    rule(room="ECLUSA", hot=_h, verb="IR", go=_d)
rule(room="ECLUSA", hot="P_HAB", verb="EXAMINAR", text="A porta do alojamento.")
rule(room="ECLUSA", hot="P_LAB", verb="EXAMINAR",
     text="A porta do módulo de rádio. Aqui Carlos Disch trabalhava.")
rule(room="ECLUSA", hot="P_EST", verb="EXAMINAR", text="O corredor que leva à estufa.")
rule(room="ECLUSA", hot="SAIDA", verb="IR", go="POUSO")
rule(room="ECLUSA", hot="SAIDA", verb="EXAMINAR", text="A escotilha para fora.")
radio_default("ECLUSA",
     "{X} Ingrid Solberg, a médica: - Ar limpo, temperatura normal. A base "
     "está viva. Só falta a gente.")

# ---------------------------------------------------------------- Alojamento
rule(room="HAB", verb="ENTRAR", forbid=["CHEGOU_HAB"], set=["CHEGOU_HAB"],
     notes=["N_CHEIRO"],
     text="{X} O alojamento. Cinco catres desfeitos. Cadeiras e caixas "
          "caídas junto à parede.\f"
          "{X} E um cheiro. Doce, podre, que entra pela garganta. Ingrid "
          "cobre o nariz com a manga.")
rule(room="HAB", hot="CHAO", verb="EXAMINAR", forbid=["JUANA"], set=["JUANA"],
     notes=["N_OSSOS"],
     text="{X} Entre os catres, um macacão azul da base, esticado no chão. "
          "Dentro dele, ossos.\f"
          "{X} Um esqueleto inteiro, branco, limpo. Parece um osso exumado, "
          "mas sem nenhum sinal de decomposição.\f"
          "{X} Ingrid se ajoelha. - Não há tecido. Nenhum. Nem sangue. Isso "
          "não acontece em dez dias. Não acontece em dez anos.\f"
          "{X} Dana cobre os restos com uma manta térmica.")
rule(room="HAB", hot="CHAO", verb="EXAMINAR",
     text="{X} A manta térmica sobre os restos. Ninguém quer levantá-la de "
          "novo.")
rule(room="HAB", hot="CHAO", verb="PEGAR", text="Não. Isso fica com Ingrid.")
rule(room="HAB", hot="RADIO", verb="CONVERSAR", req=["JUANA"], forbid=["JUANA_ID"],
     set=["JUANA_ID"], notes=["N_JUANA"],
     text="{X} Ingrid: - A pulseira de identificação ainda está no punho. "
          "Juana Ortiz, geóloga.\f"
          "{X} Dana: - Rafael, preciso de contato com a Terra. Agora.")
radio_default("HAB",
     "{X} Dana: - Ninguém toca em nada sem me avisar.")
rule(room="HAB", hot="CATRES", verb="EXAMINAR",
     text="{X} Cinco catres, dois deles com os lençóis no chão. Saíram com "
          "pressa.")
rule(room="HAB", hot="CADEIRAS", verb="EXAMINAR", notes=["N_LUTA"],
     text="{X} Cadeiras e caixas amassadas contra a parede, como se "
          "tivessem sido atiradas. Usadas como armas.")
rule(room="HAB", hot="FILTRO", verb="EXAMINAR", notes=["N_POEIRA"],
     text="{F} Os astronautas das Apollo diziam que a poeira lunar, dentro "
          "do módulo, tinha cheiro de pólvora queimada.\f"
          "{X} Isto não é pólvora. O filtro funciona, e o cheiro não sai.")
rule(room="HAB", hot="ARMARIO", verb="EXAMINAR", forbid=["POSTAL"], set=["POSTAL"],
     notes=["N_SENHA", "N_LUNA3"], image="luna3",
     text="{X} No armário de Carlos Disch, preso na porta, um cartão-postal "
          "antigo: a primeira foto do lado oculto.\f"
          "{F} Tirada pela Luna 3 em 7 de outubro de 1959 e enviada à Terra "
          "linha por linha.\f"
          "{X} No verso, à mão: \"Minha senha é o dia em que vimos o outro "
          "lado.\"\f"
          "Para ler a ficha sobre o lado oculto: CONSULTAR o armário.")
rule(room="HAB", hot="ARMARIO", verb="CONSULTAR", req=["POSTAL"], set=["FICHA_LADO"],
     doc="DOC_LADO",
     text="Dia, mês e ano: 07101959.")
rule(room="HAB", hot="ARMARIO", verb="CONSULTAR",
     text="Primeiro, examine o armário.")
rule(room="HAB", hot="ARMARIO", verb="EXAMINAR",
     text="{X} O cartão-postal da Luna 3, colado na porta do armário de "
          "Carlos.")
rule(room="HAB", hot="P_DEP", verb="EXAMINAR",
     text="{X} A porta do depósito, onde fica o controle do reator. "
          "Emperrada. Dana: - Depois. Primeiro o rádio.")
rule(room="HAB", hot="P_DEP", verb="IR",
     text="{X} A porta não cede. Dana: - Ingrid cuida disso. Você cuida do "
          "rádio.")
rule(room="HAB", hot="SAIDA", verb="IR", go="ECLUSA")
rule(room="HAB", hot="SAIDA", verb="EXAMINAR", text="A porta da eclusa.")

# ---------------------------------------------------------------- Rádio
rule(room="LAB", verb="ENTRAR", forbid=["CHEGOU_LAB"], set=["CHEGOU_LAB"],
     text="{X} O módulo de rádio. Monitores ligados, uma xícara com café "
          "seco. Na cadeira, o casaco de Carlos Disch.")
rule(room="LAB", hot="CONSOLE", verb="CONVERSAR", req=["ANTENA_OK", "DIARIO1"],
     forbid=["CAP2"], set=["CAP2"], notes=["N_HOUSTON"],
     text="{X} - Houston, aqui Antunes, na Base Dédalo. Está me ouvindo?\f"
          "{X} Dois segundos de atraso. Depois a voz do controle de missão: "
          "- Antunes, ouvimos. Graças a Deus. Relate.\f"
          "Você relata: a base vazia, os restos de Juana Ortiz, a antena "
          "apontada para o chão, o diário de Carlos.\f"
          "{X} Houston: - Procurem os outros quatro. O jipe deles tem baliza. "
          "Última posição: planície a noroeste, perto do fosso K7.\f"
          "{X} Houston: - E, Antunes... repita o que o diário diz sobre o "
          "módulo soviético.\f"
          "Você repete. Do outro lado, um silêncio longo demais.\f"
          "Mapa atualizado.")
rule(room="LAB", hot="CONSOLE", verb="CONVERSAR", req=["CAP2"],
     text="{X} Houston: - Dédalo, aguardamos notícias do jipe.")
rule(room="LAB", hot="CONSOLE", verb="CONVERSAR", req=["ANTENA_OK"],
     text="{X} O enlace voltou. Antes de chamar Houston, descubra o que "
          "aconteceu aqui. O diário de Carlos está no terminal.")
rule(room="LAB", hot="CONSOLE", verb="CONVERSAR",
     text="Só estática. Primeiro descubra por que o enlace caiu.")
rule(room="LAB", hot="CONSOLE", verb="EXAMINAR", forbid=["ENLACE_MUDO"], set=["ENLACE_MUDO"],
     notes=["N_ENLACE", "N_RELE"],
     text="{X} O console liga normalmente. O rádio da base funciona. Mas o "
          "enlace com o satélite de retransmissão está mudo.\f"
          "{F} Do lado oculto não há linha direta com a Terra. Em 2019, a "
          "Chang'e 4 só falava com a China pelo satélite Queqiao.\f"
          "Para ver a telemetria da antena: CONSULTAR o console.")
rule(room="LAB", hot="CONSOLE", verb="EXAMINAR", req=["ANTENA_OK"],
     text="{X} Enlace ativo. Sinal forte do satélite.")
rule(room="LAB", hot="CONSOLE", verb="EXAMINAR",
     text="{X} O enlace continua mudo.")
rule(room="LAB", hot="CONSOLE", verb="CONSULTAR", req=["ENLACE_MUDO"], forbid=["ANTENA_BAIXA"],
     set=["ANTENA_BAIXA"], notes=["N_ANTENA"],
     text="{X} Telemetria da antena de alto ganho: elevação, menos 12 "
          "graus.\f"
          "{X} A antena não aponta para o satélite. Aponta para o chão.\f"
          "O motor de apontamento fica no pé do mastro, lá fora.")
rule(room="LAB", hot="CONSOLE", verb="CONSULTAR", req=["ANTENA_OK"],
     text="{X} Elevação: 31 graus. Apontada para o satélite.")
rule(room="LAB", hot="CONSOLE", verb="CONSULTAR", req=["ANTENA_BAIXA"],
     text="{X} Elevação: menos 12 graus. Para o chão.")
rule(room="LAB", hot="CONSOLE", verb="CONSULTAR",
     text="Primeiro examine o console.")
rule(room="LAB", hot="TERMINAL", verb="EXAMINAR", req=["DIARIO1"],
     text="{X} O diário de Carlos para no dia 4. O resto, se existe, não "
          "está aqui.")
rule(room="LAB", hot="TERMINAL", verb="EXAMINAR", req=["POSTAL", "FICHA_LADO"],
     set=["DIARIO1"], notes=["N_K7", "N_LUZ1", "N_COISA"], doc="DOC_DIARIO1",
     text="Você digita 07101959. O terminal abre o diário de Carlos Disch.\f"
          "{X} Ingrid lê por cima do seu ombro e se afasta sem dizer nada.")
rule(room="LAB", hot="TERMINAL", verb="EXAMINAR", req=["POSTAL"],
     text="Oito dígitos. A data da Luna 3, mas em que ordem? Consulte a "
          "ficha no armário de Carlos.")
rule(room="LAB", hot="TERMINAL", verb="EXAMINAR",
     text="{X} O terminal pessoal de Carlos pede uma senha de oito "
          "dígitos.")
rule(room="LAB", hot="TERMINAL", verb="CONSULTAR", req=["DIARIO1"], doc="DOC_DIARIO1")
rule(room="LAB", hot="TERMINAL", verb="CONSULTAR",
     text="O terminal pede senha. Para tentar: EXAMINAR.")
rule(room="LAB", hot="RECEPTOR", verb="EXAMINAR",
     text="{X} O receptor do protótipo do radiotelescópio. Grava ruído do "
          "céu, dia e noite. Hoje, só chiado.")
rule(room="LAB", hot="MAPA_P", verb="EXAMINAR",
     text="{X} Mapa de Dédalo e arredores. Um fosso a noroeste, fora da "
          "cratera, marcado à caneta: K7.")
rule(room="LAB", hot="VIGIA", verb="EXAMINAR",
     text="{R} O mastro da antena, a poucos metros. O prato está virado "
          "para baixo.")
rule(room="LAB", hot="SAIDA", verb="IR", go="ECLUSA")
rule(room="LAB", hot="SAIDA", verb="EXAMINAR", text="A porta da eclusa.")
radio_default("LAB", "{X} Dana: - Conseguiu alguma coisa, Rafael?")

# ---------------------------------------------------------------- Mastro
rule(room="MASTRO", verb="ENTRAR", forbid=["CHEGOU_MAS"], set=["CHEGOU_MAS"],
     text="{X} O pé do mastro, ao lado do abrigo do jipe. A antena, lá em "
          "cima, olha para o chão como uma flor murcha.")
rule(room="MASTRO", hot="ANTENA", verb="EXAMINAR", req=["ANTENA_OK"], notes=["N_DEDOS"],
     text="{X} A antena aponta de novo para o céu negro, para o satélite que "
          "você não vê.\f"
          "{X} No aro, os amassados em fila continuam lá. Marcas de dedos "
          "longos demais.")
rule(room="MASTRO", hot="ANTENA", verb="EXAMINAR", notes=["N_DEDOS"],
     text="{X} O prato de dois metros está virado para baixo. No aro, "
          "amassados em fila, como marcas de dedos.\f"
          "{X} Dedos longos demais.")
rule(room="MASTRO", hot="MOTOR", verb="EXAMINAR",
     text="{X} A caixa do motor de apontamento. Fechada com quatro "
          "parafusos.")
rule(room="MASTRO", hot="MOTOR", verb="USAR", item="KIT", req=["ANTENA_BAIXA"],
     forbid=["ANTENA_OK"], set=["ANTENA_OK"],
     text="{X} Você abre a caixa. O motor está bom; ninguém o comandou. A "
          "engrenagem foi forçada à mão, de fora.\f"
          "{X} Você destrava, realinha e manda o prato de volta para o "
          "satélite. O sinal entra no rádio do traje.\f"
          "{X} Dana: - Enlace no ar! Volte ao rádio e chame Houston.")
rule(room="MASTRO", hot="MOTOR", verb="USAR", item="KIT", req=["ANTENA_OK"],
     text="Já está consertado.")
rule(room="MASTRO", hot="MOTOR", verb="USAR", item="KIT",
     text="Antes de abrir qualquer coisa, veja no console da base o que está "
          "errado.")
rule(room="MASTRO", hot="GARAGEM", verb="EXAMINAR",
     text="{X} O abrigo do jipe da base. Vazio. Cabos de recarga caídos no "
          "chão.")
rule(room="MASTRO", hot="TRILHAS", verb="EXAMINAR", set=["TRILHAS"], notes=["N_JIPE"],
     text="{X} Trilhas de pneus saem do abrigo para noroeste, em linha reta. "
          "Nenhuma trilha de volta.")
rule(room="MASTRO", hot="VOLTAR", verb="IR", go="POUSO")
rule(room="MASTRO", hot="VOLTAR", verb="EXAMINAR", text="O caminho até o Orfeu.")
radio_default("MASTRO", "{X} Kenji, do Orfeu: - Estou vendo você daqui. Cuidado com "
              "o cabo de força do mastro.")

# ---------------------------------------------------------------- Estufa
rule(room="ESTUFA", verb="ENTRAR", forbid=["CHEGOU_EST"], set=["CHEGOU_EST"],
     text="{X} A estufa de Ramón Ibarra, o botânico. Lâmpadas de cultivo "
          "acesas, calor úmido.")
rule(room="ESTUFA", hot="PLANTAS", verb="EXAMINAR", notes=["N_ROXO"],
     text="{X} Alface, soja, feijão. Não secaram em dez dias: cresceram. "
          "Roxas, retorcidas, de folhas grossas.\f"
          "{X} Ingrid: - Isso não é falta de cuidado. É outra coisa.")
rule(room="ESTUFA", hot="PLANTAS", verb="PEGAR",
     text="{X} Ingrid: - Não toque. Vou colher amostras com luvas.")
rule(room="ESTUFA", hot="LUZES", verb="EXAMINAR",
     text="{X} Lâmpadas de cultivo, num ciclo automático de doze horas.")
rule(room="ESTUFA", hot="BANCADA", verb="EXAMINAR",
     text="{X} As anotações de Ramón. A última, a lápis: \"6/3 - não "
          "durmo. Ouço metal.\"")
rule(room="ESTUFA", hot="SAIDA", verb="IR", go="ECLUSA")
rule(room="ESTUFA", hot="SAIDA", verb="EXAMINAR", text="O corredor da eclusa.")
radio_default("ESTUFA", "{X} Ingrid: - Rafael, você está ouvindo um zumbido? Não? Então "
              "sou eu.")

# ---------------------------------------------------------------- Inventário
rule(room="INV", hot="CADERNO", verb="EXAMINAR",
     text="Seu tablet de campo. As anotações ficam em CADERNO.")
rule(room="INV", hot="CADERNO", verb="CONSULTAR", special="CADERNO")
rule(room="INV", hot="CADERNO", verb="IR", special="CADERNO")
rule(room="INV", hot="KIT", verb="EXAMINAR",
     text="Kit de ferramentas: chaves, martelo de amostras, alicate, fita. "
          "Para usar: USAR, kit, e depois o objeto.")
rule(room="INV", hot="KIT", verb="USAR", special="SELECT")
rule(room="INV", hot="MAPA", verb="EXAMINAR",
     text="Mapa orbital de Dédalo e arredores. Use o verbo MAPA.")
rule(room="INV", hot="MAPA", verb="CONSULTAR", special="MAPA")
rule(room="INV", hot="MAPA", verb="IR", special="MAPA")

import os as _os, re as _re
CAP_START = {1: 0}
for _n, _cap in enumerate(("cap2.py", "cap3.py", "cap4.py", "cap5.py"), start=2):
    CAP_START[_n] = len(R)
    exec(open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), _cap), encoding="utf-8").read())

# ---- versão em disquete: sem senhas; o progresso é salvo no disco
PASSWORDS = {}
CHAPTER_ROOM = {}
RULES = R

# ---- flags: todas as que aparecem no roteiro, na ordem em que surgem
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
