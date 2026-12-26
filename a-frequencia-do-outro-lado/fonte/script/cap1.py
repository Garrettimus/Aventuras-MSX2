# -*- coding: utf-8 -*-
"""Roteiro técnico do Capítulo 1 — A remoção (21 a 23 de agosto de 1966).

A Frequência do Outro Lado (título provisório). Motor e compilador herdados de
Césio-137: O Perigo Invisível. Dados independentes de plataforma.

Categorias (Documento-mestre):
  [FATO]     fato documentado, com fonte
  [DIVERG]   fontes divergem
  [RECONST]  reconstituição visual/espacial
  [FICÇÃO]   criado para a narrativa (inclui a explicação do conto de
             Davi M. Gonzales, que só entra a partir do Capítulo 3)
Marcadores no texto: {F} {D} {R} {X}  -> etiqueta colorida.

Regras de ponto de vista:
  1. Álvaro começa no morro em 21/08/1966, na remoção dos corpos. Não
     presencia nada do que aconteceu entre 17 e 20 de agosto.
  2. Miguel José Viana e Manoel Pereira da Cruz aparecem com os nomes reais.
     Os corpos nunca são descritos além do que a imprensa da época registrou.
  3. As demais pessoas reais têm papéis reais e nomes fictícios.
  4. Nada no Capítulo 1 sugere ainda a explicação do conto.

Fonte principal: reconstrução da PMIG96 a partir de jornais de 1966
  https://pmig96.wordpress.com/2026/05/15/o-caso-das-mascaras-de-chumbo/
"""

# --- Flags -----------------------------------------------------------------
FLAGS = [
    "CHEGOU_ENC", "TRILHA", "CHEGOU_CLA", "LONAS", "ESTEIRA", "IDENT",
    "VISTA", "FOTO_CLA", "CHEGOU_RED", "LEITORA", "CHEGOU_CASA", "AMELIA",
    "CHEGOU_DEL", "DELEG_NAO", "OBJETOS", "FICHA_OBJ", "BILHETE", "MASC",
    "CHEGOU_IML", "LAUDO", "CAMPOS",
]

IMAGES = ["foto_mascaras", "desenho_disco"]

VERBS = ["IR", "EXAMINAR", "CONVERSAR", "PEGAR", "USAR", "CONSULTAR"]

ITEMS = [
    ("CADERNO", "Caderno de anotações"),
    ("CAMERA",  "Câmera fotográfica"),
    ("CRACHA",  "Carteira de imprensa"),
    ("MAPA",    "Mapa de Niterói e Campos"),
    ("GRAVADOR", "Gravador portátil de Miguel", "FITAS"),
    ("ROLOS",    "Rolos de fita", "FITAS"),
    ("GERADOR",  "Gerador de Pulsos", "GERADOR"),
    ("VALVULA",  "Válvula ECL82 nova", "VALVULA"),
]

START_ROOM = "ENCOSTA"

UI = {
    "DATA": "AGO/1966",
    "MAPA_T": "MAPA - NITERÓI E CAMPOS",
    "CREDITO": "Cenário provisório",
}

# --- Textos de abertura ----------------------------------------------------
TITLE_LINES = [
    "A FREQUÊNCIA DO OUTRO LADO",
    "Niterói, 1966",
    "",
    "Adventure histórico em 5 capítulos",
    "(c) 2026 - Garrettimus e I.A.",
]

PROLOGUE = [
    "Este jogo parte de um caso real. Em agosto de 1966, Miguel José Viana "
    "e Manoel Pereira da Cruz, técnicos de televisão de Campos dos "
    "Goytacazes, morreram no Morro do Vintém, em Niterói.\n"
    "A causa das mortes nunca foi determinada.",

    "Cada informação vem marcada:\n"
    "{F} documentado, com fonte\n"
    "{D} as fontes discordam\n"
    "{R} reconstituição\n"
    "{X} criado para a narrativa",

    "Datas, lugares, objetos e o texto dos bilhetes seguem os registros da "
    "época. As demais pessoas reais aparecem com nomes fictícios.\n"
    "A explicação do que aconteceu no morro é ficção, inspirada no conto "
    "de Davi M. Gonzales.",

    "{X} ...Chove sobre o morro. Vejo dois homens de terno deitados na "
    "relva e já não sei se é quarta-feira ou domingo. Lá embaixo, um rapaz "
    "com um caderno começa a subir.",

    "Niterói, domingo, 21 de agosto de 1966.\n"
    "Na véspera, um rapaz que procurava uma pipa encontrou dois corpos no "
    "alto do Morro do Vintém, no bairro de Santa Rosa.",

    "{X} Você é Álvaro Nogueira, repórter da Gazeta Fluminense. Álvaro e o "
    "jornal não existiram.",

    "{X} Sua pauta: descobrir quem eram os dois homens e o que faziam lá em "
    "cima. Sem pôr na boca de ninguém palavras que não estejam registradas.",
]

# --- Documentos (CONSULTAR) ------------------------------------------------
DOCS = {
    "DOC_OBJ": ("FICHA 1 - O QUE ESTAVA NA CLAREIRA",
        "{F} Duas placas de chumbo em forma de óculos escuros, sem furos "
        "para os olhos.\n"
        "{F} Garrafa de água mineral quase vazia, copos de papel-alumínio, "
        "um pacote com duas toalhas.\n"
        "{F} Aliança presa a um par de óculos de leitura, no paletó de "
        "Miguel. Relógio no bolso da calça.\n"
        "{F} Cr$ 157.000 num saco plástico, na calça de Miguel. Cr$ 4.000 "
        "no paletó de Manoel.\n"
        "{F} Lenço com as iniciais A.M.S. Vale do casco da garrafa. "
        "Fósforos, cigarros, jornal de 17 de agosto.\n"
        "{F} Quadrados de celofane com uma substância desconhecida.\n"
        "{D} Passagens de ônibus Niterói-Campos não usadas: só um jornal "
        "as menciona.\n"
        "{F} Na lista não há nenhum aparelho.\n"
        "Fonte: reconstrução PMIG96 a partir de jornais de 1966.\n"
        "Ficha montada para o jogo a partir das fontes. Não reproduz um "
        "documento policial."),
    "DOC_BIL": ("FICHA 2 - OS BILHETES",
        "{F} O bilhete de instruções, escrito à mão, sem pontuação:\n"
        "16:30 Hs. está local determinado\n"
        "18:30 Hs. ingerir capsúla após efeito\n"
        "proteger metais aguardar sinal máscara\n"
        "{D} As transcrições variam entre jornais e livros: \"estar no "
        "local\", \"cápsulas\", \"sinais\".\n"
        "{D} Em setembro, a imprensa diz que a letra não é de nenhum dos "
        "dois. Um exame grafotécnico posterior a atribui a Miguel.\n"
        "{F} Outro papel traz uma prescrição: domingo, 1 cápsula após a "
        "refeição; segunda, 1 em jejum; terça, 1 após a refeição; quarta, "
        "1 ao deitar.\n"
        "{F} Outros papéis: os códigos EY88, ECL82 e 12AU7, equações de "
        "eletrônica e uma folha com a palavra \"banzai\".\n"
        "Fonte: reconstrução PMIG96; Manchete, 10/9/1966; O Cruzeiro, "
        "12/9/1966.\n"
        "Ficha montada para o jogo a partir das fontes."),
    "DOC_LAUDO": ("FICHA 3 - O PRIMEIRO EXAME",
        "{F} Não há sinais de violência nos corpos.\n"
        "{F} Havia sangue na boca e no nariz, e traços de sangue nas folhas "
        "sob os corpos. Nenhum objeto cortante foi encontrado.\n"
        "{F} O primeiro laudo não identifica a causa da morte.\n"
        "{F} O IML não tinha os reagentes necessários para os exames "
        "toxicológicos.\n"
        "{D} A data da morte não é certa. Os corpos foram vistos no sábado, "
        "20, e só recolhidos no domingo, 21.\n"
        "Fonte: reconstrução PMIG96.\n"
        "Ficha montada para o jogo a partir das fontes. Não reproduz o "
        "laudo."),
    "MEMORIA": ("EM MEMÓRIA",
        "Miguel José Viana e Manoel Pereira da Cruz, técnicos de televisão "
        "de Campos dos Goytacazes, morreram no Morro do Vintém, em Niterói, "
        "em agosto de 1966.\n\n"
        "A causa das mortes nunca foi determinada.\n\n"
        "Este jogo é dedicado à memória dos dois e às suas famílias."),
}

# --- Notas do caderno ------------------------------------------------------
NOTES = {
    "N_TRILHA": "{F} Oito trilhas até o alto. Subida pela Rua Andrade Pinto.",
    "N_SABADO": "{F} Corpos vistos sábado (20); polícia só sobe domingo (21).",
    "N_CORPOS": "{F} Dois homens de terno e capa, de costas. Sem sinais de luta.",
    "N_PINDOBA": "{F} Esteira de folhas de pindoba, cortadas, sob os corpos.",
    "N_FOTO":   "{X} Fotografei a esteira de folhas.",
    "N_NOMES":  "{F} Miguel José Viana e Manoel Pereira da Cruz.",
    "N_CAMPOS": "{F} Técnicos de televisão de Campos dos Goytacazes.",
    "N_REPET":  "{F} Ao lado: Morro da Boa Vista, com uma repetidora.",
    "N_LEITORA": "{X} Leitora de Santa Rosa viu uma luz sobre o morro.",
    "N_LUZ":    "{F} 17/8, por volta das 19h: objeto oval laranja, anel de fogo.",
    "N_4MIN":   "{F} A luz durou cerca de 4 minutos. Mãe e três filhos viram.",
    "N_OBJ":    "{F} Placas de chumbo, garrafa, copos de alumínio, toalhas.",
    "N_METAIS": "{F} Aliança presa aos óculos; relógio no bolso, não no pulso.",
    "N_DINH":   "{F} Cr$ 157.000 com Miguel; Cr$ 4.000 com Manoel.",
    "N_LENCO":  "{F} Lenço A.M.S. não identificado.",
    "N_SEMAP":  "{F} Nenhum aparelho entre os objetos.",
    "N_BIL":    "{F} Bilhete: 16:30 no local; 18:30 cápsula; proteger metais.",
    "N_RECEITA": "{F} Prescrição de cápsulas, de domingo a quarta.",
    "N_COD":    "{F} Códigos EY88, ECL82, 12AU7. Significado?",
    "N_MASC":   "{F} Máscaras: chumbo cortado à mão, sem furos para os olhos.",
    "N_HORA":   "{X} A luz das 19h vem logo depois das 18:30 do bilhete.",
    "N_VIOL":   "{F} Sem sinais de violência. Causa da morte não identificada.",
    "N_REAG":   "{F} IML sem reagentes para exames toxicológicos.",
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
    "ENCOSTA": {
        "name": "Vintém - Rua Andrade Pinto",
        "scene": "encosta",
        "date": "21/08/66",
        "hotspots": [
            ("TRILHA",    "trilha de terra", 120, 40, 50, 70),
            ("BOMBEIROS", "bombeiros", 64, 70, 36, 44),
            ("REPORTER",  "repórter de outro jornal", 196, 72, 18, 42),
            ("CASAS",     "casas de Santa Rosa", 0, 64, 56, 48),
            ("CEU",       "céu fechado", 60, 8, 196, 24),
        ],
    },
    "CLAREIRA": {
        "name": "Alto do Morro do Vintém",
        "scene": "clareira",
        "date": "21/08/66",
        "hotspots": [
            ("LONAS",    "corpos cobertos", 70, 92, 110, 22),
            ("ESTEIRA",  "folhas de pindoba", 60, 112, 130, 12),
            ("POLICIAL", "policial", 206, 68, 18, 48),
            ("BOAVISTA", "Morro da Boa Vista", 150, 14, 106, 34),
            ("GRAMA",    "capim em volta", 0, 60, 60, 60),
            ("SAIDA",    "descida", 0, 112, 40, 20),
        ],
    },
    "REDACAO": {
        "name": "Redação da Gazeta",
        "scene": "redacao66",
        "date": "22/08/66",
        "hotspots": [
            ("EDITOR",  "Otávio, o editor", 190, 50, 22, 62),
            ("DIRCE",   "Dirce, a secretária", 26, 64, 22, 50),
            ("MAQUINA", "máquina de escrever", 104, 64, 52, 24),
            ("ARQUIVO", "arquivo", 214, 40, 34, 84),
            ("JANELA",  "janela", 120, 8, 62, 46),
        ],
    },
    "CASA": {
        "name": "Santa Rosa - Dona Amélia",
        "scene": "casa_amelia",
        "date": "23/08/66",
        "hotspots": [
            ("AMELIA", "Dona Amélia", 70, 56, 22, 60),
            ("FILHOS", "as crianças", 104, 82, 40, 34),
            ("JANELA", "janela para o morro", 170, 20, 66, 56),
            ("RADIO",  "rádio", 16, 70, 34, 24),
        ],
    },
    "DELEG": {
        "name": "Delegacia de Niterói",
        "scene": "delegacia",
        "date": "23/08/66",
        "hotspots": [
            ("DELEGADO", "delegado", 182, 54, 26, 60),
            ("MESA",     "objetos apreendidos", 60, 80, 90, 22),
            ("MASCARAS", "placas de chumbo", 74, 76, 30, 10),
            ("PAPEIS",   "bilhetes", 116, 76, 30, 10),
            ("ESCRIVAO", "escrivão", 14, 62, 26, 52),
            ("QUADRO",   "quadro de avisos", 96, 18, 64, 34),
        ],
    },
    "IML": {
        "name": "IML de Niterói",
        "scene": "iml",
        "date": "22/08/66",
        "hotspots": [
            ("LEGISTA",  "legista", 150, 58, 22, 58),
            ("PORTA",    "porta da sala de exames", 186, 28, 50, 86),
            ("CORREDOR", "corredor", 10, 30, 70, 80),
            ("BANCO",    "banco de espera", 84, 92, 56, 20),
        ],
    },
}

# --- Mapa ------------------------------------------------------------------
# (id, nome, flag que libera ou None, destino: sala | "FIM" | None)
MAP = [
    ("VIN", "Morro do Vintém",             None,      "ENCOSTA"),
    ("RED", "Redação (ficção)",            "IDENT",   "REDACAO"),
    ("IML", "IML de Niterói",              "IDENT",   "IML"),
    ("DEL", "Delegacia de Niterói",        "IDENT",   "DELEG"),
    ("SRO", "Santa Rosa - Dona Amélia",   "LEITORA", "CASA"),
    ("CAM", "Campos - rodoviária",         "CAMPOS",  "ROD_CAMPOS"),
    ("OFI", "Campos - oficina de Miguel",  "PASSAGEM", "OFICINA"),
    ("MAN", "Campos - casa de Manoel",     "OSMAR1",  "CASA_MANOEL"),
    ("RNT", "Rodoviária de Niterói",       "VIAGEM",  "ROD_NIT"),
    ("BAR", "Bar e Mercearia São Jorge",   "VALE",    "BAR"),
    ("CBR", "Casa Brasília - armarinho",   "BAR_OK",  "CASA_BRAS"),
    ("FLU", "Fluscop - eletrônica",        "CAPAS_OK", "FLUSCOP"),
    ("AND", "Rua Andrade Pinto",           "FLUSCOP_OK", "ANDRADE"),
    ("ATA", "Praia de Atafona",            "ATAFONA", "ATAFONA"),
    ("RAD", "Casa do radioamador",         "NELSON",  "RADIO"),
    ("OFN", "Campos - oficina, à noite",   "ANTENA",  "OFICINA_N"),
    ("VID", "Campos - Prof. Vidal",        "ENVELOPE", "CASA_VIDAL"),
    ("SAM", "Niterói - Dr. Sampaio",       "VIDAL",   "CONSULT"),
    ("FAR", "Campos - farmácia",           "CARTA",   "FARMACIA"),
    ("DP2", "Delegacia - 2º DP",           "RECEITA", "DELEG2"),
    ("TER", "Santa Rosa - terreno baldio", "PAIVA",   "TERRENO"),
    ("ANN", "Vintém - à noite",            "VALVULA", "ANDRADE_N"),
    ("RDN", "Redação - à noite",           "VOZ",     "REDACAO_N"),
]

END_TEXT = (
    "FIM\n\n"
    "A causa das mortes de Miguel José Viana e Manoel Pereira da Cruz "
    "nunca foi determinada."
)

# --- Regras ----------------------------------------------------------------
R = []
def rule(**k): R.append(k)

# ---------------------------------------------------------------- Encosta
rule(room="ENCOSTA", verb="ENTRAR", forbid=["CHEGOU_ENC"], set=["CHEGOU_ENC"],
     notes=["N_SABADO"],
     text="CAPÍTULO 1 - A REMOÇÃO\f"
          "{F} Domingo de manhã. Policiais, bombeiros, repórteres e "
          "voluntários se juntam no fim da Rua Andrade Pinto para subir o "
          "Morro do Vintém.\f"
          "{F} Os corpos foram vistos ontem à tarde. O policial que atendeu "
          "o telefonema não subiu. A subida ficou para hoje.\f"
          "Setas para cima e para baixo escolhem. Direita ou ESPAÇO "
          "confirma. Esquerda volta à lista de verbos.\f"
          "Na lista de verbos, ESC ou o botão B abre o menu para salvar o "
          "jogo no disquete.")
rule(room="ENCOSTA", hot="TRILHA", verb="EXAMINAR", set=["TRILHA"], notes=["N_TRILHA"],
     text="{F} Os jornais falam em oito trilhas até o alto. Esta começa no "
          "fim da Rua Andrade Pinto.\f"
          "{R} Terra vermelha, encharcada, subindo em zigue-zague pelo mato.")
rule(room="ENCOSTA", hot="TRILHA", verb="IR", req=["TRILHA"], go="CLAREIRA")
rule(room="ENCOSTA", hot="TRILHA", verb="IR",
     text="Antes de subir, veja por onde a equipe vai.")
rule(room="ENCOSTA", hot="BOMBEIROS", verb="EXAMINAR",
     text="{R} Bombeiros com duas macas de lona e cordas.")
rule(room="ENCOSTA", hot="BOMBEIROS", verb="CONVERSAR",
     text="{X} Bombeiro: - Lá em cima é mato fechado e barro. Vamos com "
          "as macas. Quem for subir, que suba atrás da gente.")
rule(room="ENCOSTA", hot="BOMBEIROS", verb="USAR", item="CAMERA",
     text="Você fotografa a equipe antes da subida.")
rule(room="ENCOSTA", hot="REPORTER", verb="EXAMINAR",
     text="{X} Celso Barreto, repórter policial de um jornal concorrente. "
          "Personagem fictício.")
rule(room="ENCOSTA", hot="REPORTER", verb="CONVERSAR",
     text="{X} Celso: - Dois mortos de terno no alto de um morro, rapaz. "
          "Isso é veneno. Escreve o que eu digo.\f"
          "{X} - Mas sobe logo, que a foto boa é de quem chega primeiro.")
rule(room="ENCOSTA", hot="CASAS", verb="EXAMINAR",
     text="{R} Santa Rosa. Casas e quintais sobem até onde começa o mato.")
rule(room="ENCOSTA", hot="CEU", verb="EXAMINAR",
     text="{R} Céu fechado. O chão ainda guarda a chuva dos últimos dias.")

# ---------------------------------------------------------------- Clareira
rule(room="CLAREIRA", verb="ENTRAR", forbid=["CHEGOU_CLA"], set=["CHEGOU_CLA"],
     text="{F} No alto, uma clareira de uns dez metros quadrados. Os dois "
          "homens estão deitados lado a lado.\f"
          "{R} Os bombeiros cobrem os corpos com lona enquanto a perícia "
          "trabalha.")
rule(room="CLAREIRA", hot="LONAS", verb="EXAMINAR", set=["LONAS"], notes=["N_CORPOS"],
     text="{F} Dois homens de terno e capa de chuva, deitados de costas. "
          "Não há sinais de luta.\f"
          "Álvaro não levanta as lonas. O que importa está no que eles "
          "deixaram.")
rule(room="CLAREIRA", hot="LONAS", verb="USAR", item="CAMERA",
     text="Não. Esta foto o jornal não vai ter.")
rule(room="CLAREIRA", hot="ESTEIRA", verb="EXAMINAR", set=["ESTEIRA"], notes=["N_PINDOBA"],
     text="{F} Sob os corpos, uma esteira de folhas de pindoba, uma palmeira "
          "da região. As folhas foram cortadas.\f"
          "Alguém preparou o lugar para deitar.")
rule(room="CLAREIRA", hot="ESTEIRA", verb="USAR", item="CAMERA", set=["FOTO_CLA"],
     notes=["N_FOTO"], text="Você fotografa a esteira de folhas.")
rule(room="CLAREIRA", hot="ESTEIRA", verb="PEGAR",
     text="Nada daqui sai do lugar. É trabalho da perícia.")
rule(room="CLAREIRA", hot="POLICIAL", verb="EXAMINAR",
     text="{X} Um policial cuida dos objetos recolhidos. Personagem "
          "fictício.")
rule(room="CLAREIRA", hot="POLICIAL", verb="CONVERSAR", req=["IDENT"],
     text="{X} Policial: - Já disse o que sei. O resto é com o delegado.")
rule(room="CLAREIRA", hot="POLICIAL", verb="CONVERSAR", req=["LONAS"],
     set=["IDENT"], notes=["N_NOMES", "N_CAMPOS"],
     text="{X} Policial: - Os documentos estavam nos bolsos.\f"
          "{F} Miguel José Viana e Manoel Pereira da Cruz, técnicos de "
          "televisão de Campos dos Goytacazes.\f"
          "{X} Policial: - Tinham umas placas de chumbo no rosto e uns papéis "
          "escritos. Vai tudo para a delegacia. Os corpos vão para o IML.\f"
          "Mapa atualizado. Use MAPA para seguir a investigação.")
rule(room="CLAREIRA", hot="POLICIAL", verb="CONVERSAR",
     text="{X} Policial: - Agora não, rapaz. Olhe primeiro, sem mexer em "
          "nada.")
rule(room="CLAREIRA", hot="POLICIAL", verb="USAR", item="CRACHA",
     text="{X} Policial: - Imprensa já tem demais aqui em cima.")
rule(room="CLAREIRA", hot="BOAVISTA", verb="EXAMINAR", set=["VISTA"], notes=["N_REPET"],
     text="{F} Ao lado, o Morro da Boa Vista, com a torre de uma estação "
          "repetidora.")
rule(room="CLAREIRA", hot="GRAMA", verb="EXAMINAR",
     text="{R} Capim alto em volta. Muita gente pisou nele esta manhã.")
rule(room="CLAREIRA", hot="SAIDA", verb="EXAMINAR",
     text="A trilha por onde vocês subiram.")
rule(room="CLAREIRA", hot="SAIDA", verb="IR", go="ENCOSTA")

# ---------------------------------------------------------------- Redação
rule(room="REDACAO", verb="ENTRAR", forbid=["CHEGOU_RED"], set=["CHEGOU_RED"],
     text="{X} A redação da Gazeta Fluminense, no Centro de Niterói. "
          "Máquinas de escrever, fumaça de cigarro e o telefone que não "
          "para.")
rule(room="REDACAO", hot="EDITOR", verb="EXAMINAR",
     text="{X} Otávio Brandão, o editor. Personagem fictício.")
rule(room="REDACAO", hot="EDITOR", verb="CONVERSAR", req=["CAMPOS"],
     text="{X} Otávio: - Ainda aqui? O ônibus para Campos não espera.")
rule(room="REDACAO", hot="EDITOR", verb="CONVERSAR", req=["BILHETE", "LAUDO"],
     set=["CAMPOS"],
     text="{X} Otávio: - Um bilhete com horário, cápsulas, placas de "
          "chumbo e nenhuma causa de morte. Isso não é crime comum.\f"
          "{X} - Vá a Campos. Quero saber quem eram esses dois e o que "
          "disseram em casa antes de sair.\f"
          "{F} Na quinta-feira, 25, o delegado tem uma reação alérgica, com "
          "manchas vermelhas na pele, depois de manusear as máscaras.\f"
          "Mapa atualizado.")
rule(room="REDACAO", hot="EDITOR", verb="CONVERSAR",
     text="{X} Otávio: - Nomes já temos. Quero o que acharam com eles e do "
          "que morreram. Delegacia e IML. Fatos, não palpites.")
rule(room="REDACAO", hot="DIRCE", verb="EXAMINAR",
     text="{X} Dirce Moraes, secretária da redação. Cuida do arquivo e do "
          "telefone. Personagem fictícia.")
rule(room="REDACAO", hot="DIRCE", verb="CONVERSAR", req=["LEITORA"],
     text="{X} Dirce: - O endereço da leitora está no seu mapa.")
rule(room="REDACAO", hot="DIRCE", verb="CONVERSAR", set=["LEITORA"], notes=["N_LEITORA"],
     text="{X} Dirce: - Álvaro, uma leitora de Santa Rosa telefonou. Diz que "
          "viu uma luz sobre o morro, na quarta-feira à noite, com os "
          "filhos.\f"
          "{X} - Deixou o endereço. Quer falar com alguém do jornal.\f"
          "Mapa atualizado.")
rule(room="REDACAO", hot="MAQUINA", verb="EXAMINAR",
     text="{R} Sua máquina de escrever. A matéria ainda não tem primeira "
          "linha.")
rule(room="REDACAO", hot="MAQUINA", verb="USAR", req=["CAMPOS"],
     text="Você datilografa o que já apurou. Falta o principal: quem eram "
          "os dois.")
rule(room="REDACAO", hot="MAQUINA", verb="USAR",
     text="Ainda não há o que escrever.")
rule(room="REDACAO", hot="ARQUIVO", verb="EXAMINAR",
     text="{X} O arquivo de recortes do jornal. Nada sobre os dois técnicos, "
          "por enquanto.")
rule(room="REDACAO", hot="JANELA", verb="EXAMINAR",
     text="{R} O Centro de Niterói. Lá no fundo, os morros.")

# ---------------------------------------------------------------- Casa de Dona Amélia
rule(room="CASA", verb="ENTRAR", forbid=["CHEGOU_CASA"], set=["CHEGOU_CASA"],
     text="{R} Uma casa simples em Santa Rosa. Da janela se vê o alto do "
          "Vintém.")
rule(room="CASA", hot="AMELIA", verb="EXAMINAR",
     text="{X} Dona Amélia, a leitora que telefonou. Mulher real, nome "
          "fictício.")
rule(room="CASA", hot="AMELIA", verb="CONVERSAR", req=["AMELIA"],
     text="{X} Dona Amélia: - Já contei tudo, moço. Era laranja.")
rule(room="CASA", hot="AMELIA", verb="CONVERSAR", set=["AMELIA"],
     notes=["N_LUZ", "N_4MIN"], image="desenho_disco",
     text="{F} Na noite de quarta-feira, 17 de agosto, por volta das 19 "
          "horas, ela e os três filhos viram um objeto sobre o alto do "
          "Vintém.\f"
          "{F} Grande, arredondado, cor de laranja, com um círculo vermelho "
          "brilhante em toda a volta. Durou uns quatro minutos.\f"
          "{F} A filha mais nova desenha o que viu. O desenho sai na revista O "
          "Cruzeiro de 12 de setembro.\f"
          "{F} Ela só procurou a imprensa depois que o caso saiu nos "
          "jornais.\f"
          "{D} Nada liga essa luz às mortes. Mas a data e a hora ficam "
          "anotadas.")
rule(room="CASA", hot="FILHOS", verb="CONVERSAR",
     text="{X} As crianças contam a história, cada uma de um jeito. Todas "
          "concordam na cor: laranja.")
rule(room="CASA", hot="FILHOS", verb="EXAMINAR",
     text="{X} Três crianças, curiosas com o repórter.")
rule(room="CASA", hot="JANELA", verb="EXAMINAR",
     text="{R} Lá em cima, o mato do Vintém. Daqui não se vê a clareira.")
rule(room="CASA", hot="RADIO", verb="EXAMINAR",
     text="{R} Um rádio de válvulas sobre a cômoda. Toca uma novela.")

# ---------------------------------------------------------------- Delegacia
rule(room="DELEG", verb="ENTRAR", forbid=["CHEGOU_DEL"], set=["CHEGOU_DEL"],
     text="{R} A delegacia. Um ventilador de teto, máquinas de escrever e a "
          "mesa do delegado. Sobre outra mesa, o que veio do morro.")
rule(room="DELEG", hot="DELEGADO", verb="EXAMINAR",
     text="{X} Delegado Artur Mendonça. O papel é real; o nome é fictício.")
rule(room="DELEG", hot="DELEGADO", verb="CONVERSAR", req=["OBJETOS"],
     text="{X} Delegado: - Olhe à vontade, mas não leve nada e não "
          "fotografe os papéis.")
rule(room="DELEG", hot="DELEGADO", verb="CONVERSAR", req=["AMELIA"],
     set=["OBJETOS"], notes=["N_HORA"],
     text="Você conta o que Dona Amélia viu: a luz sobre o morro, às 19 "
          "horas da quarta-feira.\f"
          "{X} Delegado: - Às sete da noite? O bilhete fala em seis e "
          "meia.\f"
          "{X} - Venha ver. Mas os papéis ficam aqui, e nada de fotografia.")
rule(room="DELEG", hot="DELEGADO", verb="CONVERSAR", set=["DELEG_NAO"],
     text="{X} Delegado: - Imprensa? Os papéis são do inquérito. Não é "
          "assunto para jornal.\f"
          "{X} - Se tiver alguma coisa que eu ainda não tenho, aí a gente "
          "conversa.")
rule(room="DELEG", hot="DELEGADO", verb="USAR", item="CRACHA",
     text="{X} Delegado: - Já sei que é da imprensa. Isso não abre "
          "gaveta.")
rule(room="DELEG", hot="MESA", verb="EXAMINAR", req=["OBJETOS"], notes=["N_OBJ", "N_METAIS"],
     text="{F} Duas placas de chumbo, uma garrafa de água quase vazia, "
          "copos de papel-alumínio, duas toalhas e papéis escritos.\f"
          "{F} Uma aliança presa a um par de óculos. Um relógio que estava no "
          "bolso da calça, e não no pulso.\f"
          "Para ver a lista completa, CONSULTAR.")
rule(room="DELEG", hot="MESA", verb="EXAMINAR",
     text="Os objetos estão sob guarda. O delegado não deixa ninguém chegar "
          "perto.")
rule(room="DELEG", hot="MESA", verb="CONSULTAR", req=["OBJETOS"], set=["FICHA_OBJ"],
     notes=["N_DINH", "N_LENCO", "N_SEMAP"], doc="DOC_OBJ",
     text="Dinheiro nos bolsos, relógio e aliança. Não foi um assalto "
          "comum. E nenhum aparelho, embora fossem técnicos.")
rule(room="DELEG", hot="MESA", verb="CONSULTAR",
     text="Primeiro é preciso que o delegado deixe você ver os objetos.")
rule(room="DELEG", hot="MASCARAS", verb="EXAMINAR", req=["OBJETOS"], set=["MASC"],
     notes=["N_MASC"], image="foto_mascaras",
     text="{F} Duas placas de chumbo cortadas à mão, no formato de óculos "
          "escuros, sem furos para os olhos.\f"
          "{F} Numeradas pela perícia: 1 e 2. Cerca de 20 cm de largura, com "
          "um recorte em U para o nariz.\f"
          "Quem pusesse isso no rosto não veria nada.")
rule(room="DELEG", hot="MASCARAS", verb="EXAMINAR",
     text="Daqui só se vê o brilho fosco de duas placas de metal.")
rule(room="DELEG", hot="MASCARAS", verb="PEGAR",
     text="{X} Delegado: - Nem pensar.")
rule(room="DELEG", hot="PAPEIS", verb="CONSULTAR", req=["OBJETOS"], set=["BILHETE"],
     notes=["N_BIL", "N_RECEITA", "N_COD"], doc="DOC_BIL",
     text="Você copia tudo no caderno, letra por letra. Um horário, uma "
          "cápsula, metais, um sinal, uma máscara.")
rule(room="DELEG", hot="PAPEIS", verb="EXAMINAR", req=["OBJETOS"],
     text="Papéis escritos à mão. Para lê-los, CONSULTAR.")
rule(room="DELEG", hot="PAPEIS", verb="EXAMINAR",
     text="Papéis dobrados sobre a mesa do inquérito, longe do seu alcance.")
rule(room="DELEG", hot="PAPEIS", verb="CONSULTAR",
     text="O delegado ainda não deixou você ler os papéis.")
rule(room="DELEG", hot="PAPEIS", verb="USAR", item="CAMERA",
     text="O delegado não deixa fotografar. Você copia o texto no caderno.")
rule(room="DELEG", hot="ESCRIVAO", verb="CONVERSAR",
     text="{X} Escrivão: - O doutor está de mau humor. Não é dia de "
          "perguntas.")
rule(room="DELEG", hot="ESCRIVAO", verb="EXAMINAR",
     text="{X} O escrivão datilografa depoimentos sem levantar os olhos.")
rule(room="DELEG", hot="QUADRO", verb="EXAMINAR",
     text="{R} Avisos, escalas de plantão e retratos de procurados.")

# ---------------------------------------------------------------- IML
rule(room="IML", verb="ENTRAR", forbid=["CHEGOU_IML"], set=["CHEGOU_IML"],
     text="{F} O IML de Niterói está cheio. Além dos dois técnicos, chegou o "
          "corpo de um investigador da polícia, assassinado.")
rule(room="IML", hot="LEGISTA", verb="EXAMINAR",
     text="{X} Dr. Fausto, legista. O papel é real; o nome é fictício.")
rule(room="IML", hot="LEGISTA", verb="CONVERSAR", req=["LAUDO"],
     text="{X} Dr. Fausto: - Quando eu souber de alguma coisa, você lê no "
          "laudo.")
rule(room="IML", hot="LEGISTA", verb="CONVERSAR", set=["LAUDO"],
     notes=["N_VIOL", "N_REAG"], doc="DOC_LAUDO",
     text="{X} Dr. Fausto: - Sinal de violência, nenhum. Causa da morte? Não "
          "sei dizer.\f"
          "{X} - Faltam reagentes para o exame toxicológico. Vai demorar, e "
          "talvez não saia.")
rule(room="IML", hot="PORTA", verb="EXAMINAR",
     text="{R} A porta da sala de exames. Ninguém de fora entra.")
rule(room="IML", hot="PORTA", verb="IR",
     text="Ninguém de fora entra ali.")
rule(room="IML", hot="CORREDOR", verb="EXAMINAR",
     text="{R} Um corredor de azulejos, cheio de policiais e parentes.")
rule(room="IML", hot="BANCO", verb="EXAMINAR",
     text="{R} Um banco de madeira. Alguém esqueceu um jornal de ontem.")

# ---------------------------------------------------------------- Inventário
rule(room="INV", hot="CADERNO", verb="EXAMINAR",
     text="Seu caderno. As anotações ficam em CADERNO.")
rule(room="INV", hot="CADERNO", verb="CONSULTAR", special="CADERNO")
rule(room="INV", hot="CADERNO", verb="IR", special="CADERNO")
rule(room="INV", hot="CAMERA", verb="EXAMINAR",
     text="Câmera com filme. Para fotografar: USAR, câmera, e depois o "
          "objeto.")
rule(room="INV", hot="CAMERA", verb="USAR", special="SELECT")
rule(room="INV", hot="CRACHA", verb="EXAMINAR",
     text="{X} Carteira de imprensa: Álvaro Nogueira, Gazeta Fluminense.")
rule(room="INV", hot="CRACHA", verb="USAR", special="SELECT")
rule(room="INV", hot="MAPA", verb="EXAMINAR",
     text="Mapa de Niterói e Campos, para marcar os locais. Use o verbo MAPA.")
rule(room="INV", hot="MAPA", verb="CONSULTAR", special="MAPA")
rule(room="INV", hot="MAPA", verb="IR", special="MAPA")

import os as _os, re as _re
CAP_START = {1: 0}   # índice da primeira regra de cada capítulo (para as senhas)
for _n, _cap in enumerate(("cap2.py", "cap3.py", "cap4.py", "cap5.py"), start=2):
    CAP_START[_n] = len(R)
    exec(open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), _cap), encoding="utf-8").read())

# ---- Senhas de capítulo (6 letras, A-Z), mostradas na abertura de cada capítulo.
PASSWORDS = {}      # versão em disquete: o progresso é salvo no disco
CHAPTER_ROOM = {}
for _k in R:
    _m = _re.match(r"CAPÍTULO (\d) - ", _k.get("text", "")) if _k.get("verb") == "ENTRAR" else None
    if _m and int(_m.group(1)) in PASSWORDS:
        _c = int(_m.group(1))
        CHAPTER_ROOM[_c] = _k["room"]
        _k["text"] += ("\fSenha do capítulo %d: %s\n"
                       "Anote-a. Na abertura, escolha CONTINUAR COM SENHA para "
                       "voltar a este ponto." % (_c, PASSWORDS[_c]))
assert sorted(CHAPTER_ROOM) == sorted(PASSWORDS), CHAPTER_ROOM
RULES = R
