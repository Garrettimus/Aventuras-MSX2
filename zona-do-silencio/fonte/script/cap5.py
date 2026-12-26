# -*- coding: utf-8 -*-
"""Capítulo 5 - LINHA POR LINHA (15 a 16/03/2043). Executado dentro de cap1.py.
As imagens da câmera de Carlos chegam pelo repetidor, em varredura lenta.
A coisa visita a base. A quarta imagem chega quando o Orfeu está pronto para
partir: olhar até o fim ou decolar. Dois finais."""

NOTES.update({
    "N_DECOD":  "{X} Receptor em modo de varredura lenta, como os radioamadores.",
    "N_IMG1":   "{X} Imagem 1: o túnel em espiral, descendo. Hora: 03h12.",
    "N_IMG2":   "{X} Imagem 2: uma câmara enorme, com formas pálidas no chão.",
    "N_VISITA": "{X} A coisa esteve no rádio. Apontou para o monitor.",
    "N_IMG3":   "{X} Imagem 3: algo pálido e disforme vem em direção à câmera.",
    "N_PARTIDA": "{X} Dana: o Orfeu decola na próxima janela. Sem Kenji.",
})

ROOMS.update({
    "LAB5": {
        "name": "Rádio - última noite",
        "scene": "lab_n", "date": "15/03/43",
        "hotspots": [
            ("MONITOR",  "monitor do receptor", 100, 60, 48, 36),
            ("RECEPTOR", "receptor do telescópio", 158, 26, 54, 74),
            ("CONSOLE",  "console de comunicação", 16, 58, 76, 40),
            ("VIGIA",    "vigia", 218, 18, 34, 34),
            ("PORTA",    "eclusa, para o Orfeu", 222, 62, 32, 50),
            RADIO,
        ],
    },
    "ORFEU": {
        "name": "Orfeu - cabine",
        "scene": "orfeu", "date": "16/03/43",
        "hotspots": [
            ("MONITOR", "monitor auxiliar", 150, 40, 56, 40),
            ("VIGIA",   "janelas da cabine", 30, 14, 110, 44),
            ("PAINEL",  "painel de voo", 20, 70, 120, 34),
            ("TERRA",   "decolar para casa", 0, 104, 60, 20),
            RADIO,
        ],
    },
})

EPILOGO = (
    "{F} Oficialmente, nenhum LK saiu da órbita da Terra. O programa "
    "lunar tripulado soviético foi cancelado em 1976 e só admitido em "
    "1989.\f"
    "{F} A cratera Dédalo continua sendo lembrada como o lugar mais "
    "silencioso que temos para ouvir o céu.\f"
    "{F} Mais de 200 fossos já foram fotografados na Lua. Sob pelo menos "
    "um deles há uma caverna.\f"
    "{X} A Base Dédalo foi evacuada. Ninguém voltou ao fosso K7.\f")

# ---------------------------------------------------------------- Rádio, última noite
rule(room="LAB5", verb="ENTRAR", forbid=["CHEGOU_RD5"], set=["CHEGOU_RD5"],
     text="CAPÍTULO 5 - LINHA POR LINHA\f"
          "{X} Ingrid destranca a porta do rádio quando reconhece a voz de "
          "vocês. Está pálida.\f"
          "{X} - Desde as duas da tarde o receptor faz esse som. Um apito "
          "grave. Depois o tom que sobe e desce. Sem parar.\f"
          "{X} Dana: - O Orfeu decola na próxima janela. Rafael, você tem até "
          "lá.")
rule(room="LAB5", hot="RECEPTOR", verb="EXAMINAR",
     text="{X} O sinal entra limpo pelo repetidor do fosso. Cada imagem "
          "leva minutos. Falta o receptor saber o que fazer com ele.")
rule(room="LAB5", hot="RECEPTOR", verb="USAR", item="CADERNO", req=["FICHA_SSTV"],
     forbid=["DECOD"], set=["DECOD"], notes=["N_DECOD"],
     text="{X} No tablet, você escreve um decodificador simples: sincronismo "
          "em 1200 hertz, preto em 1500, branco em 2300. O mesmo esquema que "
          "os radioamadores usam.\f"
          "{X} O monitor do receptor pisca. Uma linha cinza aparece no alto. "
          "Depois outra.")
rule(room="LAB5", hot="RECEPTOR", verb="USAR", item="CADERNO", req=["DECOD"],
     text="O decodificador já está rodando.")
rule(room="LAB5", hot="RECEPTOR", verb="USAR", item="CADERNO",
     text="Você ainda não sabe como esse sinal é montado. Analise-o primeiro: "
          "CONSULTAR o receptor.")
rule(room="LAB5", hot="RECEPTOR", verb="CONSULTAR", doc="DOC_SSTV", set=["FICHA_SSTV"])

rule(room="LAB5", hot="MONITOR", verb="EXAMINAR", req=["DECOD"], forbid=["IMG1"],
     set=["IMG1"], notes=["N_IMG1"], image="sstv1",
     text="{X} A primeira imagem completa. Um túnel em espiral, descendo, "
          "de paredes com nervuras. No canto, a marca da câmera: traje 5. "
          "03h12.\f"
          "{X} Ingrid: - É a mesma passagem. Ele desceu.")
rule(room="LAB5", hot="MONITOR", verb="EXAMINAR", req=["IMG1"], forbid=["IMG2"],
     set=["IMG2"], notes=["N_IMG2"], image="sstv2",
     text="{X} A segunda. Uma câmara enorme, sem fundo visível. No chão, "
          "formas pálidas, amontoadas, que a resolução não deixa separar.\f"
          "{X} Você se pega mordendo o lábio. Cada linha demora uma "
          "eternidade. E você não consegue parar de esperar a próxima.")
rule(room="LAB5", hot="MONITOR", verb="EXAMINAR", req=["IMG2"], forbid=["VISITA"],
     set=["VISITA"], notes=["N_VISITA"], image="lab_verde",
     text="{X} Antes da terceira imagem, o cheiro. Doce, podre.\f"
          "{X} Um clarão verde, que não fere os olhos, passeia pelo rádio, "
          "canto por canto, como se estudasse o lugar.\f"
          "{X} Na porta, uma coisa de mais de dois metros, de membros "
          "compridos e finos. Ingrid não respira. Dana não se mexe.\f"
          "{X} Ela ergue um dedo longo, que pulsa. E aponta. Não para vocês: "
          "para o monitor.\f"
          "{X} Depois some dentro da própria luz.")
rule(room="LAB5", hot="MONITOR", verb="EXAMINAR", req=["VISITA"], forbid=["IMG3"],
     set=["IMG3"], notes=["N_IMG3"], image="sstv3",
     text="{X} A terceira imagem. A câmera está mais perto do chão da "
          "câmara.\f"
          "{X} Um amontoado de coisas disformes e pálidas sai de uma "
          "cavidade e vem na direção dela. Estruturas que não dá para "
          "distinguir. Um animal? Um defeito do equipamento?\f"
          "{X} Você sabe que não é defeito.")
rule(room="LAB5", hot="MONITOR", verb="EXAMINAR", req=["IMG3"],
     text="{X} A quarta imagem começou a chegar. Uma linha a cada poucos "
          "segundos.")
rule(room="LAB5", hot="MONITOR", verb="EXAMINAR",
     text="{X} Só chiado na tela. O receptor não sabe montar o sinal.")
rule(room="LAB5", hot="RADIO", verb="CONVERSAR", req=["IMG3"], forbid=["PARTIDA"],
     set=["PARTIDA"], notes=["N_PARTIDA"],
     text="{X} Dana: - Chega. O Orfeu decola daqui a quarenta minutos, com "
          "três a bordo.\f"
          "{X} Ingrid: - E o Kenji? E os outros?\f"
          "{X} Dana: - Eu vou contar isso a Houston pelo resto da minha vida. "
          "Mas vou contar viva.\f"
          "{X} Você liga o receptor ao monitor auxiliar do Orfeu. Por quê? "
          "Não sabe responder.\f"
          "Mapa atualizado.")
rule(room="LAB5", hot="RADIO", verb="CONVERSAR", req=["PARTIDA"],
     text="{X} Dana: - Orfeu. Agora.")
radio_default("LAB5", "{X} Ingrid: - Ele está mandando isso para a gente, Rafael. "
              "Carlos. Ou o que quer que esteja com a câmera dele.")
rule(room="LAB5", hot="CONSOLE", verb="CONVERSAR",
     text="{X} - Houston, Dédalo.\f"
          "{X} - Dédalo, confirme as coordenadas do fosso.")
rule(room="LAB5", hot="CONSOLE", verb="EXAMINAR",
     text="{X} O enlace está ativo. Do outro lado, a mesma frase, de tempos "
          "em tempos.")
rule(room="LAB5", hot="VIGIA", verb="EXAMINAR",
     text="{X} Lá fora, nada. Escuridão. As luzes do Orfeu, a seiscentos "
          "metros.")
rule(room="LAB5", hot="PORTA", verb="IR", req=["PARTIDA"], go="ORFEU")
rule(room="LAB5", hot="PORTA", verb="IR",
     text="{X} Dana: - Ainda não. Quero saber o que estamos deixando para "
          "trás.")
rule(room="LAB5", hot="PORTA", verb="EXAMINAR", text="A eclusa. Depois dela, o caminho até o Orfeu.")

# ---------------------------------------------------------------- Orfeu: os finais
rule(room="ORFEU", verb="ENTRAR", forbid=["CHEGOU_ORF"], set=["CHEGOU_ORF"],
     text="{X} A cabine do Orfeu. Dana nos controles, Ingrid presa ao "
          "assento. Faltam quatro minutos para a janela de decolagem.\f"
          "{X} No monitor auxiliar, a quarta imagem começa a chegar. Linha "
          "por linha. De cima para baixo. Da esquerda para a direita.")
rule(room="ORFEU", hot="VIGIA", verb="EXAMINAR",
     text="{X} As luzes da Base Dédalo, acesas, para ninguém. Sobre a borda "
          "da cratera, a noroeste, um brilho verde começa a pulsar.")
rule(room="ORFEU", hot="PAINEL", verb="EXAMINAR",
     text="{X} Tudo verde no painel. Dana só espera a sua palavra. Para "
          "decolar: IR, decolar para casa.")
radio_default("ORFEU", "{X} Dana: - Rafael. Desligue esse monitor e diga que "
              "podemos ir.")
rule(room="ORFEU", hot="MONITOR", verb="EXAMINAR", forbid=["HESITOU"], set=["HESITOU"],
     text="{X} A quarta imagem está num terço. Uma estrutura arroxeada, em "
          "anéis. Uma coisa longa, como uma tromba, e nela... olhos?\f"
          "{X} Você sente que também está sendo examinado. Uma euforia, um "
          "calafrio. A vontade de ver tudo é irresistível.\f"
          "Para continuar olhando: EXAMINAR o monitor de novo. Para partir: "
          "IR, decolar para casa.")
rule(room="ORFEU", hot="MONITOR", verb="EXAMINAR", req=["HESITOU"], special="FIMJOGO",
     image="sstv4",
     text="{X} Você olha até o fim.\f"
          "{X} Anéis arroxeados empilhados, como um tonel. Três trombas, e "
          "nelas olhos rosados, espalhados ao acaso. Nas pontas, no lugar de "
          "mãos, flores carnudas, como a raflésia.\f"
          "{X} No alto, sobre um pescoço curvo, um triângulo de um amarelo "
          "desbotado, com uma fenda vertical no lugar da boca. E, atrás, "
          "asas membranosas, como as de um morcego.\f"
          "{X} A imagem não foi feita para ser vista. Foi feita para ver.\f"
          "{X} Dana grita o seu nome. Você não se lembra da decolagem.\f"
          + EPILOGO +
          "{X} ...Escrevo isto linha por linha. Às vezes, à noite, o tom de "
          "1200 hertz volta. E eu sei que lá embaixo eles também esperam a "
          "próxima linha.\f"
          "{X} Mas, por Deus... O HORROR!")
rule(room="ORFEU", hot="TERRA", verb="EXAMINAR",
     text="Decolar. Deixar Kenji, os colonos e a imagem para trás.")
rule(room="ORFEU", hot="TERRA", verb="IR", special="FIMJOGO", image="sstv_fim",
     text="{X} Você desliga o monitor. - Podemos ir.\f"
          "{X} O Orfeu se ergue sobre Dédalo. Lá embaixo, as luzes da base "
          "encolhem até virar um ponto. O brilho verde se apaga.\f"
          "{X} Três dias depois, a caminho de casa, o rádio auxiliar acorda "
          "sozinho. Um apito de 1200 hertz. Depois, o tom que sobe e desce. "
          "Uma linha. Outra.\f"
          + EPILOGO +
          "{X} ...Desliguei o receptor. Ainda assim, toda noite, eu ouço o "
          "tom. E a imagem continua chegando, linha por linha, em algum "
          "lugar.")
