# -*- coding: utf-8 -*-
"""Roteiro técnico do Capítulo 6 — A emergência.

Executado dentro do namespace de cap1.py.
Outubro a dezembro de 1987. Pela primeira vez Helena está presente enquanto os
fatos acontecem: observa, como repórter, a triagem no Estádio Olímpico e a
demolição na Rua 57. Não assume funções técnicas; não há detector nem
procedimento médico jogável.

Fontes: Fiocruz/Radis, "Como aconteceu o acidente do césio-137 em Goiânia";
CNEN, "Goiânia: uma tragédia que transformou a cultura de radioproteção";
AIEA (1988 e boletim 30/4); Dossiê do projeto (relatório Clarke Binns);
FOTO-0004 (escombros da Rua 57, CRCN-CO/CNEN) como referência visual.
"""

FLAGS += ["CHEGOU_EST", "FICHA13", "FILA", "FICHA14", "DEMOLICAO",
          "CHEGOU_DEM", "FICHA15", "FICHA16", "ABADIA"]

ROOMS["ESTADIO"] = {
    "name": "Estádio Olímpico",
    "scene": "estadio",
    "hotspots": [
        ("FILAS",   "filas", 0, 74, 56, 30),
        ("TENDAS",  "tendas", 180, 50, 76, 46),
        ("TECN6",   "técnico com detector", 142, 76, 28, 50),
        ("PESSOA",  "senhora na fila", 56, 74, 18, 40),
        ("ARQUIB",  "arquibancada", 0, 8, 256, 40),
    ],
}

ROOMS["DEMOL"] = {
    "date": "DEZ/1987",
    "name": "Rua 57 - fim de 1987",
    "scene": "demolicao",
    "hotspots": [
        ("ESCOMB",  "escombros", 20, 60, 220, 60),
        ("MAQUINA6", "máquina", 0, 96, 60, 40),
        ("TAMBORES", "tambores", 200, 84, 56, 40),
        ("CASAS6",  "casas ao fundo", 0, 8, 256, 40),
    ],
}

DOCS["FICHA13"] = ("FICHA 13 - TRIAGEM NO ESTÁDIO",
    "{F} 30/9: técnicos da CNEN chegam a Goiânia com medidores de "
    "radiação para mapear os locais contaminados.\n"
    "{F} O Estádio Olímpico vira centro de triagem e monitoramento. "
    "Quem teme ter tido contato com o material vem ser medido.\n"
    "{F} No começo, as filas chegam a 3 ou 4 mil pessoas por dia.\n"
    "{F} 112.800 pessoas passam pela triagem e pelo monitoramento.\n"
    "{F} 249 são identificadas como contaminadas, em maior ou menor grau. "
    "129 passam a precisar de acompanhamento médico permanente.\n"
    "{D} Os totais variam com o período e o critério: o relatório de "
    "Clarke Binns fala em mais de 125 mil monitorados até fevereiro de "
    "1988 e em 260 casos; a AIEA, em 249 contaminados.\n"
    "Fontes: Fiocruz/Radis; CNEN; relatório Clarke Binns e AIEA, via "
    "Dossiê do projeto.")

DOCS["FICHA14"] = ("FICHA 14 - TRIAGEM NÃO É TRATAMENTO",
    "{F} Ser monitorado não quer dizer estar contaminado. A grande "
    "maioria das pessoas medidas no estádio não estava.\n"
    "{F} Quem tinha material radioativo no corpo passava por "
    "descontaminação: banhos com água morna e sabão neutro e tratamentos "
    "específicos para a pele.\n"
    "{F} Os casos graves eram encaminhados a hospitais. O Hospital Geral "
    "de Goiânia teve papel importante no atendimento.\n"
    "{F} Um grupo de busca, o Searching for Radiation Group, procurava "
    "pessoas e lugares a partir de entrevistas com moradores.\n"
    "{F} Para retirar o césio de dentro do corpo, as equipes usaram o "
    "azul da Prússia, que acelera sua eliminação. Segundo a AIEA, 46 "
    "pessoas receberam o medicamento.\n"
    "O jogo não reproduz procedimentos médicos. Eles aparecem só aqui, "
    "como registro.\n"
    "Fontes: Dossiê do projeto (Gov. de Goiás; relatório Clarke Binns); "
    "AIEA (1988).")

DOCS["FICHA15"] = ("FICHA 15 - DESCONTAMINAR A CIDADE",
    "{F} A descontaminação começa em 30/9 e termina em 21/12/1987, com "
    "40 técnicos da CNEN no fim da operação.\n"
    "{F} 41 casas são evacuadas e 7 são demolidas. Solo, pavimento, "
    "móveis, roupas e objetos são recolhidos como rejeito.\n"
    "{F} Para a AIEA, a Rua 57 foi o local de maior contaminação e o "
    "último, e mais perigoso, a ser descontaminado.\n"
    "{F} 25/10/1987: os rejeitos começam a seguir para um depósito "
    "provisório em Abadia de Goiás, a cerca de 20 km da capital.\n"
    "{F} Cerca de 244 profissionais da CNEN e de instituições parceiras "
    "trabalham na operação.\n"
    "Fontes: Fiocruz/Radis; CNEN; AIEA (1988).\n"
    "Ficha montada para o jogo. Não reproduz um documento de 1987.")

DOCS["FICHA16"] = ("FICHA 16 - O BALANÇO",
    "{F} Rejeitos: cerca de 6 mil toneladas, segundo a CNEN.\n"
    "{D} Outras fontes medem em volume: 3.500 m3, mais de 275 cargas de "
    "caminhão (relatório da AIEA, 1988) ou 6.500 m3 (Chaves, citada na dissertação de Santos). Peso "
    "e volume não se comparam diretamente.\n"
    "{F} Quase tudo isso era objeto comum: casas, móveis, roupas, terra, "
    "papel. Bastava estar contaminado para virar rejeito.\n"
    "{F} Para os trabalhadores da operação, a dose média ficou em cerca "
    "de 20% do limite anual ocupacional (AIEA).\n"
    "{F} O relatório final foi apresentado ao Congresso em 10/3/1988.\n"
    "Fontes: CNEN; AIEA, boletim 30/4; Fiocruz/Radis; Santos (2017).")

NOTES.update({
    "N_CNEN30":   "{F} 30/9: técnicos da CNEN chegam com medidores.",
    "N_FILAS":    "{F} Filas de 3 a 4 mil pessoas por dia no começo.",
    "N_112800":   "{F} 112.800 pessoas passam pela triagem.",
    "N_249":      "{F} 249 contaminadas; 129 com acompanhamento permanente.",
    "N_TOTAIS":   "{D} Totais variam com período e critério (249 ou 260).",
    "N_MEDO":     "{X} Na fila: gente com medo, sem saber se foi exposta.",
    "N_TRIAGEM":  "{F} Monitorado não é contaminado. Triagem não é tratamento.",
    "N_AZUL":     "{F} Azul da Prússia: 46 pessoas tratadas (AIEA).",
    "N_BANHO":    "{F} Descontaminação de pessoas: banho morno, sabão neutro, pele.",
    "N_BUSCA":    "{F} Grupo de busca acha focos entrevistando moradores.",
    "N_DEMOL57":  "{R} Rua 57 no fim de 1987: escombros, máquinas, tambores.",
    "N_2112":     "{F} Descontaminação: 30/9 a 21/12/1987.",
    "N_7CASAS":   "{F} 41 casas evacuadas, 7 demolidas.",
    "N_ABADIA25": "{F} 25/10: rejeitos vão para depósito provisório em Abadia.",
    "N_244":      "{F} Cerca de 244 profissionais na operação.",
    "N_6MIL":     "{F} Cerca de 6 mil toneladas de rejeitos (CNEN).",
    "N_UNID":     "{D} Rejeitos em volume: 3.500 m3 (AIEA) ou 6.500 m3 (Chaves).",
    "N_COMUM":    "{F} Quase todo o rejeito era objeto comum contaminado.",
})

# --- Estádio Olímpico
rule(room="ESTADIO", verb="ENTRAR", forbid=["CHEGOU_EST"], set=["CHEGOU_EST"],
     text="CAPÍTULO 6 - A EMERGÊNCIA\f"
          "Com a fonte identificada, começa uma operação sem precedentes no "
          "país.\f"
          "{R} Estádio Olímpico, início de outubro. Tendas no gramado, filas "
          "na entrada. Desta vez, Helena está aqui enquanto tudo acontece.\f"
          "Ela observa e registra. Medir e tratar é trabalho das equipes.")
rule(room="ESTADIO", hot="ARQUIB", verb="EXAMINAR",
     text="{R} Arquibancadas vazias. O estádio não recebe jogos: recebe "
          "gente com medo.")
rule(room="ESTADIO", hot="FILAS", verb="EXAMINAR",
     text="{R} Filas longas. Famílias inteiras, gente que passou por perto, "
          "gente que só ouviu falar.")
rule(room="ESTADIO", hot="FILAS", verb="CONSULTAR", set=["FICHA13"],
     notes=["N_CNEN30", "N_FILAS", "N_112800", "N_249", "N_TOTAIS"], doc="FICHA13",
     text="112.800 pessoas medidas. 249 contaminadas. A diferença entre os "
          "dois números diz muito sobre o medo daqueles dias.")
rule(room="ESTADIO", hot="PESSOA", verb="EXAMINAR",
     text="{X} Uma senhora na fila, com uma sacola. Personagem fictícia.")
rule(room="ESTADIO", hot="PESSOA", verb="CONVERSAR", req=["FILA"],
     text="{X} Senhora: - Agora é esperar a minha vez, moça.")
rule(room="ESTADIO", hot="PESSOA", verb="CONVERSAR", set=["FILA"], notes=["N_MEDO"],
     text="{X} Senhora: - Eu moro longe da Rua 57. Mas passei de ônibus "
          "por lá, semana passada.\f"
          "{X} - Disseram no rádio que quem tem dúvida vem aqui. Então vim. "
          "Trouxe a roupa daquele dia na sacola.\f"
          "{X} - Se der alguma coisa, o que eu faço com as crianças?")
rule(room="ESTADIO", hot="PESSOA", verb="USAR", item="CAMERA",
     text="Ela vira o rosto. Helena não insiste.")
rule(room="ESTADIO", hot="TENDAS", verb="EXAMINAR",
     text="{R} Uma tenda grande no gramado, junto ao alambrado.")
rule(room="ESTADIO", hot="TENDAS", verb="CONSULTAR", req=["FICHA13"], set=["FICHA14", "DEMOLICAO"],
     notes=["N_TRIAGEM", "N_BANHO", "N_BUSCA", "N_AZUL"], doc="FICHA14",
     text="Semanas depois, a operação chega aos lugares mais "
          "contaminados.\n"
          "Mapa atualizado: Rua 57, fim de 1987.")
rule(room="ESTADIO", hot="TENDAS", verb="CONSULTAR",
     text="Primeiro, entenda o tamanho da triagem (CONSULTAR as filas).")
rule(room="ESTADIO", hot="TECN6", verb="EXAMINAR",
     text="{R} A pessoa abre os braços; o técnico passa o detector ao longo "
          "do corpo. Desenho a partir de foto da AIEA, com figuras genéricas.")
rule(room="ESTADIO", hot="TECN6", verb="CONVERSAR",
     text="{X} Técnico: - Agora não dá, moça. Tem muita gente esperando.")
rule(room="ESTADIO", hot="TECN6", verb="USAR", item="CRACHA",
     text="{X} Técnico: - Imprensa, ali com a coordenação. Aqui é só "
          "medição.")

# --- Rua 57, fim de 1987 (demolição)
rule(room="DEMOL", verb="ENTRAR", forbid=["CHEGOU_DEM"], set=["CHEGOU_DEM"],
     notes=["N_DEMOL57"],
     text="{R} Rua 57, fim de 1987. Onde ficava a casa, restam tijolos, "
          "telhas e madeira. Cenário desenhado a partir de fotografia da "
          "demolição (CRCN-CO/CNEN).\f"
          "Helena volta ao lugar onde o equipamento foi desmontado. Agora é "
          "a cidade que está sendo desmontada.")
rule(room="DEMOL", hot="ESCOMB", verb="EXAMINAR",
     text="{R} Tijolos, telhas quebradas, ripas de madeira. Tudo vai virar "
          "rejeito.")
rule(room="DEMOL", hot="ESCOMB", verb="CONSULTAR", set=["FICHA15"],
     notes=["N_2112", "N_7CASAS", "N_ABADIA25", "N_244"], doc="FICHA15",
     text="Tudo o que sai daqui é medido, embalado e levado para fora da "
          "cidade.")
rule(room="DEMOL", hot="ESCOMB", verb="PEGAR",
     text="Não. Nada daqui sai a não ser como rejeito.")
rule(room="DEMOL", hot="MAQUINA6", verb="EXAMINAR",
     text="{R} Uma máquina amarela remove o entulho.")
rule(room="DEMOL", hot="TAMBORES", verb="EXAMINAR",
     text="{R} Tambores metálicos, alinhados. Recebem o material retirado.")
rule(room="DEMOL", hot="TAMBORES", verb="CONSULTAR", req=["FICHA15"], set=["FICHA16", "ABADIA"],
     notes=["N_6MIL", "N_UNID", "N_COMUM"], doc="FICHA16",
     text="A identificação da fonte permitiu entender a origem do "
          "acidente, mas não encerrou suas consequências.\f"
          "Durante meses, equipes trabalharam para achar áreas "
          "contaminadas, atender a população e retirar o que não podia mais "
          "ficar onde estava.\f"
          "A cidade conviveria com as consequências por muitos anos.\f"
          "Mapa atualizado: Abadia de Goiás.")
rule(room="DEMOL", hot="TAMBORES", verb="CONSULTAR",
     text="Antes do balanço, veja o que a descontaminação envolveu "
          "(CONSULTAR os escombros).")
rule(room="DEMOL", hot="CASAS6", verb="EXAMINAR",
     text="{R} As casas vizinhas seguem de pé, com telhados de telha e "
          "paredes caiadas.")
