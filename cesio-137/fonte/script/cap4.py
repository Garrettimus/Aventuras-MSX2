# -*- coding: utf-8 -*-
"""Roteiro técnico do Capítulo 4 — A contaminação se espalha.

Executado dentro do namespace de cap1.py.
Outubro de 1987. Helena visita, por fora, o Ferro-velho III (Rua P-19) e a Rua 6
(ferro-velho de Ivo e a casa ao lado). Na redação monta a cronologia.

Fontes: AIEA, The Radiological Accident in Goiânia (STI/PUB/815, 1988);
Gov. de Goiás, "A percepção dos envolvidos"; O Popular (lista de endereços da CNEN
apresentada à CPI do Senado); Dossiê histórico do projeto (relatório Clarke Binns).
Pendentes (não usados): números de quadra e lote da Rua P-19 e da Rua 6.
"""

IMAGES += ["limpeza_fv2"]

FLAGS += ["CHEGOU_P19", "FICHA7", "VIAJA", "RUA6", "CHEGOU_R6", "FICHA8",
          "FICHA9", "VIGILANCIA"]

ROOMS["RUAP19"] = {
    "name": "Rua P-19 - Funcionários",
    "scene": "ruap19",
    "hotspots": [
        ("MURO3",   "muro do ferro-velho", 60, 46, 140, 58),
        ("FARDOS",  "fardos de papel", 66, 30, 136, 20),
        ("PORTAO3", "portão", 120, 62, 40, 42),
        ("CALCADA", "calçada", 0, 104, 256, 10),
        ("CASAS3",  "casas vizinhas", 0, 30, 56, 70),
    ],
}

ROOMS["RUA6"] = {
    "name": "Rua 6 - Norte Ferroviário",
    "scene": "rua6",
    "hotspots": [
        ("LOTE_FV", "lote do ferro-velho", 20, 50, 120, 56),
        ("CASA_IVO", "casa ao lado", 150, 40, 90, 64),
        ("ARVORE6", "árvore", 130, 10, 40, 40),
        ("RUA6",    "rua", 0, 108, 256, 28),
    ],
}

DOCS["FICHA7"] = ("FICHA 7 - O CHUMBO E A CÁPSULA",
    "{F} 25/9: Devair vende o chumbo da blindagem a J, dono de outro "
    "ferro-velho.\n"
    "{F} A cápsula de aço vai junto, sem fazer parte do negócio. Maria "
    "Gabriela Ferreira, preocupada com o material, a inclui sem o "
    "consentimento do marido.\n"
    "{D} Bairro: a AIEA e uma lista de endereços da CNEN situam este "
    "ferro-velho na Rua P-19, Setor dos Funcionários. O relato do Gov. "
    "de Goiás fala em Setor Campinas.\n"
    "{F} 28/9: Maria Gabriela e Geraldo Guilherme da Silva buscam a "
    "cápsula aqui, num saco plástico, e a levam de ônibus à Vigilância "
    "Sanitária.\n"
    "{F} A peça que chega à Vigilância saiu deste ferro-velho, não da "
    "casa de Ivo nem do ferro-velho de Devair.\n"
    "Fontes: Gov. de Goiás; AIEA (1988); O Popular, lista da CNEN à CPI.\n"
    "Ficha montada para o jogo. Não reproduz um documento de 1987.")

DOCS["VIAJA"] = ("FICHA - A CONTAMINAÇÃO VIAJA",
    "{F} Neste ferro-velho havia fardos de papel para reciclagem. "
    "Contaminados, viraram rejeito radioativo.\n"
    "{F} Em outro episódio registrado, um caminhão levou papel "
    "contaminado de Goiânia para uma fábrica de papel higiênico em "
    "Anápolis. As equipes encontraram cerca de 50 mil rolos contaminados.\n"
    "{F} Papel contaminado chegou a São Paulo. O IPEN localizou e recolheu "
    "o material.\n"
    "{F} Por isso as equipes também monitoraram dinheiro, veículos e "
    "objetos. Cerca de 50 veículos estavam contaminados.\n"
    "{F} Entre 21 e 28/9 choveu forte em Goiânia. Em vez de lavar o "
    "césio, a chuva ajudou a espalhá-lo, e parte dele ficou nos "
    "telhados das casas.\n"
    "A lição: a contaminação não fica onde começa. Viaja com as pessoas "
    "e com as coisas.\n"
    "Fontes: AIEA (1988); relatório de D. A. Clarke Binns (CNEN), via "
    "Dossiê do projeto.")

DOCS["FICHA8"] = ("FICHA 8 - RUA 6: O FERRO-VELHO E A CASA",
    "{F} Rua 6, Setor Norte Ferroviário: aqui ficavam o ferro-velho de "
    "Ivo Alves Ferreira e, ao lado, a casa da família. São lugares "
    "diferentes.\n"
    "{F} 24/9: Ivo recebe do irmão fragmentos do pó. Em casa, na hora do "
    "almoço, o material fica sobre a mesa. Leide, de seis anos, manuseia o "
    "pó e ingere pequenas porções.\n"
    "{F} Pela manhã, K.S.S. e L., um catador de papel, retiram a carcaça "
    "da unidade de terapia do antigo IGR e a levam ao ferro-velho de Ivo. "
    "Ao tentarem pesá-la, a balança se quebra.\n"
    "{D} Data: 25/9 segundo o Gov. de Goiás; 26/9 segundo a AIEA, que "
    "descreve um recipiente de blindagem de cerca de 300 kg.\n"
    "{F} Na descontaminação, a casa foi demolida (AIEA).\n"
    "Fontes: Gov. de Goiás; AIEA (1988).\n"
    "Ficha montada para o jogo. Não reproduz um documento de 1987.")

DOCS["FICHA9"] = ("FICHA 9 - CRONOLOGIA, 13 A 28/9/1987",
    "{D} 10 a 13/9: retirada no antigo IGR (13/9 para o MPF).\n"
    "{F} 13/9, noite: o conjunto chega à Rua 57.\n"
    "{F} 18/9: venda a Devair; à noite, o brilho.\n"
    "{F} até 21/9: pó extraído; fragmentos começam a circular.\n"
    "{F} 22 a 24/9: funcionários de Devair manuseiam o revestimento.\n"
    "{F} 24/9: fragmentos chegam à casa de Ivo; Leide é atingida.\n"
    "{F} 25/9: chumbo e cápsula vão para o ferro-velho de J.\n"
    "{D} 25 ou 26/9: carcaça do IGR vai para o ferro-velho de Ivo.\n"
    "{F} 28/9: Maria Gabriela e Geraldo levam a cápsula à Vigilância "
    "Sanitária.\n"
    "Duas trajetórias: fragmentos de mão em mão (Devair, amigos, Ivo) e "
    "peças vendidas (J, Ivo).\n"
    "Fontes: Gov. de Goiás; AIEA; MPF.")

NOTES.update({
    "N_CHUVA":    "{F} Chuva de 21 a 28/9 espalhou o césio (AIEA).",
    "N_P19_ISO": "{R} Rua P-19: ferro-velho isolado; fardos de papel atrás do muro.",
    "N_CHUMBO_J": "{F} 25/9: chumbo e cápsula vão para o ferro-velho de J.",
    "N_MG_CAPS":  "{F} Maria Gabriela inclui a cápsula na venda, preocupada.",
    "N_BAIRRO3":  "{D} Ferro-velho III: Setor dos Funcionários (AIEA/CNEN) ou Campinas.",
    "N_ORIGEM_VS": "{F} A cápsula da Vigilância saiu do ferro-velho de J.",
    "N_PAPEL":    "{F} Papel contaminado: fardos, rolos em Anápolis, carga em SP.",
    "N_VIAJA":    "{F} A contaminação viaja com pessoas e mercadorias.",
    "N_R6":       "{F} Rua 6: ferro-velho de Ivo e, ao lado, a casa da família.",
    "N_CARCACA":  "{F} Carcaça do IGR levada ao ferro-velho de Ivo; quebra a balança.",
    "N_DATA_CARC": "{D} Carcaça: 25/9 (Gov. GO) ou 26/9 (AIEA).",
    "N_DEMOL":    "{F} A casa de Ivo foi demolida na descontaminação.",
    "N_CRONO":    "{F} Cronologia de 13 a 28/9 montada na redação.",
})

# --- Rua P-19
rule(room="RUAP19", verb="ENTRAR", forbid=["CHEGOU_P19"], set=["CHEGOU_P19"],
     notes=["N_P19_ISO"],
     text="CAPÍTULO 4 - A CONTAMINAÇÃO SE ESPALHA\f"
          "O material já não estava num lugar só. Partes do aparelho e "
          "fragmentos seguiam caminhos diferentes.\f"
          "{R} Rua P-19, Setor dos Funcionários. Outro ferro-velho isolado. "
          "Pelo portão aberto, equipes de macacão retiram o que estava no "
          "pátio.\f"
          "Cenário desenhado a partir de fotografias do ferro-velho III "
          "publicadas pela AIEA (1988), com créditos da CNEN.")
rule(room="RUAP19", hot="MURO3", verb="EXAMINAR",
     text="{R} Muro de blocos. Atrás, a parede do galpão, de reboco "
          "descascado, e fardos de papel amarrados.\f"
          "Os registros sobre este lugar podem ser consultados (CONSULTAR).")
rule(room="RUAP19", hot="MURO3", verb="CONSULTAR", set=["FICHA7", "RUA6"],
     notes=["N_CHUMBO_J", "N_MG_CAPS", "N_BAIRRO3", "N_ORIGEM_VS"], doc="FICHA7",
     text="A carcaça do aparelho seguiu outro caminho: o ferro-velho de "
          "Ivo, na Rua 6.\n"
          "Mapa atualizado.")
rule(room="RUAP19", hot="PORTAO3", verb="CONSULTAR", set=["FICHA7", "RUA6"],
     notes=["N_CHUMBO_J", "N_MG_CAPS", "N_BAIRRO3", "N_ORIGEM_VS"], doc="FICHA7",
     text="A carcaça do aparelho seguiu outro caminho: o ferro-velho de "
          "Ivo, na Rua 6.\n"
          "Mapa atualizado.")
rule(room="RUAP19", hot="PORTAO3", verb="EXAMINAR",
     text="{R} Portão de chapa, aberto só para as equipes. Lá dentro: chão "
          "de cimento molhado, pneus, um cilindro de gás. Um técnico "
          "carrega um saco. Uma fita marca a área isolada.")
rule(room="RUAP19", hot="PORTAO3", verb="IR",
     text="Não. Só as equipes técnicas entram.")
rule(room="RUAP19", hot="FARDOS", verb="EXAMINAR",
     text="{R} Fardos de papel para reciclagem, empilhados. Papel também "
          "pode levar contaminação adiante (CONSULTAR).")
rule(room="RUAP19", hot="FARDOS", verb="CONSULTAR", set=["VIAJA"],
     notes=["N_PAPEL", "N_VIAJA", "N_CHUVA"], doc="VIAJA",
     text="Helena anota: a contaminação não fica onde começa.")
rule(room="RUAP19", hot="FARDOS", verb="PEGAR",
     text="Nada sai daqui, a não ser pelas mãos das equipes.")
rule(room="RUAP19", hot="CALCADA", verb="EXAMINAR",
     text="{F} A própria calçada desta rua aparece na lista de pontos "
          "monitorados pela CNEN.")
rule(room="RUAP19", hot="CASAS3", verb="EXAMINAR",
     text="{R} Casas térreas da vizinhança, janelas fechadas.")

# --- Rua 6
rule(room="RUA6", verb="ENTRAR", forbid=["CHEGOU_R6"], set=["CHEGOU_R6"],
     text="{R} Rua 6, Setor Norte Ferroviário. Dois lotes isolados, lado a "
          "lado. Técnicos de macacão trabalham no chão de lama e pedras.\f"
          "Cenário desenhado a partir de fotografias da descontaminação no "
          "Setor Norte Ferroviário (CARA) e da AIEA (1988).")
rule(room="RUA6", hot="LOTE_FV", verb="EXAMINAR",
     text="{R} O lote do ferro-velho, atrás de um muro de tijolo. O chão "
          "virou lama, com pedras e tábuas. Tambores esperam na divisa.")
rule(room="RUA6", hot="LOTE_FV", verb="CONSULTAR", set=["FICHA8"],
     notes=["N_R6", "N_CARCACA", "N_DATA_CARC", "N_DEMOL"], doc="FICHA8",
     image="limpeza_fv2",
     text="{F} Registro: técnicos limpam o terreno do Ferro-velho II, na Rua "
          "6. Ilustração do jogo a partir de foto da AIEA; figuras genéricas.\f"
          "Ferro-velho e casa: dois lugares, duas histórias que se tocam.\f"
          "Na redação, Helena pode juntar tudo numa cronologia.")
rule(room="RUA6", hot="CASA_IVO", verb="CONSULTAR", set=["FICHA8"],
     notes=["N_R6", "N_CARCACA", "N_DATA_CARC", "N_DEMOL"], doc="FICHA8",
     image="limpeza_fv2",
     text="{F} Registro: técnicos limpam o terreno do Ferro-velho II, na Rua "
          "6. Ilustração do jogo a partir de foto da AIEA; figuras genéricas.\f"
          "Ferro-velho e casa: dois lugares, duas histórias que se tocam.\f"
          "Na redação, Helena pode juntar tudo numa cronologia.")
rule(room="RUA6", hot="CASA_IVO", verb="EXAMINAR",
     text="{R} A casa ao lado do ferro-velho, também isolada. Helena não "
          "se aproxima.")
rule(room="RUA6", hot="CASA_IVO", verb="IR",
     text="Não. A casa está isolada.")
rule(room="RUA6", hot="CASA_IVO", verb="USAR", item="CAMERA",
     text="Helena guarda a câmera. Aqui não.")
rule(room="RUA6", hot="LOTE_FV", verb="IR",
     text="Não. Só as equipes técnicas entram.")
rule(room="RUA6", hot="ARVORE6", verb="EXAMINAR",
     text="{R} Uma árvore na calçada. A rua parece igual às outras.")
rule(room="RUA6", hot="RUA6", verb="EXAMINAR",
     text="{F} Na AIEA, os principais focos ficam numa área de cerca de "
          "1 km2, nos setores Aeroporto, Central e Ferroviário.")

# --- Redação: cronologia (só depois da Ficha 8)
rule(room="REDACAO", hot="ARQUIVO", verb="CONSULTAR", req=["FICHA8"], forbid=["FICHA9"],
     set=["FICHA9", "VIGILANCIA"], notes=["N_CRONO"], doc="FICHA9",
     text="A investigação revelou algo muito mais complexo do que a "
          "retirada de um equipamento abandonado.\f"
          "Partes do aparelho e fragmentos do material seguiram caminhos "
          "diferentes, por casas, comércios e outros lugares da cidade.\f"
          "Enquanto isso, pessoas adoeciam sem entender a causa.\f"
          "Em 28/9, uma delas ligou o pó à doença da família e procurou "
          "ajuda. Mapa atualizado: Vigilância Sanitária.")
rule(room="REDACAO", hot="ARQUIVO", verb="CONSULTAR", req=["FICHA9"], doc="FICHA9")
rule(room="REDACAO", hot="ARQUIVO", verb="CONSULTAR", req=["FICHA6"],
     text="Por enquanto, nada novo no arquivo. Faltam visitas.")
