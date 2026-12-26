# -*- coding: utf-8 -*-
"""Capítulo 3 - A NOITE (14 a 15/03/2043). Executado dentro de cap1.py.
O sol se põe. Houston responde em eco. O gravador de Carlos conta o resto.
Na manhã seguinte, Kenji desapareceu."""

NOTES.update({
    "N_ESCURO":   "{F} Noite no lado oculto: sem a Terra no céu para clarear.",
    "N_ECO":      "{X} Houston repete a mesma frase, igual, seis vezes.",
    "N_SINAL":    "{X} Receptor: sinal fraco, pulsando, vindo de baixo do chão.",
    "N_SSTV":     "{X} O sinal é varredura lenta. Fraco demais para virar imagem.",
    "N_SANTIAGO": "{X} Santiago Villa, no depósito: sem sangue, sem olhos.",
    "N_RICOCHETE": "{X} Amassados redondos na parede: tiros que ricochetearam.",
    "N_9X18":     "{X} Estojos de 9x18 mm no chão do depósito.",
    "N_PISTOLA":  "{X} A pistola do LK foi disparada aqui dentro.",
    "N_GONZ_MENTIU": "{X} Esteban disse ir ao norte; o jipe foi ao K7.",
    "N_RAMON":    "{X} Ramón sumiu em 6/3. O traje ficou no suporte.",
    "N_CARLOS":   "{X} Carlos saiu em 7/3 para \"descobrir\". O sinal vem do K7.",
    "N_LUZ2":     "{X} 14/3, 23h: a luz verde de novo, sobre a borda. Pulsa.",
    "N_KENJI":    "{X} 15/3: Kenji sumiu. O traje dele está no suporte.",
    "N_0312":     "{X} Eclusa: ciclo às 03h12. Nenhum traje registrado.",
})

ROOMS.update({
    "LAB_N": {
        "name": "Base - rádio, à noite",
        "scene": "lab_n", "date": "14/03/43",
        "hotspots": [
            ("CONSOLE",  "console de comunicação", 16, 58, 76, 40),
            ("RECEPTOR", "receptor do telescópio", 158, 26, 54, 74),
            ("VIGIA",    "vigia", 218, 18, 34, 34),
            ("P_HAB",    "corredor do alojamento", 222, 62, 32, 50),
            RADIO,
        ],
    },
    "HAB_N": {
        "name": "Base - alojamento, noite",
        "scene": "hab_n", "date": "14/03/43",
        "hotspots": [
            ("CATRES",  "catres", 6, 40, 78, 66),
            ("VIGIA",   "vigia", 110, 24, 32, 28),
            ("MANTA",   "marca no chão", 98, 96, 64, 22),
            ("P_LAB",   "corredor do rádio", 180, 30, 30, 52),
            ("P_DEP",   "porta do depósito", 86, 40, 20, 64),
            RADIO,
        ],
    },
    "DEPOSITO": {
        "name": "Base Dédalo - depósito",
        "scene": "deposito", "date": "14/03/43",
        "hotspots": [
            ("CANTO",    "canto atrás das caixas", 168, 66, 70, 46),
            ("PAREDE",   "parede de metal", 70, 20, 90, 50),
            ("ESTOJOS",  "objetos no chão", 96, 104, 50, 14),
            ("GRAVADOR", "gravador numa prateleira", 16, 44, 40, 18),
            ("REATOR",   "painel do reator", 16, 70, 46, 40),
            ("P_HAB",    "porta do alojamento", 222, 20, 30, 40),
            RADIO,
        ],
    },
    "ECLUSA_N": {
        "name": "Base - eclusa, à noite",
        "scene": "eclusa_n", "date": "15/03/43",
        "hotspots": [
            ("TRAJES",  "suporte de trajes", 74, 30, 92, 80),
            ("PAINEL",  "painel da eclusa", 176, 48, 26, 30),
            ("P_HAB",   "porta do alojamento", 206, 36, 22, 66),
            ("SAIDA",   "escotilha externa", 6, 30, 58, 72),
            RADIO,
        ],
    },
})

# ---------------------------------------------------------------- Rádio, à noite
rule(room="LAB_N", verb="ENTRAR", forbid=["CHEGOU_RDN"], set=["CHEGOU_RDN"],
     notes=["N_ESCURO"],
     text="CAPÍTULO 3 - A NOITE\f"
          "{F} O sol se põe em Dédalo. A noite lunar dura cerca de duas "
          "semanas terrestres.\f"
          "{F} No lado visível, a Terra clareia as noites. Aqui não há "
          "Terra no céu. Além das luzes da base, escuridão total.\f"
          "{X} Dana manda Kenji deixar o Orfeu e dormir na base. Os quatro "
          "juntos. Ninguém sozinho.\f"
          "{X} Ingrid esperava vocês na eclusa. - Encontrei Santiago. No "
          "depósito.")
rule(room="LAB_N", hot="CONSOLE", verb="CONVERSAR", forbid=["HOUSTON_ECO"],
     set=["HOUSTON_ECO"], notes=["N_ECO"],
     text="Você relata a Houston: o jipe vazio, o fosso K7, o LK, o diário "
          "do major Varnakov.\f"
          "{X} O atraso normal é de uns dois segundos. Passam vinte. Depois:\f"
          "{X} - Dédalo, confirme as coordenadas do fosso.\f"
          "Você confirma.\f"
          "{X} - Dédalo, confirme as coordenadas do fosso.\f"
          "A mesma frase. A mesma voz, a mesma pausa no meio. Seis vezes. "
          "Depois, só chiado.")
rule(room="LAB_N", hot="CONSOLE", verb="CONVERSAR",
     text="{X} Você chama Houston. O enlace está ativo. Ninguém responde.")
rule(room="LAB_N", hot="CONSOLE", verb="EXAMINAR",
     text="{X} Enlace ativo, sinal forte do satélite. O problema não está "
          "aqui.")
rule(room="LAB_N", hot="RECEPTOR", verb="EXAMINAR", forbid=["SINAL"], set=["SINAL"],
     notes=["N_SINAL"],
     text="{X} O receptor de Carlos está registrando alguma coisa. Um sinal "
          "fraquíssimo, que pulsa a cada trinta segundos.\f"
          "{X} A antena do radiotelescópio aponta para o céu. Mas o sinal "
          "entra pelos lóbulos de baixo: vem de baixo do horizonte. De "
          "dentro do chão, a noroeste.\f"
          "Para analisar o sinal: CONSULTAR o receptor.")
rule(room="LAB_N", hot="RECEPTOR", verb="EXAMINAR",
     text="{X} O sinal continua. Trinta segundos. Pulso. Trinta segundos.")
rule(room="LAB_N", hot="RECEPTOR", verb="CONSULTAR", req=["SINAL"], set=["FICHA_SSTV"],
     notes=["N_SSTV"], doc="DOC_SSTV",
     text="{X} Cada pulso é uma linha. O tom sobe e desce com o brilho. É "
          "uma imagem, chegando em varredura lenta.\f"
          "{X} Mas fraca demais: o receptor só monta chiado. Seria preciso "
          "um repetidor perto da origem.")
rule(room="LAB_N", hot="RECEPTOR", verb="CONSULTAR",
     text="Primeiro examine o receptor.")
rule(room="LAB_N", hot="VIGIA", verb="EXAMINAR",
     text="{X} Lá fora, só o reflexo do próprio rosto no vidro.")
rule(room="LAB_N", hot="P_HAB", verb="IR", go="HAB_N")
rule(room="LAB_N", hot="P_HAB", verb="EXAMINAR", text="O corredor até o alojamento.")
radio_default("LAB_N", "{X} Kenji: - Quatro adultos com medo do escuro. Na Lua. "
              "Ótimo.")

# ---------------------------------------------------------------- Depósito
rule(room="DEPOSITO", verb="ENTRAR", forbid=["CHEGOU_DEP"], set=["CHEGOU_DEP"],
     text="{X} O depósito: caixas de suprimentos, tanques, o painel do "
          "pequeno reator de fissão que dá energia à base.\f"
          "{X} Ingrid fica na porta. Não entra de novo.")
rule(room="DEPOSITO", hot="CANTO", verb="EXAMINAR", forbid=["SANTIAGO"], set=["SANTIAGO"],
     notes=["N_SANTIAGO"],
     text="{X} Atrás das caixas, encolhido, Santiago Villa, o biólogo. Ele "
          "se escondeu aqui.\f"
          "{X} Ingrid, da porta: - Não há sangue. Nem uma gota. Nem no chão. "
          "As órbitas estão vazias, como se os olhos tivessem estourado.\f"
          "{X} Você cobre o rosto dele com um pano. Suas mãos tremem.")
rule(room="DEPOSITO", hot="CANTO", verb="EXAMINAR",
     text="{X} Santiago, coberto com um pano. Ninguém mexe nele.")
rule(room="DEPOSITO", hot="PAREDE", verb="EXAMINAR", set=["RICOCHETE"], notes=["N_RICOCHETE"],
     text="{X} Na parede de metal, amassados pequenos e redondos, com "
          "riscos em volta.\f"
          "{X} Marcas de tiros que bateram em alguma coisa dura e "
          "ricochetearam.")
rule(room="DEPOSITO", hot="ESTOJOS", verb="EXAMINAR",
     text="{X} Pequenos cilindros de latão espalhados pelo chão.")
rule(room="DEPOSITO", hot="ESTOJOS", verb="PEGAR", req=["COLDRE"], forbid=["ESTOJOS"],
     set=["ESTOJOS"], notes=["N_9X18", "N_PISTOLA"],
     text="{X} Estojos de 9x18 mm. Munição de Makarov.\f"
          "{X} A pistola do coldre vazio do LK veio parar aqui. E foi "
          "disparada contra alguma coisa que não caiu.")
rule(room="DEPOSITO", hot="ESTOJOS", verb="PEGAR", forbid=["ESTOJOS"], set=["ESTOJOS"],
     notes=["N_9X18"],
     text="{X} Estojos de 9x18 mm. Munição de pistola, antiga. Numa base "
          "científica?")
rule(room="DEPOSITO", hot="ESTOJOS", verb="PEGAR", text="Você já recolheu os estojos.")
rule(room="DEPOSITO", hot="GRAVADOR", verb="EXAMINAR",
     text="{X} Um gravador de voz com o nome de Carlos Disch.")
rule(room="DEPOSITO", hot="GRAVADOR", verb="PEGAR", forbid=["GRAVADOR"], set=["GRAVADOR"],
     text="{X} Você pega o gravador de Carlos. Para ouvir: INVENTÁRIO, "
          "gravador.")
rule(room="DEPOSITO", hot="GRAVADOR", verb="PEGAR", text="Já está com você.")
rule(room="DEPOSITO", hot="REATOR", verb="EXAMINAR",
     text="{X} O painel do reator de fissão. Funcionando, sem alarmes. A "
          "base vai ter energia por anos, com ou sem gente.")
rule(room="DEPOSITO", hot="P_HAB", verb="IR", go="HAB_N")
rule(room="DEPOSITO", hot="P_HAB", verb="EXAMINAR", text="A porta do alojamento.")
radio_default("DEPOSITO", "{X} Ingrid: - Eu fico aqui na porta, Rafael. Não me peça "
              "para entrar.")

# ---------------------------------------------------------------- Alojamento, à noite
rule(room="HAB_N", verb="ENTRAR", forbid=["CHEGOU_HBN"], set=["CHEGOU_HBN"],
     text="{X} O alojamento à noite. Dana tirou a manta de Juana para o "
          "depósito. O cheiro ficou.")
rule(room="HAB_N", hot="VIGIA", verb="EXAMINAR", req=["SINAL", "HOUSTON_ECO"], forbid=["LUZ_VERDE"],
     set=["LUZ_VERDE"], notes=["N_LUZ2"], image="verde_hab",
     text="{X} 23h. Lá fora, sobre a borda de Dédalo, a noroeste, uma luz "
          "esverdeada. A intensidade varia. O brilho pulsa.\f"
          "{X} Os quatro ficam na vigia, sem falar, por meia hora.\f"
          "{X} Então ela se apaga.")
rule(room="HAB_N", hot="VIGIA", verb="EXAMINAR",
     text="{X} Escuridão. Nenhuma estrela some ou aparece. Nada se mexe.")
rule(room="HAB_N", hot="MANTA", verb="EXAMINAR",
     text="{X} O lugar onde estava Juana. A marca do macacão no chão.")
rule(room="HAB_N", hot="CATRES", verb="EXAMINAR",
     req=["HOUSTON_ECO", "DIARIO2"], forbid=["DORMIU"],
     text="Antes de dormir, falta alguma coisa. Lá fora, a noite ainda não "
          "mostrou tudo.")
rule(room="HAB_N", hot="CATRES", verb="EXAMINAR",
     text="{X} Seis catres agora: os cinco da base e um de campanha, para "
          "Kenji. Ninguém quer o de Juana.")
rule(room="HAB_N", hot="CATRES", verb="USAR", item="CADERNO",
     text="Não é hora de escrever. É hora de dormir, ou de vigiar.")
rule(room="HAB_N", hot="CATRES", verb="CONVERSAR",
     text="Ninguém dorme ainda.")
rule(room="HAB_N", hot="P_LAB", verb="IR", go="LAB_N")
rule(room="HAB_N", hot="P_LAB", verb="EXAMINAR", text="O corredor até o rádio.")
rule(room="HAB_N", hot="P_DEP", verb="IR", go="DEPOSITO")
rule(room="HAB_N", hot="P_DEP", verb="EXAMINAR",
     text="A porta do depósito. Ingrid conseguiu abri-la enquanto vocês "
          "estavam no fosso.")
rule(room="HAB_N", hot="RADIO", verb="CONVERSAR",
     req=["LUZ_VERDE", "DIARIO2"], forbid=["DORMIU"],
     set=["DORMIU"], notes=["N_KENJI"],
     text="{X} Dana: - Turnos de vigia de uma hora, como eles fizeram. "
          "Todos no alojamento, luzes acesas.\f"
          "{X} Kenji pega o último turno. - Pode deixar, comandante. Eu nunca "
          "dormi bem em lugar novo.\f"
          "Você dorme sem sonhar.\f"
          "{X} 06h. Ingrid sacode o seu ombro. O catre de Kenji está vazio. "
          "O lençol, dobrado.\f"
          "{X} Vocês o chamam, revistam os módulos, o rádio do traje. Nada. "
          "Nenhum sinal de luta, nada fora do lugar.\f"
          "Agora a eclusa precisa ser verificada.\f"
          "Mapa atualizado.")
rule(room="HAB_N", hot="RADIO", verb="CONVERSAR", req=["DORMIU"],
     text="{X} Dana: - Eclusa. Quero ver o registro.")
rule(room="HAB_N", hot="RADIO", verb="CONVERSAR",
     req=["HOUSTON_ECO", "DIARIO2"],
     text="{X} Dana: - Ninguém dorme enquanto houver alguma coisa lá fora "
          "que a gente não viu. Fique de olho na vigia.")
radio_default("HAB_N", "{X} Dana: - Não vamos dormir antes de saber tudo o que "
              "eles sabiam. Ouça o que Carlos deixou.")

# ---------------------------------------------------------------- Eclusa, de manhã
rule(room="ECLUSA_N", verb="ENTRAR", forbid=["CHEGOU_ECN"], set=["CHEGOU_ECN"],
     text="{X} A eclusa. Luzes de serviço. O ar está mais frio do que "
          "deveria.")
rule(room="ECLUSA_N", hot="TRAJES", verb="EXAMINAR", req=["DORMIU"], set=["TRAJE_K"],
     text="{X} Os três trajes dos colonos. Os três de vocês. E o de Kenji, "
          "no lugar dele, seco e frio.\f"
          "{X} Ninguém sai na Lua sem traje. Ninguém.")
rule(room="ECLUSA_N", hot="PAINEL", verb="CONSULTAR", req=["DORMIU"], set=["CICLO_K"], notes=["N_0312"],
     text="{X} 15/3, 03h12: abertura da escotilha interna. Vácuo na câmara. "
          "Abertura da externa. Fechamento.\f"
          "{X} Nenhum traje registrado. 03h12, a mesma hora em que Carlos "
          "saiu, oito dias atrás.")
rule(room="ECLUSA_N", hot="PAINEL", verb="EXAMINAR",
     text="{X} O registro de ciclos. Para ler: CONSULTAR.")
rule(room="ECLUSA_N", hot="RADIO", verb="CONVERSAR", req=["TRAJE_K", "CICLO_K"],
     forbid=["CAP4"], set=["CAP4"],
     text="{X} Dana, em voz baixa: - O fosso. Tudo começa e acaba naquele "
          "fosso.\f"
          "{X} - Ingrid fica na base, trancada no rádio. Rafael, você vem "
          "comigo. Pegue o que tiver de rádio.\f"
          "Mapa atualizado.")
radio_default("ECLUSA_N", "{X} Ingrid: - Kenji não sairia sem dizer nada. Ele "
              "reclamava até de ir ao banheiro sozinho.")
rule(room="ECLUSA_N", hot="P_HAB", verb="IR", go="HAB_N")
rule(room="ECLUSA_N", hot="P_HAB", verb="EXAMINAR", text="A porta do alojamento.")
rule(room="ECLUSA_N", hot="SAIDA", verb="EXAMINAR",
     text="{X} A escotilha externa. Do lado de fora do vidro, nenhuma "
          "pegada nova.")
rule(room="ECLUSA_N", hot="SAIDA", verb="IR",
     text="Use o mapa quando estiver pronto para sair.")

# ---------------------------------------------------------------- inventário
rule(room="INV", hot="GRAVADOR", verb="EXAMINAR", forbid=["DIARIO2"], set=["DIARIO2"],
     notes=["N_GONZ_MENTIU", "N_RAMON", "N_CARLOS"], doc="DOC_DIARIO2",
     text="{X} A voz de Carlos para no meio de uma respiração. O gravador "
          "continua rodando, em silêncio, até o fim da fita.")
rule(room="INV", hot="GRAVADOR", verb="EXAMINAR", doc="DOC_DIARIO2")
rule(room="INV", hot="ESTOJOS", verb="EXAMINAR",
     text="{X} Estojos de latão, 9x18 mm. Munição de pistola Makarov.")
