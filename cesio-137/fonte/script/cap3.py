# -*- coding: utf-8 -*-
"""Roteiro técnico do Capítulo 3 — O brilho azul (ferro-velho da Rua 26-A).

Executado dentro do namespace de cap1.py.
Outubro de 1987: o ferro-velho está isolado e as equipes técnicas trabalham.
Helena observa de fora e organiza os registros na redação (espaço fictício).

Cuidados (Documento-mestre 2.2 e Dossiê 11):
  - o brilho não é tratado como sobrenatural; o jogo não arrisca uma explicação
    física que as fontes consultadas não detalham;
  - Leide das Neves Ferreira aparece só em registro, com sobriedade; nunca como
    personagem, imagem ou objeto;
  - nenhum fragmento é recolhido pelo jogador.

Fontes: Gov. de Goiás, "A percepção dos envolvidos"; Dossiê histórico do projeto;
relatório técnico em osti.gov (horários da compra e do brilho); AIEA.
"""

IMAGES += ["brilho"]

FLAGS += ["CHEGOU_R26", "FICHA5", "COMERC", "REDACAO", "CHEGOU_RED", "FICHA6", "RUAP19"]

ROOMS["RUA26A"] = {
    "name": "Rua 26-A - Setor Aeroporto",
    "scene": "rua26a",
    "hotspots": [
        ("MURO",     "muro do ferro-velho", 160, 54, 96, 36),
        ("SUCATA",   "tábuas no chão", 184, 92, 66, 16),
        ("TECNICOS", "técnicos", 108, 62, 40, 46),
        ("BAR",      "bar do outro lado", 0, 30, 60, 70),
        ("DONO_BAR", "dono do bar", 40, 62, 18, 46),
        ("PLACA",    "placa de PARE", 148, 82, 18, 30),
    ],
}

ROOMS["REDACAO"] = {
    "name": "Redação do jornal",
    "scene": "redacao",
    "hotspots": [
        ("MESA",     "mesa de Helena", 60, 84, 130, 40),
        ("MAQUINA",  "máquina de escrever", 96, 70, 50, 22),
        ("ARQUIVO",  "arquivo de fichas", 196, 40, 50, 80),
        ("MAPA_P",   "mapa na parede", 20, 20, 80, 50),
        ("JANELA_R", "janela", 120, 10, 60, 40),
    ],
}

DOCS["FICHA5"] = ("FICHA 5 - O FERRO-VELHO E O BRILHO",
    "{F} 18/9, à tarde: Devair Alves Ferreira compra o conjunto, um "
    "cilindro de metal de cerca de 98 kg, e o deixa no quintal do "
    "ferro-velho, na Rua 26-A.\n"
    "{F} À noite, por volta das 21h, ele nota que a peça emite um brilho "
    "azulado no escuro.\n"
    "{F} Fascinado, leva o material para dentro de casa. Familiares, "
    "amigos e vizinhos vêm ver.\n"
    "{F} Em 21/9, Devair já havia extraído o pó de dentro da cápsula.\n"
    "{F} Entre 22 e 24/9, funcionários do ferro-velho manuseiam pedaços "
    "do revestimento, tentando tirar o resto do chumbo.\n"
    "{F} O brilho vinha do cloreto de césio, o material radioativo. Não "
    "vinha do chumbo, que era só a blindagem.\n"
    "{F} O pó parecia sal de cozinha e, no escuro, brilhava em azul.\n"
    "As fontes consultadas registram o brilho, mas não detalham sua causa "
    "física. O jogo não arrisca uma explicação.\n"
    "{F} O essencial: a radiação que causava dano não se via. O brilho "
    "atraía as pessoas; o perigo era invisível.\n"
    "Fontes: Gov. de Goiás; relatório técnico (osti.gov); AIEA; SES-GO, "
    "Césio 137 - 37 anos (2024).\n"
    "Ficha montada para o jogo. Não reproduz um documento de 1987.")

DOCS["FICHA6"] = ("FICHA 6 - OS FRAGMENTOS SE ESPALHAM",
    "{F} 21/9: Devair mostra fragmentos do material a um amigo. Pequenas "
    "porções seguem para outras casas, às vezes nos bolsos das roupas.\n"
    "{F} Atraídas pela luminosidade, algumas pessoas passam o pó no "
    "próprio corpo. Nada no material, nem cheiro, nem aparência, "
    "indicava perigo.\n"
    "{F} 24/9: Ivo Alves Ferreira, irmão de Devair, leva fragmentos para "
    "casa. Sua filha, Leide das Neves Ferreira, de seis anos, tem contato "
    "com o pó e ingere partículas junto com a comida.\n"
    "{F} Leide foi uma das pessoas mais gravemente atingidas pelo "
    "acidente.\n"
    "{D} Endereços: a residência de Ivo e o segundo ferro-velho ligado a "
    "ele não devem ser confundidos. As fontes divergem sobre o endereço "
    "da residência.\n"
    "{F} Duas trajetórias começam aqui: a dos fragmentos, de mão em mão, "
    "e a das peças, que seguem para outros ferros-velhos.\n"
    "Fontes: Dossiê histórico do projeto; Gov. de Goiás; MPF.\n"
    "Ficha montada para o jogo. Não reproduz um documento de 1987.")

NOTES.update({
    "N_R26_ISO":  "{R} Rua 26-A: ferro-velho isolado; equipes técnicas trabalhando.",
    "N_BRILHO":   "{F} 18/9, por volta das 21h: Devair nota o brilho azul.",
    "N_CASA_D":   "{F} O material vai para dentro da casa; muita gente vem ver.",
    "N_CSCL":     "{F} O brilho vinha do cloreto de césio, não do chumbo.",
    "N_INVIS":    "{F} O brilho atraía; o perigo era invisível.",
    "N_FUNC":     "{F} 22 a 24/9: funcionários manuseiam o revestimento.",
    "N_COMERC":   "{X} Dono do bar: a freguesia sumiu depois da notícia.",
    "N_FRAG":     "{F} 21/9 em diante: fragmentos levados para outras casas.",
    "N_IVO":      "{F} 24/9: Ivo leva fragmentos para casa; Leide é atingida.",
    "N_DUAS":     "{F} Duas trajetórias: fragmentos de mão em mão e peças vendidas.",
    "N_END_IVO":  "{D} Endereço da residência de Ivo diverge entre as fontes.",
})

# --- Chegada à Rua 26-A
rule(room="RUA26A", verb="ENTRAR", forbid=["CHEGOU_R26"], set=["CHEGOU_R26"],
     notes=["N_R26_ISO"],
     text="CAPÍTULO 3 - O BRILHO AZUL\f"
          "Cinco dias depois da retirada do equipamento, a peça chegou a um "
          "ferro-velho no Setor Aeroporto.\f"
          "O que parecia só metal para vender passaria a chamar a atenção "
          "por uma coisa inesperada: um brilho azul no escuro.\f"
          "{R} Outubro. O ferro-velho está isolado. Equipes técnicas "
          "trabalham com detectores.")

rule(room="RUA26A", hot="MURO", verb="EXAMINAR",
     text="{R} Um muro alto de chapas marrons. Por trás, uma casa branca e "
          "árvores escuras. A rua é de terra.\f"
          "Cenário desenhado a partir de fotografia do próprio ferro-velho, "
          "feita pela CNEN em 1987 (CRCN-CO/CNEN).\f"
          "Os registros sobre o que aconteceu aqui podem ser consultados "
          "(CONSULTAR).")
rule(room="RUA26A", hot="MURO", verb="CONSULTAR", set=["FICHA5", "REDACAO"],
     notes=["N_BRILHO", "N_CASA_D", "N_CSCL", "N_INVIS", "N_FUNC"], doc="FICHA5",
     image="brilho",
     text="{R} Reconstituição: o que os relatos descrevem, um brilho "
          "azulado no escuro. Não é fotografia.\f"
          "Os registros não bastam para entender por onde o material "
          "andou. Helena precisa organizar tudo.\f"
          "Mapa atualizado: Redação do jornal.")
rule(room="RUA26A", hot="MURO", verb="IR",
     text="Não. Só as equipes técnicas entram.")
rule(room="RUA26A", hot="SUCATA", verb="EXAMINAR",
     text="{R} Tábuas e restos de madeira amontoados junto ao muro.")
rule(room="RUA26A", hot="SUCATA", verb="PEGAR",
     text="Nada sai daqui, a não ser pelas mãos das equipes.")
rule(room="RUA26A", hot="PLACA", verb="EXAMINAR",
     text="{F} Uma placa de PARE na esquina. Ela aparece na fotografia do "
          "ferro-velho feita pela CNEN em 1987.\f"
          "{F} O endereço do lote, segundo a legenda de uma foto do CARA: "
          "Rua 26-A, quadra 7, lote 30, Setor Aeroporto.")
rule(room="RUA26A", hot="TECNICOS", verb="EXAMINAR",
     text="{R} Técnicos de macacão, com detectores, medem o chão e as peças. "
          "Representação genérica, sem identificar ninguém.")
rule(room="RUA26A", hot="TECNICOS", verb="CONVERSAR",
     text="{X} Técnico: - Área isolada. Por favor, mantenha distância.")
rule(room="RUA26A", hot="TECNICOS", verb="USAR", item="CAMERA",
     text="Você fotografa de longe, sem atrapalhar o trabalho.")
rule(room="RUA26A", hot="BAR", verb="EXAMINAR",
     text="{X} Um bar pequeno, quase vazio. Lugar fictício.")
rule(room="RUA26A", hot="DONO_BAR", verb="EXAMINAR",
     text="{X} O dono do bar. Personagem fictício.")
rule(room="RUA26A", hot="DONO_BAR", verb="CONVERSAR", req=["COMERC"],
     text="{X} Dono do bar: - Mais não sei. Só sei que ninguém vem mais aqui.")
rule(room="RUA26A", hot="DONO_BAR", verb="CONVERSAR", set=["COMERC"], notes=["N_COMERC"],
     text="{X} Dono do bar: - Depois que deu no jornal, a freguesia sumiu. "
          "Tem gente que nem passa nesta calçada.\f"
          "{X} - Falavam de um pó que brilhava. Eu nunca vi. Sei o que o "
          "povo contava.\f"
          "{F} O medo atingiu o comércio: havia receio de comprar "
          "mercadorias de Goiânia e alimentos produzidos em Goiás.")
rule(room="RUA26A", hot="DONO_BAR", verb="USAR", item="CRACHA",
     text="{X} Dono do bar: - Jornal? Escreve aí que a gente não tem culpa.")

# --- Redação (fictícia)
rule(room="REDACAO", verb="ENTRAR", forbid=["CHEGOU_RED"], set=["CHEGOU_RED"],
     text="{X} A redação do jornal. Espaço fictício.\f"
          "Na mesa de Helena, as anotações dos últimos dias. Falta juntar as "
          "peças.")
rule(room="REDACAO", hot="MESA", verb="EXAMINAR",
     text="{X} Papéis, recortes, o caderno aberto. Helena trabalha aqui.")
rule(room="REDACAO", hot="MAQUINA", verb="EXAMINAR",
     text="{X} A máquina de escrever, com uma folha em branco.")
rule(room="REDACAO", hot="MAQUINA", verb="USAR", item="CADERNO", req=["FICHA6"],
     text="{X} Helena escreve: \"Duas trajetórias começam no ferro-velho: a "
          "dos fragmentos e a das peças.\"")
rule(room="REDACAO", hot="MAQUINA", verb="USAR", item="CADERNO",
     text="Ainda falta organizar os registros (CONSULTAR o arquivo).")
rule(room="REDACAO", hot="ARQUIVO", verb="EXAMINAR",
     text="{X} O arquivo da redação, com fichas por data e por lugar.")
rule(room="REDACAO", hot="ARQUIVO", verb="CONSULTAR", forbid=["FICHA6"], set=["FICHA6", "RUAP19"],
     notes=["N_FRAG", "N_IVO", "N_END_IVO", "N_DUAS"], doc="FICHA6",
     text="O material que havia chegado ao ferro-velho como parte de um "
          "equipamento médico já não estava restrito àquele lugar.\f"
          "Fragmentos tinham sido levados para casas e compartilhados com "
          "outras pessoas. Agora é preciso seguir os diferentes caminhos da "
          "substância.\f"
          "Helena marca no mapa da parede a trajetória das peças: o próximo "
          "ponto é o ferro-velho da Rua P-19.\f"
          "Mapa atualizado.")
rule(room="REDACAO", hot="MAPA_P", verb="EXAMINAR", req=["FICHA6"],
     text="{X} Alfinetes marcam o IGR, a Rua 57 e a Rua 26-A. Uma linha "
          "segue para a Rua P-19.")
rule(room="REDACAO", hot="MAPA_P", verb="EXAMINAR",
     text="{X} Um mapa de Goiânia com alfinetes no IGR e na Rua 57.")
rule(room="REDACAO", hot="JANELA_R", verb="EXAMINAR",
     text="{X} Pela janela, a cidade segue. As notícias sobre o césio "
          "ocupam as primeiras páginas.")
