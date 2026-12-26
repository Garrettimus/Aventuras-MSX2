# -*- coding: utf-8 -*-
"""Capítulo 2 - O MÓDULO (14/03/2043, fim da tarde).
Executado dentro de cap1.py. Dana e Rafael seguem a trilha do jipe da base
até o fosso K7, a noroeste de Dédalo, e encontram o módulo soviético."""

NOTES.update({
    "N_JIPE_VAZIO": "{X} Jipe da base parado: bateria a zero, ninguém.",
    "N_DESTINO":   "{X} Destino gravado no jipe: fosso K7.",
    "N_A_PE":      "{X} Pegadas de uma pessoa saem do jipe para o fosso.",
    "N_FOSSOS":    "{F} Há mais de 200 fossos de teto desabado na Lua.",
    "N_CAVERNA":   "{F} 2024: radar da LRO mostra caverna sob um fosso lunar.",
    "N_LK_VISTO":  "{X} No fundo do K7, sob a beirada, um módulo de pouso.",
    "N_SOMBRA":    "{D} Sob a beirada, a sombra esconderia o módulo das sondas?",
    "N_LK":        "{F} LK: módulo lunar soviético para um só cosmonauta.",
    "N_CCCP":      "{X} No LK, CCCP pintado à mão. Nenhum número de série.",
    "N_NUNCA":     "{F} Oficialmente, nenhum LK jamais foi à Lua.",
    "N_ARRASTE":   "{X} Dois sulcos: o LK foi arrastado para baixo da beirada.",
    "N_GONZ":      "{X} As pegadas de González rodeiam o LK e somem na sombra.",
    "N_MAKAROV":   "{F} Kits soviéticos de sobrevivência: pistola Makarov 9x18.",
    "N_COLDRE":    "{X} No LK, coldre e caixa de munição vazios.",
    "N_VARNAKOV":  "{X} Diário do LK: o módulo mudou de lugar com ele dentro.",
    "N_APONTAM":   "{X} \"Eles não falam. Apontam.\"",
    "N_DOIS":      "{X} Desenho no diário do LK: figura alta, dois polegares.",
})

ROOMS.update({
    "PLANICIE": {
        "name": "Planície a noroeste",
        "scene": "planicie", "date": "14/03/43",
        "hotspots": [
            ("JIPE",     "jipe da base", 64, 58, 78, 44),
            ("PEGADAS",  "pegadas", 140, 98, 100, 22),
            ("SEGUIR",   "seguir as pegadas", 204, 64, 50, 26),
            ("HORIZONTE", "horizonte", 0, 38, 200, 16),
            RADIO,
        ],
    },
    "BORDA": {
        "name": "Borda do fosso K7",
        "scene": "borda", "date": "14/03/43",
        "hotspots": [
            ("FOSSO",   "o fosso", 64, 72, 140, 40),
            ("BEIRADA", "beirada saliente", 40, 54, 180, 16),
            ("CORDA",   "corda de descida", 14, 84, 34, 40),
            ("PEGADAS", "pegadas na borda", 52, 112, 70, 16),
            ("VOLTAR",  "voltar ao jipe", 214, 108, 40, 18),
            RADIO,
        ],
    },
    "FOSSO": {
        "name": "Fundo do fosso K7",
        "scene": "fosso", "date": "14/03/43",
        "hotspots": [
            ("LK",        "módulo de pouso", 58, 36, 92, 74),
            ("ESCOTILHA", "escotilha do módulo", 90, 48, 24, 20),
            ("INSCRICAO", "inscrição na lateral", 76, 72, 32, 10),
            ("ARRASTE",   "sulcos no chão", 150, 108, 70, 16),
            ("PEGADAS",   "pegadas", 20, 110, 70, 14),
            ("SOMBRA",    "fundo, sob a beirada", 0, 22, 52, 60),
            ("CORDA",     "corda", 224, 16, 22, 96),
            RADIO,
        ],
    },
    "LK": {
        "name": "Interior do LK",
        "scene": "lk_int", "date": "14/03/43",
        "hotspots": [
            ("VIGIA",   "vigia", 98, 18, 60, 40),
            ("PAINEL",  "painel de controle", 58, 66, 140, 30),
            ("KIT",     "kit de sobrevivência", 6, 58, 42, 44),
            ("DIARIO",  "caderno numa prateleira", 208, 70, 42, 20),
            ("SAIDA",   "escotilha", 210, 20, 42, 40),
            RADIO,
        ],
    },
})

# ---------------------------------------------------------------- Planície
rule(room="PLANICIE", verb="ENTRAR", forbid=["CHEGOU_PLA"], set=["CHEGOU_PLA"],
     text="CAPÍTULO 2 - O MÓDULO\f"
          "{X} Vocês seguem as trilhas no jipe do Orfeu. Dana dirige. Ingrid "
          "ficou na base com os restos de Juana; Kenji, no Orfeu.\f"
          "{X} Quarenta minutos a noroeste, fora da cratera, o jipe da base "
          "aparece parado na planície.")
rule(room="PLANICIE", hot="JIPE", verb="EXAMINAR", set=["JIPE"], notes=["N_JIPE_VAZIO"],
     text="{X} O jipe da colônia. Bateria a zero, painel apagado. Ninguém "
          "dentro.\f"
          "{X} No banco, uma garrafa de oxigênio reserva, vazia.")
rule(room="PLANICIE", hot="JIPE", verb="CONSULTAR", req=["JIPE"], notes=["N_DESTINO"],
     text="Você liga o computador do jipe com a bateria do seu traje.\f"
          "{X} Destino programado: \"K7\". Não era o depósito do norte. "
          "Esteban González foi direto ao fosso.")
rule(room="PLANICIE", hot="JIPE", verb="CONSULTAR",
     text="Primeiro examine o jipe.")
rule(room="PLANICIE", hot="PEGADAS", verb="EXAMINAR", set=["PEGADAS_V"],
     notes=["N_A_PE", "N_FOSSOS"],
     text="{X} Pegadas de uma pessoa saem do jipe e seguem a pé, para "
          "oeste. Passos longos, de quem tem pressa.\f"
          "{F} Já foram fotografados mais de 200 fossos na Lua: buracos onde o "
          "teto de uma cavidade desabou.\f"
          "Mapa atualizado.")
rule(room="PLANICIE", hot="SEGUIR", verb="IR", req=["PEGADAS_V"], go="BORDA")
rule(room="PLANICIE", hot="SEGUIR", verb="IR",
     text="Seguir o quê? Examine o chão primeiro.")
rule(room="PLANICIE", hot="SEGUIR", verb="EXAMINAR",
     text="{R} Para oeste, o chão afunda numa mancha escura.")
rule(room="PLANICIE", hot="HORIZONTE", verb="EXAMINAR",
     text="{R} A Lua é pequena: o horizonte fica a uns 2,5 km. Parece "
          "perto demais.")
rule(room="PLANICIE", hot="RADIO", verb="CONVERSAR", req=["PEGADAS_V"],
     text="{X} Dana: - Esteban saiu a pé com uma garrafa vazia no banco. "
          "Ele sabia que não ia voltar.")
radio_default("PLANICIE", "{X} Dana: - Não se afaste do jipe sem me avisar.")

# ---------------------------------------------------------------- Borda
rule(room="BORDA", verb="ENTRAR", forbid=["CHEGOU_BOR"], set=["CHEGOU_BOR"],
     text="{X} A borda do fosso K7. Um buraco de uns cem metros de largura, "
          "de paredes quase verticais.\f"
          "{X} O sol rasante não chega ao fundo. Metade do fosso é sombra "
          "absoluta.")
rule(room="BORDA", hot="FOSSO", verb="EXAMINAR", set=["VIU_LK"],
     notes=["N_LK_VISTO", "N_CAVERNA"],
     text="{X} A lanterna do capacete desce pela parede. Lá embaixo, a uns "
          "trinta metros, sob a beirada, uma forma de pernas abertas.\f"
          "{X} Um módulo de pouso.\f"
          "{F} Em 2024, uma equipe italiana mostrou, com dados de radar da "
          "sonda LRO, que um fosso no Mar da Tranquilidade leva a uma "
          "caverna.")
rule(room="BORDA", hot="BEIRADA", verb="EXAMINAR", notes=["N_SOMBRA"],
     text="{R} A borda se projeta sobre o fundo como um teto. Vista de "
          "cima, a sombra esconde tudo o que está embaixo dela.\f"
          "{D} Por isso as sondas nunca o viram? Ou viram, e alguém o "
          "catalogou como rocha?")
rule(room="BORDA", hot="CORDA", verb="EXAMINAR", set=["CORDA"],
     text="{X} Uma corda de escalada presa a uma estaca com a marca da "
          "base. Os colonos já desceram aqui.")
rule(room="BORDA", hot="CORDA", verb="IR", req=["CORDA", "VIU_LK"], go="FOSSO")
rule(room="BORDA", hot="CORDA", verb="IR", req=["CORDA"],
     text="{X} Dana: - Descer para onde? Olhe o fundo primeiro.")
rule(room="BORDA", hot="CORDA", verb="IR",
     text="Descer como? Procure um jeito seguro.")
rule(room="BORDA", hot="PEGADAS", verb="EXAMINAR",
     text="{X} As pegadas de Esteban chegam até a estaca da corda.")
rule(room="BORDA", hot="VOLTAR", verb="IR", go="PLANICIE")
rule(room="BORDA", hot="VOLTAR", verb="EXAMINAR", text="O caminho de volta aos jipes.")
radio_default("BORDA", "{X} Dana: - Eu desço primeiro. Você segura a corda.")

# ---------------------------------------------------------------- Fundo do fosso
rule(room="FOSSO", verb="ENTRAR", forbid=["CHEGOU_FOS"], set=["CHEGOU_FOS"],
     notes=["N_LK"],
     text="{X} No fundo, sob a beirada, as lanternas encontram o módulo: "
          "um casco esférico sobre quatro pernas.\f"
          "{F} É um LK, o módulo lunar soviético. Levava um único "
          "cosmonauta. Três foram testados sem tripulação em órbita da Terra, "
          "em 1970 e 1971.\f"
          "Para a história do programa: CONSULTAR o módulo.")
rule(room="FOSSO", hot="LK", verb="EXAMINAR",
     text="{R} Casco esférico, antenas dobradas, escada até a escotilha. "
          "Coberto de uma poeira fina, sem marcas de mãos.")
rule(room="FOSSO", hot="LK", verb="CONSULTAR", set=["FICHA_URSS"], notes=["N_NUNCA"],
     doc="DOC_URSS",
     text="{X} Dana: - Eu treinei para voar na Soyuz. Nunca ouvi falar de um "
          "LK fora da Terra. Ninguém ouviu.")
rule(room="FOSSO", hot="INSCRICAO", verb="EXAMINAR", notes=["N_CCCP"],
     text="{X} Pintado à mão, em vermelho desbotado: CCCP. Nenhum número de "
          "série, nenhum nome.")
rule(room="FOSSO", hot="ARRASTE", verb="EXAMINAR", set=["ARRASTE"], notes=["N_ARRASTE"],
     text="{X} Dois sulcos largos vêm do centro do fosso, onde bate a luz, "
          "até aqui, embaixo da beirada.\f"
          "{X} O LK não pousou neste lugar. Foi arrastado para a sombra.\f"
          "{F} Sem vento nem chuva, sulcos assim duram décadas.")
rule(room="FOSSO", hot="PEGADAS", verb="EXAMINAR", req=["ARRASTE"], set=["GONZ"], notes=["N_GONZ"],
     text="{X} As pegadas de Esteban rodeiam o LK duas vezes, sobem a "
          "escada, descem... e seguem para o fundo da sombra.\f"
          "{X} Lá, simplesmente acabam.")
rule(room="FOSSO", hot="PEGADAS", verb="EXAMINAR",
     text="{X} Pegadas de botas por todo lado. Antes, entenda as marcas "
          "maiores no chão: os sulcos.")
rule(room="FOSSO", hot="SOMBRA", verb="EXAMINAR",
     text="{X} O fundo, sob a beirada. A lanterna ilumina regolito liso e, "
          "depois, nada. A luz parece não voltar.")
rule(room="FOSSO", hot="ESCOTILHA", verb="EXAMINAR", forbid=["ESCOTILHA"],
     text="{X} Uma escotilha redonda, fechada. A trava externa está "
          "engatada.")
rule(room="FOSSO", hot="ESCOTILHA", verb="EXAMINAR",
     text="{X} A escotilha está aberta.")
rule(room="FOSSO", hot="ESCOTILHA", verb="USAR", item="KIT", forbid=["ESCOTILHA"],
     set=["ESCOTILHA"],
     text="{X} A trava é simples, feita para luvas grossas. Com o alicate, "
          "ela cede. A escotilha abre para dentro, sem um som.")
rule(room="FOSSO", hot="ESCOTILHA", verb="IR", req=["ESCOTILHA"], go="LK")
rule(room="FOSSO", hot="ESCOTILHA", verb="IR",
     text="Está fechada. A trava externa precisa de ferramenta.")
rule(room="FOSSO", hot="CORDA", verb="IR", go="BORDA")
rule(room="FOSSO", hot="CORDA", verb="EXAMINAR", text="A corda até a borda.")
rule(room="FOSSO", hot="RADIO", verb="CONVERSAR", req=["LK_LIDO", "GONZ"],
     forbid=["CAP3"], set=["CAP3"],
     text="{X} Dana: - Esteban entrou nessa sombra e não saiu. E o piloto "
          "deste módulo também não.\f"
          "{X} - O sol se põe em duas horas. Ninguém fica aqui no escuro. "
          "Voltamos à base e contamos tudo a Houston.\f"
          "Mapa atualizado.")
rule(room="FOSSO", hot="RADIO", verb="CONVERSAR", req=["LK_LIDO"],
     text="{X} Dana: - Antes de ir, quero entender como esse módulo chegou "
          "aqui. E para onde Esteban foi.")
radio_default("FOSSO", "{X} Dana: - Eu leio russo. Se houver alguma coisa escrita, "
              "me chame.")

# ---------------------------------------------------------------- Interior do LK
rule(room="LK", verb="ENTRAR", forbid=["CHEGOU_LK"], set=["CHEGOU_LK"],
     text="{X} Você mal cabe de traje. Uma cabine do tamanho de um "
          "armário, com uma vigia na frente.\f"
          "{X} Ninguém. Nenhum corpo. O módulo está vazio e arrumado.")
rule(room="LK", hot="VIGIA", verb="EXAMINAR",
     text="{X} Pela vigia, só a parede do fosso. O módulo foi posto de cara "
          "para a rocha.")
rule(room="LK", hot="PAINEL", verb="EXAMINAR",
     text="{X} Mostradores com letras cirílicas, todos a zero. Os "
          "interruptores estão desligados, um a um, com cuidado.")
rule(room="LK", hot="KIT", verb="EXAMINAR", set=["COLDRE"], notes=["N_MAKAROV", "N_COLDRE"],
     text="{F} Os kits de sobrevivência soviéticos dos anos 1960 levavam "
          "uma pistola Makarov, de calibre 9x18 mm.\f"
          "{X} Aqui está o coldre. Vazio. Ao lado, uma caixa de munição "
          "aberta, sem nenhuma bala.")
rule(room="LK", hot="DIARIO", verb="EXAMINAR",
     text="{X} Um caderno de capa dura, preso por um elástico.")
rule(room="LK", hot="DIARIO", verb="PEGAR", forbid=["DIARIO_LK"], set=["DIARIO_LK"],
     text="{X} Você pega o caderno. Está escrito a lápis, em russo. Dana "
          "lê russo.")
rule(room="LK", hot="DIARIO", verb="PEGAR", text="Já está com você.")
rule(room="LK", hot="RADIO", verb="CONVERSAR", req=["DIARIO_LK"], forbid=["LK_LIDO"],
     set=["LK_LIDO"], notes=["N_VARNAKOV", "N_APONTAM", "N_DOIS"], doc="DOC_LK",
     text="{X} Dana fecha o caderno. - O nome dele está na contracapa. "
          "Major Ilya Varnakov.\f"
          "Sobre outros cosmonautas que nunca existiram oficialmente: "
          "INVENTÁRIO, diário.")
rule(room="LK", hot="RADIO", verb="CONVERSAR", req=["LK_LIDO"],
     text="{X} Dana: - Eu não quero mais ficar aqui dentro.")
radio_default("LK", "{X} Dana, da escada: - O que tem aí dentro?")
rule(room="LK", hot="SAIDA", verb="IR", go="FOSSO")
rule(room="LK", hot="SAIDA", verb="EXAMINAR", text="A escotilha, de volta ao fosso.")

# ---------------------------------------------------------------- inventário
rule(room="INV", hot="DIARIO_LK", verb="EXAMINAR", req=["LK_LIDO"], set=["FICHA_PERD"],
     doc="DOC_PERDIDOS",
     text="{X} O diário do major Varnakov, cosmonauta que não consta de "
          "nenhuma lista.")
rule(room="INV", hot="DIARIO_LK", verb="EXAMINAR",
     text="{X} Um caderno em russo, a lápis. Dana pode ler.")
