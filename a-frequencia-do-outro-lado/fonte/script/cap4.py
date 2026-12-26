# -*- coding: utf-8 -*-
"""Roteiro técnico do Capítulo 4 — A receita (4 a 9 de setembro de 1966).

O grupo, a tradução e o Gerador. É o capítulo do conto: tudo o que vem do Universo
Gêmeo é {X}. Os fatos da investigação policial de setembro são {F}
(Jornal de 1966: hipótese de "baixo espiritismo", chefes de terreiro ouvidos,
um general professor de ioga falando em telepatia; o amigo espírita interrogado).
"""

FLAGS += ["CHEGOU_VID", "VIDAL", "CHEGOU_SAM", "CARTA", "CHEGOU_FAR", "CAPSULAS",
          "RECEITA", "CHEGOU_DP2", "PAIVA", "JORNAIS2", "CHEGOU_TER", "GAROTOS",
          "GERADOR"]

ROOMS["CASA_VIDAL"] = {
    "name": "Campos - Prof. Vidal",
    "scene": "casa_vidal",
    "date": "04/09/66",
    "hotspots": [
        ("VIDAL",   "Prof. Vidal", 150, 60, 50, 50),
        ("FOTO",    "fotografia na parede", 40, 20, 40, 30),
        ("ESTANTE", "estante", 190, 14, 60, 90),
        ("VITROLA", "vitrola", 20, 70, 50, 30),
    ],
}
ROOMS["CONSULT"] = {
    "name": "Niterói - consultório",
    "scene": "consultorio",
    "date": "06/09/66",
    "hotspots": [
        ("SAMPAIO",  "Dr. Sampaio", 110, 64, 70, 30),
        ("DIPLOMAS", "diplomas", 30, 16, 60, 30),
        ("COFRE",    "cofre", 200, 60, 40, 50),
        ("MACA",     "maca de exame", 10, 70, 80, 30),
    ],
}
ROOMS["FARMACIA"] = {
    "name": "Campos - farmácia",
    "scene": "farmacia",
    "date": "07/09/66",
    "hotspots": [
        ("TEODORO", "Teodoro, o farmacêutico", 120, 54, 40, 34),
        ("FRASCOS", "frascos", 20, 14, 216, 40),
        ("LIVRO",   "livro de receitas", 60, 80, 40, 10),
        ("BALANCA", "balança", 170, 74, 40, 16),
    ],
}
ROOMS["DELEG2"] = {
    "name": "Delegacia - 2º DP",
    "scene": "delegacia",
    "date": "08/09/66",
    "hotspots": [
        ("PAIVA",   "Investigador Paiva", 176, 60, 60, 40),
        ("JORNAIS", "pilha de jornais", 110, 76, 40, 12),
        ("QUADRO",  "quadro de avisos", 96, 18, 64, 34),
        ("MESA",    "mesa do escrivão", 2, 80, 50, 20),
    ],
}
ROOMS["TERRENO"] = {
    "name": "Santa Rosa - terreno baldio",
    "scene": "terreno",
    "date": "09/09/66",
    "hotspots": [
        ("GAROTOS", "garotos do campo", 70, 96, 90, 20),
        ("BARRACO", "barraco de madeira", 180, 50, 70, 60),
        ("PIPAS",   "pipas no céu", 20, 8, 120, 40),
        ("MORRO",   "o Vintém", 0, 40, 170, 40),
    ],
}

DOCS["DOC_CARTA"] = ("FICHA 7 - A TRADUÇÃO",
    "{X} Carta de filólogos de uma universidade europeia, julho de 1966, "
    "guardada pelo Dr. Sampaio.\n"
    "{X} O idioma das fitas é um dialeto extinto, derivado de línguas "
    "germânicas arcaicas, com termos técnicos sem tradução.\n"
    "{X} Os trechos traduzidos falam de inteligências de um Universo Gêmeo: "
    "matéria invertida, tempo correndo ao contrário. Por isso estariam \"à "
    "frente\" de nós.\n"
    "{X} Elas convidam dois homens a uma visita só de consciência. O corpo "
    "fica.\n"
    "{X} A receita: um campo forte perto de uma antena; um gerador de "
    "pulsos; cápsulas de contraste; placas de chumbo sobre os olhos, para "
    "que localizem os nervos ópticos; nenhum metal no corpo; o fim da tarde "
    "de uma lua nova.\n"
    "Tudo nesta ficha é ficção, inspirada no conto de Davi M. Gonzales.")

DOCS["DOC_RECEITA"] = ("FICHA 8 - A RECEITA E O BILHETE",
    "Bilhete encontrado na clareira, lado a lado com a carta:\n"
    "{F} \"16:30 Hs. está local determinado\"\n"
    "{X} Chegar ao lugar escolhido, perto da antena, antes do anoitecer.\n"
    "{F} \"18:30 Hs. ingerir capsúla após efeito\"\n"
    "{X} Ligar o Gerador e tomar o contraste.\n"
    "{F} \"proteger metais\"\n"
    "{F} A aliança presa aos óculos; o relógio no bolso.\n"
    "{F} \"aguardar sinal máscara\"\n"
    "{X} As placas de chumbo sobre os olhos, à espera do sinal.\n"
    "{F} Por volta das 19h, uma família vê uma luz laranja sobre o morro.\n"
    "{F} 17 de agosto de 1966 foi um dia de lua nova.")

NOTES.update({
    "N_GRUPO":    "{X} Havia um grupo: professores, pilotos, médicos.",
    "N_FILOLOGOS": "{X} Fitas enviadas a filólogos na Europa.",
    "N_SAMPAIO":  "{X} A tradução ficou com o Dr. Sampaio, em Niterói.",
    "N_SOZINHOS": "{X} O grupo não sabia que os dois iriam ao morro.",
    "N_GEMEO":    "{X} A carta fala de um Universo Gêmeo.",
    "N_CONTRASTE": "{X} Cápsulas de \"contraste\", feitas na farmácia.",
    "N_BAIXO":    "{F} Polícia ouve chefes de terreiro: \"baixo espiritismo\".",
    "N_TELEPATIA": "{F} Um general, professor de ioga, fala em telepatia.",
    "N_HABEAS":   "{F} O amigo espírita é interrogado e solto por habeas corpus.",
    "N_MENINO":   "{F} 18/8: um menino viu os dois deitados e avisou um guarda.",
    "N_LEVARAM":  "{X} Garotos mais velhos levaram uma caixa de metal.",
    "N_QUEIMADA": "{X} O Gerador está inteiro, com uma ECL82 queimada.",
})

# ---------------------------------------------------------------- Prof. Vidal
rule(room="CASA_VIDAL", verb="ENTRAR", forbid=["CHEGOU_VID"], set=["CHEGOU_VID"],
     text="CAPÍTULO 4 - A RECEITA\f"
          "{X} ...O professor vai abrir a porta. Ele sempre teve medo do "
          "ridículo. Nós também.\f"
          "{X} Domingo, 4 de setembro. Uma casa de professor em Campos: "
          "livros, uma vitrola, cortinas fechadas.")
rule(room="CASA_VIDAL", hot="VIDAL", verb="EXAMINAR",
     text="{X} Prof. Ernesto Vidal, membro do grupo. Personagem fictício.")
rule(room="CASA_VIDAL", hot="VIDAL", verb="CONVERSAR", req=["VIDAL"],
     text="{X} Vidal: - Procure o Dr. Sampaio. E não ponha meu nome no "
          "jornal.")
rule(room="CASA_VIDAL", hot="VIDAL", verb="CONVERSAR", req=["ENVELOPE"], set=["VIDAL"],
     notes=["N_GRUPO", "N_FILOLOGOS", "N_SAMPAIO"],
     text="Você mostra o envelope vazio, com o nome dele.\f"
          "{X} Vidal fica um tempo calado. Depois fala baixo.\f"
          "{X} - Éramos poucos. Um médico, um piloto, eu, alguns técnicos. "
          "Gente que não podia ser vista estudando vozes no rádio.\f"
          "{X} - Mandei as fitas para filólogos na Europa. A resposta veio em "
          "julho. Ficou com o Dr. Sampaio, em Niterói.\f"
          "{X} - Miguel e Manoel copiaram a parte final. Eu disse que não era "
          "hora.\f"
          "Mapa atualizado.")
rule(room="CASA_VIDAL", hot="VIDAL", verb="CONVERSAR",
     text="{X} Vidal: - Não conheço nenhum técnico de televisão.")
rule(room="CASA_VIDAL", hot="FOTO", verb="EXAMINAR",
     text="{X} Uma fotografia de grupo, homens de terno em volta de uma mesa "
          "com um rádio. No verso: \"Grupo de Estudos - 14/5/1966\".")
rule(room="CASA_VIDAL", hot="ESTANTE", verb="EXAMINAR",
     text="{X} Física, espiritismo, Allan Kardec e um livro de capa preta, "
          "traduzido do russo, sobre Nikola Tesla.")
rule(room="CASA_VIDAL", hot="VITROLA", verb="EXAMINAR",
     text="{R} Uma vitrola com um disco de música erudita.")

# ---------------------------------------------------------------- Dr. Sampaio
rule(room="CONSULT", verb="ENTRAR", forbid=["CHEGOU_SAM"], set=["CHEGOU_SAM"],
     text="{X} Um consultório no Centro de Niterói, depois do horário.")
rule(room="CONSULT", hot="SAMPAIO", verb="EXAMINAR",
     text="{X} Dr. Heitor Sampaio, médico, membro do grupo. Personagem "
          "fictício.")
rule(room="CONSULT", hot="SAMPAIO", verb="CONVERSAR", req=["CARTA"],
     text="{X} Sampaio: - Eu daria tudo para não ter guardado essa carta.")
rule(room="CONSULT", hot="SAMPAIO", verb="CONVERSAR", req=["VIDAL", "FICHA_OBJ"],
     set=["CARTA"], notes=["N_SOZINHOS", "N_GEMEO"], doc="DOC_CARTA",
     text="{X} Sampaio: - Não sei do que o senhor está falando.\f"
          "Você fala das passagens de volta no bolso, do bilhete com a letra "
          "de Miguel, do vizinho, das capas.\f"
          "{X} Sampaio senta. - Eles foram sozinhos. Ninguém do grupo sabia. "
          "Não era para ser agora. Nem assim.\f"
          "{X} Ele abre o cofre e entrega uma carta datilografada.")
rule(room="CONSULT", hot="SAMPAIO", verb="CONVERSAR",
     text="{X} Sampaio: - O consultório está fechado.")
rule(room="CONSULT", hot="DIPLOMAS", verb="EXAMINAR",
     text="{X} Diplomas de medicina e de um curso de radiologia.")
rule(room="CONSULT", hot="COFRE", verb="EXAMINAR",
     text="{X} Um cofre de parede, pintado de verde.")
rule(room="CONSULT", hot="MACA", verb="EXAMINAR",
     text="{R} Uma maca de exame forrada de branco.")

# ---------------------------------------------------------------- Farmácia
rule(room="FARMACIA", verb="ENTRAR", forbid=["CHEGOU_FAR"], set=["CHEGOU_FAR"],
     text="{X} Uma farmácia de manipulação no centro de Campos. Cheiro de "
          "álcool e cânfora.")
rule(room="FARMACIA", hot="TEODORO", verb="EXAMINAR",
     text="{X} Teodoro Lins, farmacêutico. Personagem fictício.")
rule(room="FARMACIA", hot="TEODORO", verb="CONVERSAR", req=["CAPSULAS"],
     text="{X} Teodoro: - Já disse tudo que sei. E disse à polícia também.")
rule(room="FARMACIA", hot="TEODORO", verb="CONVERSAR", req=["CARTA"], set=["CAPSULAS"],
     notes=["N_CONTRASTE"],
     text="Você mostra a cópia da prescrição: domingo, segunda, terça, "
          "quarta.\f"
          "{X} Teodoro: - Fui eu que preparei. O Miguel chamava de "
          "\"contraste\". Trouxe a fórmula escrita.\f"
          "{X} - Nada que fizesse mal a ninguém. Eu conferi. Juro.\f"
          "{F} O exame toxicológico, feito depois, não encontrará veneno "
          "nenhum.")
rule(room="FARMACIA", hot="TEODORO", verb="CONVERSAR",
     text="{X} Teodoro: - Receita, o senhor tem?")
rule(room="FARMACIA", hot="LIVRO", verb="CONSULTAR", req=["CAPSULAS"], set=["RECEITA"],
     doc="DOC_RECEITA",
     text="No livro de receitas, a fórmula do contraste, com a letra de "
          "Miguel. Você põe a carta, a receita e o bilhete lado a lado.\f"
          "Mapa atualizado.")
rule(room="FARMACIA", hot="LIVRO", verb="CONSULTAR",
     text="Receitas e mais receitas. Sem saber o que procurar, nada.")
rule(room="FARMACIA", hot="FRASCOS", verb="EXAMINAR",
     text="{R} Frascos de vidro âmbar com rótulos à mão.")
rule(room="FARMACIA", hot="BALANCA", verb="EXAMINAR",
     text="{R} Uma balança de precisão, com pesinhos de latão.")

# ---------------------------------------------------------------- 2º DP
rule(room="DELEG2", verb="ENTRAR", forbid=["CHEGOU_DP2"], set=["CHEGOU_DP2"],
     notes=["N_HABEAS"],
     text="{F} Desde 1º de setembro, outros policiais cuidam do caso. O amigo "
          "espírita dos técnicos foi levado para depor e saiu por habeas "
          "corpus.")
rule(room="DELEG2", hot="PAIVA", verb="EXAMINAR",
     text="{X} Investigador Paiva. Papel real, nome fictício.")
rule(room="DELEG2", hot="PAIVA", verb="CONVERSAR", req=["PAIVA"],
     text="{X} Paiva: - O guarda já foi ouvido. O menino, também.")
rule(room="DELEG2", hot="PAIVA", verb="CONVERSAR", set=["PAIVA"], notes=["N_MENINO"],
     text="{X} Paiva: - Roubo? Duvido. Deixaram dinheiro no bolso, relógio, "
          "aliança.\f"
          "Você pergunta pelo aparelho que os técnicos levaram.\f"
          "{X} Paiva: - Aparelho? Não havia aparelho nenhum lá em cima.\f"
          "{F} Na manhã de quinta, 18, um menino viu os dois homens deitados "
          "no morro e avisou um patrulheiro, que não fez nada.\f"
          "{X} Paiva: - A molecada de Santa Rosa vive naquele morro, "
          "soltando pipa.\fMapa atualizado.")
rule(room="DELEG2", hot="JORNAIS", verb="EXAMINAR", set=["JORNAIS2"],
     notes=["N_BAIXO", "N_TELEPATIA"],
     text="{F} Manchete do dia: a polícia crê que \"o espiritismo\" gerou a "
          "morte dos técnicos.\f"
          "{F} Chefes de terreiro de Niterói foram ouvidos, sem resultado. Um "
          "general, professor de ioga, disse que experiências de telepatia "
          "podiam ter causado as mortes.")
rule(room="DELEG2", hot="QUADRO", verb="EXAMINAR",
     text="{R} Escalas, avisos e o retrato falado de um assaltante.")
rule(room="DELEG2", hot="MESA", verb="EXAMINAR",
     text="{R} A máquina de escrever do escrivão, coberta com uma capa.")

# ---------------------------------------------------------------- Terreno baldio
rule(room="TERRENO", verb="ENTRAR", forbid=["CHEGOU_TER"], set=["CHEGOU_TER"],
     text="{R} Um terreno baldio ao pé do Vintém. Pipas no céu, uma bola "
          "de capotão, um barraco de tábuas.")
rule(room="TERRENO", hot="GAROTOS", verb="EXAMINAR",
     text="{X} Garotos jogando bola e soltando pipa. Desconfiam de quem chega "
          "de paletó.")
rule(room="TERRENO", hot="GAROTOS", verb="CONVERSAR", req=["GAROTOS"],
     text="{X} - A caixa está no barraco, moço. Pode levar.")
rule(room="TERRENO", hot="GAROTOS", verb="CONVERSAR",
     text="{X} - Polícia? A gente não viu nada, não.")
rule(room="TERRENO", hot="GAROTOS", verb="USAR", item="CRACHA",
     text="{X} - Jornal? Então tira retrato da gente.")
rule(room="TERRENO", hot="GAROTOS", verb="USAR", item="CAMERA", req=["PAIVA"],
     set=["GAROTOS"], notes=["N_LEVARAM"],
     text="Você fotografa o time inteiro e promete a foto no jornal.\f"
          "{X} Um deles fala: - Tinha um menino que viu os homens deitados "
          "lá em cima, na quinta. Ele contou pro guarda.\f"
          "{X} - Depois uns maiores subiram e trouxeram uma caixa de metal, "
          "com umas válvulas. E umas notas de dinheiro, que já gastaram.\f"
          "{X} - A caixa está no barraco.")
rule(room="TERRENO", hot="BARRACO", verb="EXAMINAR", req=["GERADOR"],
     text="O barraco vazio.")
rule(room="TERRENO", hot="BARRACO", verb="EXAMINAR", req=["GAROTOS"], set=["GERADOR"],
     notes=["N_QUEIMADA"],
     text="{X} Embaixo de uns sacos: uma caixa de metal cinza, com "
          "mostradores, chaves e três válvulas. EY88, 12AU7 e uma ECL82 "
          "escurecida, queimada.\f"
          "{X} Na tampa, a lápis: \"GERADOR DE PULSOS\".\f"
          "Você leva a caixa. Com uma válvula nova, ela talvez volte a "
          "funcionar.")
rule(room="TERRENO", hot="BARRACO", verb="EXAMINAR",
     text="{R} Um barraco de tábuas, fechado com arame.")
rule(room="TERRENO", hot="PIPAS", verb="EXAMINAR",
     text="{F} Foi soltando pipa que o rapaz de 18 anos achou os corpos, no "
          "sábado, 20.")
rule(room="TERRENO", hot="MORRO", verb="EXAMINAR",
     text="{R} O Vintém, com seus dois picos. Lá em cima, a clareira.")

# ---------------------------------------------------------------- inventário
rule(room="INV", hot="GERADOR", verb="EXAMINAR",
     text="{X} O Gerador de Pulsos: uma caixa de metal com três válvulas. A "
          "ECL82 está queimada.")
