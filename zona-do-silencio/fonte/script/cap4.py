# -*- coding: utf-8 -*-
"""Capítulo 4 - SEM RASTRO (15/03/2043, noite lunar). Executado dentro de cap1.py.
O LK sumiu do fosso sem deixar marca. Sob o lugar onde ele estava, uma
protuberância se abre numa passagem. Dana proíbe a descida; Rafael deixa um
repetidor na boca para captar o sinal que vem de baixo."""

NOTES.update({
    "N_SEMRASTRO": "{X} O LK sumiu do fosso. Nenhum sulco, nenhuma marca de saída.",
    "N_VACUO":     "{F} No vácuo, nada apaga uma marca no chão.",
    "N_SEM_KENJI": "{X} No fosso, só as nossas pegadas de ontem. Nada de Kenji.",
    "N_PROTUB":    "{X} Sob o LK, uma protuberância lisa e fria, curva como casca.",
    "N_ABERTA":    "{X} A casca se abriu como uma pálpebra. Há uma passagem.",
    "N_NERVURA":   "{X} Paredes com nervuras, como costelas. Não é rocha.",
    "N_TUBOS":     "{F} Tubos de lava lunares têm paredes de rocha vulcânica.",
    "N_POLEGAR":   "{X} Na poeira da passagem: marcas de dedos longos. Dois polegares.",
    "N_RELOGIO":   "{X} O relógio de Kenji, na entrada. Parado às 03h12.",
    "N_SINAL_FORTE": "{X} Aqui o sinal é forte: vem lá de baixo.",
    "N_TRAJE5":    "{X} O sinal se identifica: traje 5, câmera do capacete. Carlos.",
})

ROOMS.update({
    "FOSSO_N": {
        "name": "Fosso K7, à noite",
        "scene": "fosso_n", "date": "15/03/43",
        "hotspots": [
            ("VAZIO",  "onde estava o LK", 54, 86, 100, 26),
            ("PROTUB", "protuberância", 76, 70, 56, 22),
            ("CHAO",   "chão do fosso", 150, 108, 90, 16),
            ("CAIXA",  "caixa de equipamento", 176, 84, 36, 22),
            ("SOMBRA", "fundo, sob a beirada", 0, 22, 52, 60),
            ("CORDA",  "corda", 224, 16, 22, 96),
            RADIO,
        ],
    },
    "PASSAGEM": {
        "name": "A passagem",
        "scene": "passagem", "date": "15/03/43",
        "hotspots": [
            ("DESCIDA", "a descida", 92, 54, 72, 50),
            ("PAREDES", "paredes", 6, 20, 70, 90),
            ("LUZ",     "claridade no fundo", 112, 70, 32, 22),
            ("OBJETO",  "algo brilhando na poeira", 170, 108, 30, 12),
            ("SUBIR",   "abertura, para cima", 200, 12, 54, 30),
            RADIO,
        ],
    },
})

# ---------------------------------------------------------------- Fosso, à noite
rule(room="FOSSO_N", verb="ENTRAR", forbid=["CHEGOU_FSN"], set=["CHEGOU_FSN"],
     text="CAPÍTULO 4 - SEM RASTRO\f"
          "{X} Vocês descem pela corda com a caixa de equipamento de rádio. "
          "Os faróis do jipe, lá em cima, desenham um círculo branco no "
          "fundo.\f"
          "{X} Dana para no último metro da corda.\f"
          "{X} O LK não está mais lá.")
rule(room="FOSSO_N", hot="VAZIO", verb="EXAMINAR", set=["LK_SUMIU"],
     notes=["N_SEMRASTRO", "N_VACUO"],
     text="{X} As quatro marcas fundas das patas do LK, onde ele estava "
          "ontem. E mais nada.\f"
          "{X} Nenhum sulco de arraste. Nenhuma marca de saída. Nenhuma "
          "queimadura de motor no chão.\f"
          "{F} No vácuo não há vento nem chuva. Uma marca no regolito só "
          "some se alguma coisa a apagar.")
rule(room="FOSSO_N", hot="CHAO", verb="EXAMINAR", notes=["N_SEM_KENJI"],
     text="{X} As pegadas de vocês dois, de ontem. As de Esteban. E nenhuma "
          "outra. Kenji não andou por aqui. Pelo menos não com os pés.")
rule(room="FOSSO_N", hot="PROTUB", verb="EXAMINAR", req=["LK_SUMIU"], set=["PROTUB"],
     notes=["N_PROTUB"],
     text="{X} Bem no meio das marcas das patas, uma protuberância no chão, "
          "do tamanho de um carro.\f"
          "{X} Não é rocha. É lisa demais, fria demais: o termômetro do traje "
          "marca vinte graus abaixo do regolito em volta. Curva como uma "
          "casca.")
rule(room="FOSSO_N", hot="PROTUB", verb="EXAMINAR",
     text="{X} Um volume no chão, onde estava o LK.")
rule(room="FOSSO_N", hot="PROTUB", verb="USAR", item="KIT", req=["PROTUB"],
     forbid=["ABERTA"], set=["ABERTA"], notes=["N_ABERTA"],
     text="{X} O martelo de amostras bate e a casca soa oca, como metal "
          "grosso.\f"
          "{X} No terceiro golpe, uma fenda. A fenda se abre num círculo, "
          "devagar, como uma pálpebra.\f"
          "{X} Lá dentro, uma passagem desce em espiral.")
rule(room="FOSSO_N", hot="PROTUB", verb="USAR", item="KIT", req=["ABERTA"],
     text="Já está aberta.")
rule(room="FOSSO_N", hot="PROTUB", verb="USAR", item="KIT",
     text="Examine primeiro.")
rule(room="FOSSO_N", hot="PROTUB", verb="IR", req=["ABERTA"], go="PASSAGEM")
rule(room="FOSSO_N", hot="PROTUB", verb="IR",
     text="Não há por onde entrar.")
rule(room="FOSSO_N", hot="CAIXA", verb="EXAMINAR",
     text="{X} A caixa de equipamento de rádio que vocês trouxeram: cabos, "
          "baterias, um repetidor portátil.")
rule(room="FOSSO_N", hot="CAIXA", verb="PEGAR", forbid=["REPETIDOR"], set=["REPETIDOR"],
     text="{X} Você pega o repetidor portátil: uma caixa do tamanho de um "
          "livro, com antena dobrável e bateria para três dias.")
rule(room="FOSSO_N", hot="CAIXA", verb="PEGAR", text="Você já pegou o repetidor.")
rule(room="FOSSO_N", hot="SOMBRA", verb="EXAMINAR",
     text="{X} O fundo sob a beirada, onde ficava o LK. Vazio.")
rule(room="FOSSO_N", hot="CORDA", verb="EXAMINAR", text="A corda até a borda.")
rule(room="FOSSO_N", hot="CORDA", verb="IR",
     text="{X} Dana: - Ainda não. Eu quero saber para onde ele foi.")
radio_default("FOSSO_N", "{X} Ingrid, da base: - Estou trancada no rádio. O receptor "
              "não para de pulsar, Rafael. Mais forte desde que vocês saíram.")

# ---------------------------------------------------------------- A passagem
rule(room="PASSAGEM", verb="ENTRAR", forbid=["CHEGOU_PAS"], set=["CHEGOU_PAS"],
     text="{X} Você entra de joelhos pela abertura. Lá dentro dá para ficar "
          "de pé. A passagem desce, larga, em espiral.\f"
          "{X} Muito abaixo, uma claridade verde. Ela não fere os olhos.")
rule(room="PASSAGEM", hot="PAREDES", verb="EXAMINAR", notes=["N_TUBOS", "N_NERVURA"],
     text="{F} Os tubos de lava, cavernas deixadas por rios de lava antigos, "
          "têm paredes de basalto.\f"
          "{X} Estas paredes são lisas, com nervuras regulares, como "
          "costelas. Ao toque da luva, cedem um pouco. E voltam.")
rule(room="PASSAGEM", hot="DESCIDA", verb="EXAMINAR", set=["MARCAS"], notes=["N_POLEGAR"],
     text="{X} A poeira fina do chão guarda marcas. Botas, de vários "
          "tamanhos, todas descendo. Nenhuma subindo.\f"
          "{X} E outras marcas, por cima: mãos de dedos compridos, finos, "
          "apoiadas no chão. Você conta. Dois polegares.")
rule(room="PASSAGEM", hot="LUZ", verb="EXAMINAR", set=["SINAL_FORTE"],
     notes=["N_SINAL_FORTE", "N_TRAJE5"],
     text="{X} A claridade verde pulsa. Trinta segundos. Pulso. Trinta "
          "segundos.\f"
          "{X} O rádio do seu traje entra sozinho na frequência de emergência. "
          "O sinal aqui é forte, e tem identificação: traje 5, câmera do "
          "capacete.\f"
          "{X} O traje de Carlos Disch, que saiu da base há oito dias. "
          "Transmitindo lá de baixo.")
rule(room="PASSAGEM", hot="OBJETO", verb="EXAMINAR", notes=["N_RELOGIO"],
     text="{X} Um relógio de pulso, na poeira. O relógio de Kenji, com a "
          "pulseira fechada, como se o pulso tivesse saído de dentro.\f"
          "{X} Parado às 03h12.")
rule(room="PASSAGEM", hot="OBJETO", verb="PEGAR",
     text="{X} Você deixa o relógio onde está. Dana registra a posição.")
rule(room="PASSAGEM", hot="RADIO", verb="CONVERSAR", req=["MARCAS", "SINAL_FORTE"],
     forbid=["PROIBIDO"], set=["PROIBIDO"],
     text="{X} Dana: - Ninguém desce. Nem eu, nem você. Não sem cabo, não "
          "sem saber o que é isso.\f"
          "{X} - Se Carlos está transmitindo, você é o homem do rádio. Faça "
          "a imagem chegar até nós. Daqui de cima.")
rule(room="PASSAGEM", hot="RADIO", verb="CONVERSAR", req=["PROIBIDO"],
     text="{X} Dana: - O repetidor, Rafael. E vamos embora daqui.")
radio_default("PASSAGEM", "{X} Dana, na abertura: - Não dê mais nenhum passo para "
              "baixo. Olhe daí.")
rule(room="PASSAGEM", hot="DESCIDA", verb="IR",
     text="{X} Dana: - Eu disse ninguém.")
rule(room="PASSAGEM", hot="DESCIDA", verb="USAR", item="REPETIDOR", req=["PROIBIDO"],
     forbid=["CAP5"], set=["CAP5"],
     text="{X} Você firma o repetidor na parede, logo abaixo da curva, com "
          "a antena voltada para baixo. Liga.\f"
          "{X} No seu capacete, o chiado vira um tom limpo. 1200 hertz, "
          "pulso de sincronismo. Depois, o tom que sobe e desce. Uma linha. "
          "Outra.\f"
          "{X} Dana puxa você pelo braço. - Na base. Agora. A imagem pode "
          "esperar até lá.\f"
          "Mapa atualizado.")
rule(room="PASSAGEM", hot="DESCIDA", verb="USAR", item="REPETIDOR",
     text="{X} Dana: - Espere. Primeiro me diga o que você está vendo.")
rule(room="PASSAGEM", hot="SUBIR", verb="IR", go="FOSSO_N")
rule(room="PASSAGEM", hot="SUBIR", verb="EXAMINAR",
     text="{X} A abertura circular, lá em cima. A borda dela se mexe de "
          "leve, como quem respira.")

rule(room="INV", hot="REPETIDOR", verb="EXAMINAR",
     text="{X} Repetidor portátil de rádio. Capta um sinal fraco e o "
          "retransmite mais forte. Para instalar: USAR, repetidor.")
rule(room="INV", hot="REPETIDOR", verb="USAR", special="SELECT")
