# -*- coding: utf-8 -*-
"""Roteiro técnico do Capítulo 3 — Vozes no ruído (31 de agosto a 3 de setembro de 1966).

Atafona, o radioamador e a oficina à noite. Aqui o conto começa a entrar:
as fitas com as vozes (ficção, {X}) aparecem ao lado dos fatos de Atafona ({F}).
Fontes dos fatos: PMIG96; O Cruzeiro, 4/5/1968 (explosão de Atafona, casas danificadas,
versão de um disco caído na praia).
"""

FLAGS += ["CHEGOU_ATA", "PRAIA", "NELSON", "CHEGOU_RAD", "ANTENA", "MOURA",
          "CHEGOU_ON", "CODIGOS", "FITAS", "VOZES", "ENVELOPE"]

ROOMS["ATAFONA"] = {
    "name": "Atafona - praia do farol",
    "scene": "praia_atafona",
    "date": "31/08/66",
    "hotspots": [
        ("FAROL",  "o farol", 190, 14, 30, 90),
        ("LUGAR",  "lugar da explosão", 70, 100, 70, 20),
        ("MAR",    "o mar", 0, 56, 180, 36),
        ("CASAS",  "casas de veraneio", 0, 40, 70, 50),
        ("NELSON", "Nelson, o antenista", 226, 60, 30, 50),
    ],
}
ROOMS["RADIO"] = {
    "name": "Casa do radioamador",
    "scene": "casa_radio",
    "date": "31/08/66",
    "hotspots": [
        ("ANTENA", "antena no quintal", 150, 8, 60, 90),
        ("MESA",   "mesa do transmissor", 20, 76, 70, 26),
        ("BRAS",   "Brás, o radioamador", 96, 50, 30, 60),
        ("JIPE",   "jipe do Exército", 196, 74, 60, 40),
    ],
}
ROOMS["OFICINA_N"] = {
    "name": "Campos - oficina, à noite",
    "scene": "oficina_noite",
    "date": "02/09/66",
    "hotspots": [
        ("OSMAR",    "Osmar", 168, 60, 18, 54),
        ("GAVETA",   "gaveta da bancada", 110, 92, 46, 10),
        ("GRAVADOR", "gravador de rolo", 60, 52, 40, 34),
        ("CAIXA",    "caixa de válvulas", 120, 70, 36, 18),
        ("JANELA",   "janela", 4, 30, 30, 84),
    ],
}

DOCS["DOC_ATAFONA"] = ("FICHA 6 - ATAFONA, MAIO DE 1966",
    "{F} 12 de maio de 1966, por volta das 21h: uma explosão com bola de "
    "fogo na praia de Atafona, em São João da Barra. Foi ouvida a 10 km.\n"
    "{F} Houve pânico numa sessão de cinema. Várias casas ficaram "
    "ligeiramente danificadas.\n"
    "{F} Na areia ficou uma marca de cerca de 35 x 25 cm, com cheiro de "
    "enxofre.\n"
    "{F} Segundo a imprensa, Miguel, Manoel e dois companheiros, um deles o "
    "antenista, provocaram o fenômeno.\n"
    "{F} Pouco antes, a Marinha captou transmissões sem registro entre os "
    "prefixos CKJ21, CKJ22 e CKJ23.\n"
    "{D} Surgiu a versão de que um disco voador teria caído na praia.\n"
    "Fonte: PMIG96; O Cruzeiro, 4/5/1968.\n"
    "Ficha montada para o jogo a partir das fontes.")

NOTES.update({
    "N_EXPLOSAO": "{F} 12/5, 21h: explosão em Atafona, ouvida a 10 km.",
    "N_CASAS":    "{F} Casas danificadas; marca na areia com cheiro de enxofre.",
    "N_PURPURA":  "{F} O antenista viu uma luz vermelho-púrpura descer no mar.",
    "N_CKJ":      "{F} Marinha captou transmissões CKJ21-23 sem registro.",
    "N_ANTENA":   "{F} 31/8: polícia acha a antena; transmissor já vendido.",
    "N_ESPIAO":   "{X} O Exército suspeita de rádio clandestino.",
    "N_VALVULAS": "{F} EY88, ECL82, 12AU7: válvulas de televisão.",
    "N_GERADOR":  "{X} Osmar: as válvulas eram de um Gerador de Pulsos.",
    "N_FITAS":    "{X} Fundo falso: fitas, um fio de 3 m e um diodo.",
    "N_VOZES":    "{X} Nas fitas, vozes num idioma parecido com alemão.",
    "N_ALEMAO":   "{X} Um piloto que fala alemão disse que não é alemão.",
    "N_ENVELOPE": "{X} Envelope estrangeiro para o Prof. Ernesto Vidal.",
})

# ---------------------------------------------------------------- Atafona
rule(room="ATAFONA", verb="ENTRAR", forbid=["CHEGOU_ATA"], set=["CHEGOU_ATA"],
     text="CAPÍTULO 3 - VOZES NO RUÍDO\f"
          "{X} ...Ouço o mar de Atafona como se fosse ontem, e é maio. O "
          "rapaz chegou à praia. Ele ainda acha que procura um crime.\f"
          "{F} Atafona, São João da Barra, perto de Campos. Na sexta-feira, "
          "26, um segundo parecer médico confirmou: causa da morte "
          "desconhecida.\f"
          "{X} Osmar falou em maio. Em maio, esta praia virou notícia.")
rule(room="ATAFONA", hot="LUGAR", verb="EXAMINAR", set=["PRAIA"],
     notes=["N_EXPLOSAO", "N_CASAS"], doc="DOC_ATAFONA",
     text="{F} Aqui, em 12 de maio, por volta das nove da noite, uma explosão "
          "com bola de fogo foi ouvida a dez quilômetros.\f"
          "{R} Três meses de maré apagaram a marca. Você monta a ficha com o "
          "que os jornais registraram.")
rule(room="ATAFONA", hot="FAROL", verb="EXAMINAR",
     text="{R} O farol de Atafona, de frente para a foz do Paraíba do Sul. O "
          "mar já engoliu parte da praia.")
rule(room="ATAFONA", hot="MAR", verb="EXAMINAR",
     text="{R} O mar está calmo. Daqui, de noite, uma luz sobre a água se "
          "veria de longe.")
rule(room="ATAFONA", hot="CASAS", verb="EXAMINAR",
     text="{F} Algumas casas daqui tiveram vidros quebrados na noite da "
          "explosão.")
rule(room="ATAFONA", hot="NELSON", verb="EXAMINAR",
     text="{X} Nelson Rangel, antenista. Trabalhava com Miguel e Manoel. Papel "
          "real, nome fictício.")
rule(room="ATAFONA", hot="NELSON", verb="CONVERSAR", req=["NELSON"],
     text="{X} Nelson: - O rádio era do Brás. Pergunte a ele.")
rule(room="ATAFONA", hot="NELSON", verb="CONVERSAR", req=["PRAIA"], set=["NELSON"],
     notes=["N_PURPURA"],
     text="{X} Nelson olha o mar antes de responder.\f"
          "{F} Ele estava na praia naquela noite. Viu uma grande luz "
          "vermelho-púrpura descer em direção ao mar. Depois veio a "
          "explosão.\f"
          "{X} Nelson: - Eles falavam com alguém pelo rádio. Quem tinha o "
          "transmissor era o Brás, o radioamador.\f"
          "Mapa atualizado.")
rule(room="ATAFONA", hot="NELSON", verb="CONVERSAR",
     text="{X} Nelson: - Jornalista? Veja primeiro o lugar. Depois a gente "
          "conversa.")

# ---------------------------------------------------------------- Casa do radioamador
rule(room="RADIO", verb="ENTRAR", forbid=["CHEGOU_RAD"], set=["CHEGOU_RAD"],
     notes=["N_ANTENA"],
     text="{F} Quarta-feira, 31 de agosto. A polícia chega à casa do "
          "radioamador e encontra a antena. O transmissor já tinha sido "
          "vendido.\f"
          "{R} Um jipe do Exército está parado na frente.")
rule(room="RADIO", hot="ANTENA", verb="EXAMINAR",
     text="{R} Um mastro alto com uma antena de fio esticada até o telhado.")
rule(room="RADIO", hot="MESA", verb="EXAMINAR",
     text="{R} Uma mesa vazia. No pó, a marca retangular de um aparelho "
          "grande.")
rule(room="RADIO", hot="BRAS", verb="EXAMINAR",
     text="{X} Brás Monteiro, radioamador sem licença. Papel real, nome "
          "fictício.")
rule(room="RADIO", hot="BRAS", verb="CONVERSAR", req=["ANTENA"],
     text="{X} Brás: - Vendi o rádio, já disse. Não quero mais saber disso.")
rule(room="RADIO", hot="BRAS", verb="CONVERSAR", req=["NELSON"], set=["ANTENA"],
     notes=["N_CKJ"],
     text="{X} Brás: - O Miguel me procurou. Queria transmitir à noite, em "
          "horários marcados. Eu deixava.\f"
          "{F} Antes da explosão, a Marinha captou transmissões sem registro "
          "entre os prefixos CKJ21, CKJ22 e CKJ23.\f"
          "{X} Brás: - Ele dizia que alguém respondia. Eu nunca ouvi nada.\f"
          "{X} - A oficina dele tem mais coisa que a polícia não viu. O Osmar "
          "tem a chave.\f"
          "Mapa atualizado.")
rule(room="RADIO", hot="JIPE", verb="EXAMINAR",
     text="{X} O Capitão Moura, do serviço de informações do Exército, "
          "acompanha a busca. Papel real, nome fictício.")
rule(room="RADIO", hot="JIPE", verb="CONVERSAR", req=["MOURA"],
     text="{X} Capitão Moura: - Circulando, rapaz.")
rule(room="RADIO", hot="JIPE", verb="CONVERSAR", set=["MOURA"], notes=["N_ESPIAO"],
     text="{X} Capitão Moura: - Rádio clandestino no litoral, transmissão "
          "para fora, mensagem que ninguém entende. Isso é assunto de "
          "segurança nacional.\f"
          "{D} A imprensa vai levantar hipóteses de espionagem e de "
          "contrabando. Nenhuma se confirma.")
rule(room="RADIO", hot="JIPE", verb="USAR", item="CAMERA",
     text="{X} O capitão manda você guardar a câmera.")

# ---------------------------------------------------------------- Oficina, à noite
rule(room="OFICINA_N", verb="ENTRAR", forbid=["CHEGOU_ON"], set=["CHEGOU_ON"],
     text="{X} Sexta-feira, depois das dez da noite. Osmar abre a oficina e "
          "fecha a janela.\f"
          "{X} Osmar: - Durante o dia, não. Miguel dizia que de noite o "
          "ruído é outro.")
rule(room="OFICINA_N", hot="OSMAR", verb="EXAMINAR",
     text="{X} Osmar, nervoso, fuma perto da porta.")
rule(room="OFICINA_N", hot="OSMAR", verb="CONVERSAR", req=["CODIGOS"],
     text="{X} Osmar: - A gaveta. Embaixo do fundo.")
rule(room="OFICINA_N", hot="OSMAR", verb="CONVERSAR", req=["BILHETE"], set=["CODIGOS"],
     notes=["N_VALVULAS", "N_GERADOR"],
     text="Você mostra os códigos copiados do bilhete: EY88, ECL82, 12AU7.\f"
          "{F} São válvulas de televisão, comuns em oficina.\f"
          "{X} Osmar: - Eram do aparelho deles. O Gerador de Pulsos. Levaram "
          "para Niterói, numa caixa de metal.\f"
          "{X} - Se quer ouvir o que eles ouviam, a gaveta da bancada tem "
          "fundo falso.")
rule(room="OFICINA_N", hot="OSMAR", verb="CONVERSAR",
     text="{X} Osmar: - O que o senhor quer saber, exatamente?")
rule(room="OFICINA_N", hot="GAVETA", verb="EXAMINAR", req=["FITAS"],
     text="A gaveta vazia, com o fundo falso aberto.")
rule(room="OFICINA_N", hot="GAVETA", verb="EXAMINAR", req=["CODIGOS"], set=["FITAS"],
     notes=["N_FITAS"],
     text="{X} Sob o fundo falso: três rolos de fita, um fio enrolado de uns "
          "três metros e um diodo de silício preso com fita isolante.\f"
          "{X} Osmar: - Leve o gravador portátil do Miguel. Era assim que "
          "ele gravava: só o fio, o diodo e o ruído.")
rule(room="OFICINA_N", hot="GAVETA", verb="EXAMINAR",
     text="Ferramentas e parafusos. Nada mais.")
rule(room="OFICINA_N", hot="GRAVADOR", verb="EXAMINAR",
     text="{R} Um gravador de rolo grande, de mesa.")
rule(room="OFICINA_N", hot="GRAVADOR", verb="USAR", item="ROLOS", req=["VOZES"],
     text="{X} Chiado. As mesmas vozes. Você desliga.")
rule(room="OFICINA_N", hot="GRAVADOR", verb="USAR", item="ROLOS", set=["VOZES"],
     notes=["N_VOZES", "N_ALEMAO"],
     text="Você põe um rolo no gravador e baixa o volume.\f"
          "{X} Chiado, por muito tempo. Depois, vozes de homem, nítidas, às "
          "vezes uma sobre a outra. Repetem trechos, num tom de aula.\f"
          "{X} A língua lembra alemão, mas não é.\f"
          "{X} Osmar: - O Comandante Bastos, que pilota avião e fala alemão, "
          "ouviu e disse que não era alemão. O professor Vidal mandou as fitas "
          "para fora.")
rule(room="INV", hot="ROLOS", verb="EXAMINAR",
     text="{R} Três rolos de fita magnética, sem etiqueta. Para o gravador de mesa da oficina.")
rule(room="OFICINA_N", hot="CAIXA", verb="EXAMINAR", req=["VOZES"], set=["ENVELOPE"],
     notes=["N_ENVELOPE"],
     text="{X} Na caixa dos rolos, um envelope aberto, com selo estrangeiro. "
          "Destinatário: Prof. Ernesto Vidal, Campos. Vazio.\f"
          "{X} Osmar: - O professor sabe o resto. Eu só ajudava a ligar os "
          "fios.\f"
          "Mapa atualizado.")
rule(room="OFICINA_N", hot="CAIXA", verb="EXAMINAR",
     text="{R} Válvulas de reposição em caixinhas. EY88, ECL82, 12AU7.")
rule(room="OFICINA_N", hot="JANELA", verb="EXAMINAR",
     text="{R} Lá fora, Campos dorme.")

# ---------------------------------------------------------------- inventário
rule(room="INV", hot="GRAVADOR", verb="EXAMINAR",
     text="{X} O gravador portátil de Miguel, com o fio de três metros e o "
          "diodo de silício no lugar do microfone.")
