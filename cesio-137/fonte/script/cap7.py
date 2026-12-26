# -*- coding: utf-8 -*-
"""Roteiro técnico do Capítulo 7 — O legado.

Executado dentro do namespace de cap1.py.
Junho de 1997: dez anos depois, Helena acompanha a inauguração do depósito
definitivo em Abadia de Goiás e fecha a reportagem na redação.
Conclusão documental: sem pontuação, sem mensagem de vitória.

Fontes: Gov. de Goiás (CARA: Decreto 2.897/1988; boletim SES sobre o Decreto
7.255/2011); Lei federal 9.425/1996; Fiocruz/Radis; CNEN; AIEA; Santos (UFG, 2017);
reportagens sobre as datas das mortes (23, 27 e 28/10/1987).
Fora: idades de Israel (20 ou 22 anos nas fontes); a data de 18/10 para Admilson,
isolada; nome do parque estadual (não conferido).
"""

FLAGS += ["CHEGOU_ABA", "FICHA17", "R97", "CHEGOU_R97", "FICHA18", "FICHA19",
          "FICHA20", "FINAL"]

ROOMS["ABADIA"] = {
    "date": "JUN/1997",
    "name": "Abadia de Goiás - 1997",
    "scene": "abadia",
    "hotspots": [
        ("DEPOSITO", "depósito", 40, 52, 190, 40),
        ("CERCA",    "cerca", 0, 104, 256, 24),
        ("POSTES",   "postes no alto do monte", 90, 40, 100, 16),
        ("CERRADO",  "cerrado", 0, 50, 40, 40),
    ],
}

ROOMS["REDACAO97"] = {
    "date": "JUN/1997",
    "name": "Redação - 1997",
    "scene": "redacao",
    "hotspots": [
        ("MESA",     "mesa de Helena", 60, 84, 130, 40),
        ("MAQUINA",  "máquina de escrever", 96, 70, 50, 22),
        ("ARQUIVO",  "arquivo de fichas", 196, 40, 50, 80),
        ("MAPA_P",   "mapa na parede", 20, 20, 80, 50),
    ],
}

DOCS["FICHA17"] = ("FICHA 17 - O DESTINO DOS REJEITOS",
    "{F} Desde 25/10/1987, os rejeitos de Goiânia seguiram para um "
    "depósito provisório em Abadia de Goiás, a cerca de 20 km da capital.\n"
    "{F} Os tambores e caixas ficaram primeiro sobre um piso de concreto a "
    "céu aberto.\n"
    "{D} Embalagens: 3.800 tambores e 1.400 caixas metálicas (AIEA, 1988) "
    "ou 4.200 tambores e 1.300 caixas (SES-GO, 2024).\n"
    "{D} Distância: cerca de 20 km (AIEA, Fiocruz) ou 31,4 km até o "
    "município (SES-GO). As medidas não usam o mesmo ponto.\n"
    "{F} O governo federal chegou a decidir levar os rejeitos para a Serra "
    "do Cachimbo, no Pará. Houve protestos. Depois da visita de Sarney a "
    "Goiânia, em 14/10/1987, cada estado passou a responder pelos "
    "próprios rejeitos.\n"
    "{F} Em 5/6/1997 é inaugurado o depósito definitivo, sob controle do "
    "Centro Regional de Ciências Nucleares do Centro-Oeste (CRCN-CO), da "
    "CNEN.\n"
    "{F} Ali ficam cerca de 6 mil toneladas de rejeitos: casas, móveis, "
    "roupas, solo, papel. Tudo o que foi retirado da cidade.\n"
    "{F} São dois depósitos, cobertos de terra e concreto. Os rejeitos "
    "devem perder a radioatividade em cerca de 300 anos.\n"
    "{F} O lugar é monitorado continuamente. Não é um lugar para visitar "
    "por dentro: é uma instalação de controle.\n"
    "Fontes: Fiocruz/Radis; CNEN; AIEA (1988); SES-GO, Césio 137 - 37 "
    "anos (2024).\n"
    "Ficha montada para o jogo.")

DOCS["FICHA18"] = ("FICHA 18 - EM OUTUBRO DE 1987",
    "{F} Quatro pessoas morreram em decorrência da exposição ao césio-137:\n"
    "Leide das Neves Ferreira, seis anos, em 23 de outubro.\n"
    "Maria Gabriela Ferreira, em 23 de outubro.\n"
    "Israel Baptista dos Santos, funcionário do ferro-velho, em 27 de "
    "outubro.\n"
    "Admilson Alves de Souza, funcionário do ferro-velho, em 28 de "
    "outubro.\n"
    "{F} Foram sepultados em caixões revestidos de chumbo, seguindo "
    "medidas de radioproteção.\n"
    "{F} Centenas de pessoas foram contaminadas, e muitas conviveriam por "
    "décadas com as consequências.\n"
    "Fontes: Fiocruz/Radis; Gov. de Goiás; reportagens sobre as datas.")

DOCS["FICHA19"] = ("FICHA 19 - A ASSISTÊNCIA CONTINUA",
    "{F} 9/12/1987: a Lei estadual 10.339 cria a Fundação Leide das Neves "
    "Ferreira (FUNLEIDE), para a assistência médica e social às pessoas "
    "atingidas e para estudos de acompanhamento. O Decreto 2.897, de "
    "11/2/1988, a regulamenta.\n"
    "{F} A FUNLEIDE funciona no prédio da antiga Vigilância Sanitária, na "
    "Rua 16-A: o mesmo lugar aonde Maria Gabriela levou a peça.\n"
    "{F} 24/12/1996: a Lei federal 9.425 concede pensão vitalícia às "
    "vítimas. Prevê exame dos funcionários da Vigilância Sanitária expostos "
    "no trabalho.\n"
    "{F} 11/11/1999: a FUNLEIDE é extinta e suas funções passam à "
    "Superintendência Leide das Neves (SULEIDE).\n"
    "{F} 2011: as Leis 17.257 e 17.430 dividem a SULEIDE. Nasce o Centro "
    "Estadual de Assistência aos Radioacidentados Leide das Neves (CARA), "
    "que segue no mesmo prédio da Rua 16-A.\n"
    "Em 1997, a SULEIDE e o CARA ainda não existem. Esta ficha registra o "
    "que veio depois.\n"
    "Fontes: Gov. de Goiás (CARA; boletim SES); Lei 9.425/1996; SES-GO, "
    "Césio 137 - 37 anos (2024); Assembleia Legislativa de Goiás; G1.")

DOCS["FICHA20"] = ("FICHA 20 - MEMÓRIA E MUDANÇA",
    "{F} Em 1987, o pintor Siron Franco, que viveu muitos anos no bairro, "
    "criou a série \"Goiânia, Rua 57\" sobre o acidente.\n"
    "{F} O lote da Rua 57, demolido, foi coberto de concreto.\n"
    "{F} O acidente trouxe estigma: moradores de Goiânia, vítimas e "
    "trabalhadores enfrentaram desconfiança e discriminação.\n"
    "{F} A CNEN classificou o acidente no nível 5 de uma escala "
    "internacional que vai de 1 a 7.\n"
    "{F} Depois de Goiânia, a AIEA adotou normas mais rigorosas para "
    "fontes radioativas.\n"
    "{F} Hoje, no Brasil, cada fonte precisa ser licenciada e acompanhada "
    "por toda a vida útil, até o destino final.\n"
    "Um equipamento abandonado sem controle foi o começo de tudo.\n"
    "Fontes: Santos (UFG, 2017); AIEA; SES-GO (2024); Dossiê do projeto.")

DOCS["FICHA21"] = ("RELATÓRIO FINAL - 1971 A 2011",
    "1971: IGR passa a funcionar na Av. Paranaíba.\n"
    "1985: o instituto muda; o aparelho fica.\n"
    "13/9/87: retirada; o conjunto vai à Rua 57.\n"
    "18/9: venda a Devair; o brilho no escuro.\n"
    "21 a 25/9: fragmentos e peças se espalham.\n"
    "28/9: Maria Gabriela leva a cápsula.\n"
    "29/9: a radiação é identificada.\n"
    "30/9: CNEN chega; triagem no Estádio.\n"
    "23 a 28/10: as quatro mortes.\n"
    "25/10: rejeitos vão para Abadia.\n"
    "9/12: lei cria a FUNLEIDE.\n"
    "21/12: fim da descontaminação.\n"
    "14/1/88: laboratório da CNEN na Rua 57.\n"
    "24/12/96: Lei 9.425, pensão às vítimas.\n"
    "1997: depósito definitivo em Abadia.\n"
    "2011: criação do CARA.\n"
    "\n"
    "Divergências entre fontes: ver fichas.")

DOCS["MEMORIA"] = ("EM MEMÓRIA",
    "Leide das Neves Ferreira\n"
    "Maria Gabriela Ferreira\n"
    "Israel Baptista dos Santos\n"
    "Admilson Alves de Souza\n"
    "\n"
    "e de todas as pessoas atingidas pelo acidente radiológico de "
    "Goiânia, inclusive as que não aparecem nestas fichas.\n"
    "\n"
    "Este jogo é uma reconstituição documental. Helena Prado, o jornal, a "
    "redação e os diálogos marcados como [FICÇÃO] não existiram. Os fatos "
    "vêm das fontes citadas em cada ficha.")

NOTES.update({
    "N_ABA97":    "{R} Abadia de Goiás, junho de 1997: o depósito definitivo.",
    "N_DEPOSITO": "{F} 1997: depósito definitivo, sob controle do CRCN-CO/CNEN.",
    "N_MONIT":    "{F} O depósito é monitorado continuamente.",
    "N_MORTES":   "{F} Quatro mortes entre 23 e 28 de outubro de 1987.",
    "N_FUNLEIDE": "{F} 9/12/1987: lei estadual cria a FUNLEIDE.",
    "N_PENSAO":   "{F} 1996: Lei 9.425, pensão vitalícia às vítimas.",
    "N_CARA":     "{F} 2011: o CARA substitui a SULEIDE.",
    "N_SIRON":    "{F} Siron Franco: série \"Goiânia, Rua 57\" (1987).",
    "N_NORMAS":   "{F} Depois de Goiânia: normas mais rigorosas para fontes.",
    "N_RASTREIO": "{F} No Brasil, cada fonte é acompanhada até o destino final.",
})

# --- Abadia de Goiás, 1997
rule(room="ABADIA", verb="ENTRAR", forbid=["CHEGOU_ABA"], set=["CHEGOU_ABA"],
     notes=["N_ABA97"],
     text="CAPÍTULO 7 - O LEGADO\f"
          "Abadia de Goiás, junho de 1997. Dez anos depois.\f"
          "{R} Helena volta para cobrir a inauguração do depósito definitivo "
          "dos rejeitos. Desenho a partir de foto recente do depósito; em "
          "1997 a vegetação era provavelmente menor.")
rule(room="ABADIA", hot="DEPOSITO", verb="EXAMINAR",
     text="{R} Um monte baixo, coberto de terra e grama, no meio do "
          "cerrado. Nada lembra, por fora, o que guarda.")
rule(room="ABADIA", hot="DEPOSITO", verb="CONSULTAR", set=["FICHA17", "R97"],
     notes=["N_DEPOSITO", "N_MONIT"], doc="FICHA17",
     text="Os rejeitos têm lugar definitivo. As pessoas atingidas, não: "
          "continuam precisando de cuidado.\f"
          "Helena volta à redação para fechar a reportagem.\n"
          "Mapa atualizado: Redação - 1997.")
rule(room="ABADIA", hot="DEPOSITO", verb="IR",
     text="Não. É uma instalação de controle, não um lugar de visita.")
rule(room="ABADIA", hot="CERCA", verb="EXAMINAR",
     text="{R} Uma cerca alta separa o depósito da estrada.")
rule(room="ABADIA", hot="POSTES", verb="EXAMINAR",
     text="{R} Postes e instrumentos no alto do monte. O lugar é monitorado.")
rule(room="ABADIA", hot="CERRADO", verb="EXAMINAR",
     text="{R} Vegetação de cerrado em volta. A cerca de 20 km de Goiânia.")

# --- Redação, 1997
rule(room="REDACAO97", verb="ENTRAR", forbid=["CHEGOU_R97"], set=["CHEGOU_R97"],
     text="{X} A redação, dez anos depois. Helena reúne o que guardou "
          "desde 1987.\f"
          "Falta registrar as vítimas, a assistência e o que mudou "
          "(CONSULTAR mesa, arquivo e mapa).")
rule(room="REDACAO97", hot="MESA", verb="CONSULTAR", set=["FICHA18"],
     notes=["N_MORTES"], doc="FICHA18",
     text="Helena deixa a ficha sobre a mesa por um tempo antes de seguir.")
rule(room="REDACAO97", hot="MESA", verb="EXAMINAR",
     text="{X} O caderno de 1987, gasto, entre recortes novos.")
rule(room="REDACAO97", hot="ARQUIVO", verb="CONSULTAR", set=["FICHA19"],
     notes=["N_FUNLEIDE", "N_PENSAO", "N_CARA"], doc="FICHA19",
     text="O acidente não terminou com a descontaminação.")
rule(room="REDACAO97", hot="ARQUIVO", verb="EXAMINAR",
     text="{X} O mesmo arquivo, agora com uma gaveta só para o césio.")
rule(room="REDACAO97", hot="MAPA_P", verb="CONSULTAR", req=["FICHA19"], set=["FICHA20"],
     notes=["N_SIRON", "N_NORMAS", "N_RASTREIO"], doc="FICHA20",
     text="A memória também é parte do acontecimento.")
rule(room="REDACAO97", hot="MAPA_P", verb="EXAMINAR",
     text="{X} O velho mapa, com todos os alfinetes de 1987.")
rule(room="REDACAO97", hot="MAQUINA", verb="EXAMINAR",
     text="{X} A máquina de escrever. É hora de fechar a reportagem "
          "(USAR o caderno na máquina).")
rule(room="REDACAO97", hot="MAQUINA", verb="USAR", item="CADERNO", req=["FICHA18", "FICHA20"],
     forbid=["FINAL"], set=["FINAL"], doc="FICHA21", special="FIMJOGO",
     text="Em setembro de 1987, uma fonte radioativa retirada de um "
          "equipamento abandonado percorreu diferentes pontos de Goiânia.\f"
          "A dimensão do acidente só foi compreendida depois que o material "
          "já havia alcançado casas, comércios e pessoas que desconheciam o "
          "perigo.\f"
          "A emergência mobilizou profissionais de muitas áreas, exigiu uma "
          "descontaminação sem precedentes no país e deixou consequências "
          "que foram muito além daqueles meses.\f"
          "Os rejeitos passaram a exigir guarda permanente. As pessoas "
          "atingidas continuaram precisando de assistência.\f"
          "Reconstruir essa história é também preservar a memória de quem "
          "viveu suas consequências.")
rule(room="REDACAO97", hot="MAQUINA", verb="USAR", item="CADERNO",
     text="Ainda faltam registros (mesa, arquivo e mapa).")
rule(room="REDACAO97", hot="MAPA_P", verb="CONSULTAR",
     text="Primeiro, a assistência (CONSULTAR o arquivo).")
