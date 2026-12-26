# -*- coding: utf-8 -*-
"""Roteiro técnico do Capítulo 5 — O alerta (Vigilância Sanitária, Rua 16-A).

Executado dentro do namespace de cap1.py.
Outubro de 1987: o sobrado está interditado. Helena reconstrói 28 e 29/9
por fichas. Não há encenação da abertura do saco nem valores de medição.

Fontes: BATISTA, I. R. S.; NASCIMENTO, M. G. B. et al. "O acidente com o césio
137 sob o olhar dos trabalhadores de vigilância sanitária". Revista UFG, 2007.
Gov. de Goiás, "A percepção dos envolvidos". IPEN/G1 (2026) sobre Walter Mendes
Ferreira. Dossiê do projeto.
Fora (sem fonte verificada): número 792; "aparelho com defeito"; "jogar no rio".
"""

IMAGES += ["sacola"]

FLAGS += ["CHEGOU_VS", "FICHA10", "FICHA11", "FICHA12", "ESTADIO"]

ROOMS["VISA"] = {
    "name": "Vigilância Sanitária",
    "scene": "visa",
    "hotspots": [
        ("SOBRADO", "sobrado", 72, 14, 160, 34),
        ("PATIO",   "pátio de entrada", 114, 92, 44, 14),
        ("JANELAS", "janelas do térreo", 118, 62, 36, 16),
        ("PORTAO5", "portão", 160, 56, 10, 40),
        ("CALC5",   "calçada", 0, 108, 256, 28),
    ],
}

DOCS["FICHA10"] = ("FICHA 10 - 28/9: A PEÇA CHEGA",
    "{F} Maria Gabriela Ferreira desconfiou que o pó estava ligado à doença "
    "das pessoas próximas e decidiu procurar ajuda.\n"
    "{F} Segunda-feira, 28/9, por volta das 10h: ela e Geraldo Guilherme da "
    "Silva chegam de ônibus com a peça num saco plástico.\n"
    "{F} Na Divisão de Cadastro, o casal diz que a peça tinha \"uma pedra "
    "dentro que estava fazendo mal\" à família.\n"
    "{F} O saco fica numa mesa da Divisão de Alimentos, no térreo, até o "
    "dia seguinte; depois numa cadeira; por fim, no pátio de entrada.\n"
    "{F} Funcionários olham a peça de perto, abrem o saco e veem o brilho "
    "com a luz apagada. Um deles deduz que o material é radioativo.\n"
    "{D} Os trabalhadores ouvidos pela UFG não nomeiam o casal; o Gov. de "
    "Goiás identifica Maria Gabriela e Geraldo.\n"
    "Fontes: Batista, Nascimento et al. (Revista UFG, 2007); Gov. de Goiás.\n"
    "Ficha montada para o jogo. Não reproduz um documento de 1987.")

DOCS["FICHA12"] = ("FICHA 12 - OS TRABALHADORES",
    "{F} Na Vigilância, ninguém sabia o que era a peça. O expediente "
    "seguiu com o saco no prédio.\n"
    "{F} Na interdição, os funcionários foram retirados. Em 30/9, alguns "
    "foram medidos no Estádio Olímpico; nem todos foram atendidos.\n"
    "{F} Segundo o estudo, exames foram feitos só para parte deles, e os "
    "resultados nunca foram divulgados oficialmente.\n"
    "{F} Os nomes saíram na imprensa. As famílias sofreram discriminação.\n"
    "{F} O estudo registra que, dos 81 funcionários, dez morreram até sua "
    "publicação, e que só 12 tinham acompanhamento médico regular.\n"
    "Fonte: Batista, Nascimento et al., \"O acidente com o césio 137 sob o "
    "olhar dos trabalhadores de vigilância sanitária\" (Revista UFG, 2007).")

DOCS["FICHA11"] = ("FICHA 11 - 29/9: A IDENTIFICAÇÃO",
    "{F} Funcionários encaminham o casal ao Centro de Informações "
    "Toxicológicas, no HDT. Médicos suspeitam de contaminação radioativa.\n"
    "{F} Um físico é chamado. Em 29/9, Walter Mendes Ferreira obtém um "
    "monitor de radiação na Nuclebrás.\n"
    "{F} Com o instrumento, ele confirma níveis altos de radiação. Orienta "
    "a evacuação e o isolamento.\n"
    "{F} Bombeiros são chamados. A Vigilância Sanitária é isolada e a "
    "CNEN, acionada. As equipes técnicas chegam no dia 30.\n"
    "{F} Na noite de 29/9, Devair, a família e vizinhos deixam o "
    "ferro-velho num ônibus da PM. O local é isolado.\n"
    "{F} Só um instrumento podia mostrar o que os sentidos não percebiam. "
    "O jogo não reproduz valores de medição.\n"
    "Fontes: Gov. de Goiás; IPEN/G1; Revista UFG (2007); Dossiê do "
    "projeto; SES-GO (2024).\n"
    "Ficha montada para o jogo. Não reproduz um documento de 1987.")

NOTES.update({
    "N_VS_ISO":   "{R} Vigilância Sanitária: sobrado interditado na Rua 16-A.",
    "N_MG_AJUDA": "{F} Maria Gabriela liga o pó à doença e procura ajuda.",
    "N_28_10H":   "{F} 28/9, por volta das 10h: a peça chega de ônibus.",
    "N_PERCURSO": "{F} Saco: mesa, cadeira e depois o pátio de entrada.",
    "N_FUNC_VS":  "{F} Funcionários abrem o saco e veem o brilho no escuro.",
    "N_NOMES":    "{D} O estudo da UFG não nomeia o casal; o Gov. GO, sim.",
    "N_TRAB":     "{F} Trabalhadores: exames parciais, resultados não divulgados.",
    "N_ESTIG_VS": "{F} Nomes na imprensa; famílias discriminadas.",
    "N_8112":     "{F} Dos 81 funcionários, só 12 com acompanhamento regular.",
    "N_HDT":      "{F} No HDT, médicos suspeitam de contaminação radioativa.",
    "N_WMF":      "{F} 29/9: Walter Mendes Ferreira confirma a radiação.",
    "N_ISOLA":    "{F} Evacuação, isolamento e CNEN acionada.",
    "N_INSTR":    "{F} Só um instrumento revelava o que os sentidos não viam.",
})

rule(room="VISA", verb="ENTRAR", forbid=["CHEGOU_VS"], set=["CHEGOU_VS"],
     notes=["N_VS_ISO"],
     text="CAPÍTULO 5 - O ALERTA\f"
          "{R} Rua 16-A, Setor Aeroporto. O sobrado da Vigilância Sanitária "
          "está interditado.\f"
          "Cenário desenhado a partir de imagens de vídeo do prédio, gravadas "
          "depois do acidente.\f"
          "Foi aqui que a história mudou. Para entender como, Helena "
          "precisa reconstruir os dias 28 e 29 de setembro.")
rule(room="VISA", hot="SOBRADO", verb="EXAMINAR",
     text="{R} Um sobrado comum, de dois andares. Nada indica, por fora, "
          "o que aconteceu aqui dentro.")
rule(room="VISA", hot="PATIO", verb="EXAMINAR",
     text="{R} O pátio de entrada, atrás do portão. Os registros contam o "
          "que ficou aqui (CONSULTAR).")
rule(room="VISA", hot="PATIO", verb="CONSULTAR", set=["FICHA10"],
     notes=["N_MG_AJUDA", "N_28_10H", "N_PERCURSO", "N_FUNC_VS", "N_NOMES"],
     doc="FICHA10", image="sacola",
     text="{F} Registro posterior: o saco com as peças, sobre uma cadeira no "
          "pátio. Desenho feito a partir de foto de Lourisvaldo de Paula "
          "(reprodução no CRCN-CO/CNEN).\f"
          "Uma pessoa comum percebeu a relação entre o pó e a doença da "
          "família. Sem ela, o material poderia ter circulado muito mais.")
rule(room="VISA", hot="JANELAS", verb="EXAMINAR",
     text="{R} As janelas do térreo, fechadas. Ali funcionava a Divisão "
          "de Alimentos.")
rule(room="VISA", hot="JANELAS", verb="CONSULTAR", req=["FICHA10"], set=["FICHA12"],
     notes=["N_TRAB", "N_ESTIG_VS", "N_8112"], doc="FICHA12",
     text="Quem trabalhava aqui também entrou na história, sem ter "
          "escolhido.")
rule(room="VISA", hot="JANELAS", verb="CONSULTAR",
     text="Primeiro, reconstrua a chegada da peça (CONSULTAR o pátio).")
rule(room="VISA", hot="SOBRADO", verb="CONSULTAR", req=["FICHA10", "FICHA12"],
     set=["FICHA11", "ESTADIO"], notes=["N_HDT", "N_WMF", "N_ISOLA", "N_INSTR"],
     doc="FICHA11",
     text="Em 29 de setembro de 1987, a radioatividade foi identificada.\f"
          "O que parecia uma série de adoecimentos sem explicação passou a "
          "ser reconhecido como um grave acidente radiológico.\f"
          "A CNEN foi acionada, e equipes especializadas começaram a chegar. "
          "Mapa atualizado: Estádio Olímpico.")
rule(room="VISA", hot="SOBRADO", verb="CONSULTAR",
     text="Antes do dia 29, falta entender o que aconteceu no prédio e com "
          "quem trabalhava nele (pátio e janelas).")
rule(room="VISA", hot="SOBRADO", verb="IR",
     text="Não. O prédio está interditado.")
rule(room="VISA", hot="PORTAO5", verb="EXAMINAR",
     text="{R} Portão de grade, trancado, com fita de isolamento.")
rule(room="VISA", hot="PORTAO5", verb="IR",
     text="Não. O prédio está interditado.")
rule(room="VISA", hot="PORTAO5", verb="USAR", item="CAMERA",
     text="Você fotografa a fachada interditada.")
rule(room="VISA", hot="CALC5", verb="EXAMINAR",
     text="{F} Maria Gabriela e Geraldo chegaram aqui de ônibus. Geraldo "
          "carregou o embrulho nos ombros (Gov. de Goiás).")
