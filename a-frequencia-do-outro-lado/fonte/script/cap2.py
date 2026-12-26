# -*- coding: utf-8 -*-
"""Roteiro técnico do Capítulo 2 — O último dia (26 a 29 de agosto de 1966).

Executado dentro do namespace de cap1.py (usa rule, FLAGS, ROOMS, DOCS, NOTES).
Álvaro refaz o 17 de agosto: Campos (rodoviária, oficina, casa de Manoel) e a tarde
em Niterói (rodoviária, Bar São Jorge, Casa Brasília, Fluscop, Rua Andrade Pinto).
O caminho em Niterói é refeito de trás para a frente, a partir do vale do casco.

Fatos: reconstrução PMIG96 a partir de jornais de 1966. Familiares, comerciantes e
amigos têm papéis reais e nomes fictícios. Pontes entre locais marcadas como {X}.
"""

FLAGS += ["CHEGOU_RC", "PASSAGEM", "CHEGOU_OF", "OSMAR1", "LIVRO", "BANCADA",
          "CHEGOU_MAN", "IRACEMA", "BALDE", "VIZINHO", "VIAGEM", "CHEGOU_RN",
          "VALE", "CHEGOU_BAR", "BAR_OK", "CHEGOU_CB", "CAPAS_OK", "CHEGOU_FL",
          "FLUSCOP_OK", "CHEGOU_AND", "TRILHA2", "ATAFONA"]

ROOMS["ROD_CAMPOS"] = {
    "name": "Campos - rodoviária",
    "scene": "rod_campos",
    "date": "26/08/66",
    "hotspots": [
        ("GUICHE",  "guichê da Santo Antônio", 150, 50, 60, 40),
        ("ONIBUS",  "ônibus na plataforma", 10, 56, 110, 52),
        ("RELOGIO", "relógio", 214, 14, 24, 24),
        ("BANCOS",  "bancos de espera", 130, 96, 90, 18),
    ],
}
ROOMS["OFICINA"] = {
    "name": "Campos - oficina de Miguel",
    "scene": "oficina",
    "date": "26/08/66",
    "hotspots": [
        ("BANCADA", "bancada", 40, 74, 120, 26),
        ("TV",      "televisor aberto", 60, 50, 40, 26),
        ("ESTANTE", "estante de livros", 186, 20, 56, 76),
        ("OSMAR",   "amigo de Miguel", 168, 60, 18, 54),
        ("PORTA",   "porta da rua", 4, 30, 30, 84),
    ],
}
ROOMS["CASA_MANOEL"] = {
    "name": "Campos - casa de Manoel",
    "scene": "quintal",
    "date": "27/08/66",
    "hotspots": [
        ("IRACEMA", "esposa de Manoel", 60, 54, 22, 60),
        ("BALDE",   "balde no quintal", 150, 96, 24, 18),
        ("VIZINHO", "vizinho no muro", 214, 50, 26, 40),
        ("CASA",    "casa", 0, 20, 110, 74),
        ("TANQUE",  "tanque de lavar", 112, 76, 30, 22),
    ],
}
ROOMS["ROD_NIT"] = {
    "name": "Rodoviária de Niterói",
    "scene": "rod_niteroi",
    "date": "28/08/66",
    "hotspots": [
        ("PLATAF",  "plataforma de chegada", 10, 56, 110, 52),
        ("BANCA",   "banca de jornais", 150, 54, 60, 56),
        ("RELOGIO", "relógio", 214, 14, 24, 24),
        ("RUA",     "saída para a rua", 214, 60, 42, 54),
    ],
}
ROOMS["BAR"] = {
    "name": "Bar e Mercearia São Jorge",
    "scene": "bar",
    "date": "28/08/66",
    "hotspots": [
        ("ATENDENTE", "atendente", 120, 54, 22, 46),
        ("PRATELEIRA", "prateleira de garrafas", 20, 16, 216, 34),
        ("BALCAO",    "balcão", 30, 88, 196, 18),
        ("SANTO",     "imagem de São Jorge", 210, 54, 26, 30),
    ],
}
ROOMS["CASA_BRAS"] = {
    "name": "Casa Brasília - armarinho",
    "scene": "armarinho",
    "date": "28/08/66",
    "hotspots": [
        ("VENDEDORA", "vendedora", 132, 54, 22, 46),
        ("CAPAS",     "capas de chuva", 196, 20, 50, 70),
        ("TECIDOS",   "rolos de tecido", 10, 18, 110, 50),
        ("BALCAO",    "balcão", 30, 88, 196, 18),
    ],
}
ROOMS["FLUSCOP"] = {
    "name": "Fluscop - eletrônica",
    "scene": "fluscop",
    "date": "28/08/66",
    "hotspots": [
        ("DONO",     "dono da loja", 120, 54, 22, 46),
        ("VITRINE",  "vitrine de válvulas", 10, 20, 100, 40),
        ("ANUNCIO",  "anúncio na parede", 170, 18, 70, 34),
        ("BALCAO",   "balcão", 30, 88, 196, 18),
    ],
}
ROOMS["ANDRADE"] = {
    "name": "Vintém - Rua Andrade Pinto",
    "scene": "encosta_tarde",
    "date": "29/08/66",
    "hotspots": [
        ("TRILHA",  "trilha de terra", 120, 40, 50, 70),
        ("CASAS",   "casas de Santa Rosa", 0, 64, 56, 48),
        ("RELOGIO", "seu relógio", 196, 72, 18, 42),
    ],
}

DOCS["DOC_VIAGEM"] = ("FICHA 4 - A SAÍDA DE CAMPOS",
    "{F} Sexta, 12/8: um vizinho vê os dois martelando um cano de chumbo. "
    "Ouve que é para \"evitar o fim do mundo em 1968\".\n"
    "{F} Segunda, 15/8: primeira tentativa de viagem. Manoel passa mal na "
    "parada de Macaé e os dois voltam a Campos.\n"
    "{F} Terça, 16/8, à noite: Manoel diz à esposa que vai a São Paulo "
    "comprar um carro usado e peças.\n"
    "{F} Quarta, 17/8, 9h: um amigo leva os dois de carro à rodoviária. "
    "Passagens da Auto Viação Santo Antônio para Niterói, poltronas 25 e "
    "26.\n"
    "{F} Levaram mais de Cr$ 2 milhões, num saco plástico embrulhado em "
    "papel grosso, para o carro e as peças.\n"
    "{F} Na clareira havia menos de 10% disso.\n"
    "Fonte: reconstrução PMIG96; O Cruzeiro, 12/9/1966 e 4/5/1968.\n"
    "Ficha montada para o jogo a partir das fontes.")

DOCS["DOC_TARDE"] = ("FICHA 5 - A TARDE DE 17 DE AGOSTO",
    "{D} Chegada à rodoviária de Niterói, sob chuva: 14h segundo a polícia, "
    "14h30 segundo O Cruzeiro (1968).\n"
    "{D} Há cerca de 21 minutos sem explicação logo após a chegada.\n"
    "{F} Fluscop, Travessa Alberto Vítor, 13: pedem componentes Philips, "
    "que a loja não tem. Convidam o dono a ir com eles a São Paulo.\n"
    "{F} 14h45, Casa Brasília, Rua Coronel Gomes Machado, 69: duas capas "
    "de chuva, Cr$ 9.400 cada. Saem sem vesti-las.\n"
    "{F} 15h15, Bar e Mercearia São Jorge, Av. Marquês do Paraná, 172: "
    "uma garrafa de água Magnesiana. Pedem o vale do casco.\n"
    "{F} Por volta das 15h20: entram no mato pelo fim da Rua Andrade "
    "Pinto.\n"
    "{F} O bilhete marca 16:30 no local determinado.\n"
    "Fonte: reconstrução PMIG96 a partir de jornais de 1966.\n"
    "Ficha montada para o jogo a partir das fontes.")

NOTES.update({
    "N_PASSAGEM": "{F} 17/8, 9h, Campos-Niterói. Poltronas 25 e 26.",
    "N_LIVRO":    "{F} Livro de Miguel: A Vida no Planeta Marte.",
    "N_BANCADA":  "{R} Oficina de TV: válvulas, ferro de solda, esquemas.",
    "N_OSMAR":    "{X} Osmar, amigo espírita, aprendia eletrônica com Miguel.",
    "N_SAOPAULO": "{F} Às esposas disseram São Paulo: carro usado e peças.",
    "N_MACAE":    "{F} 15/8: 1a tentativa; Manoel passa mal em Macaé.",
    "N_BALDE":    "{F} Balde com restos de chumbo na casa de Manoel.",
    "N_MAOS":     "{X} As máscaras foram feitas em casa, de cano de chumbo.",
    "N_1968":     "{F} 12/8: martelavam chumbo \"para evitar o fim do mundo\".",
    "N_CHEGADA":  "{F} 17/8, 14h: chegam a Niterói, sob chuva.",
    "N_21MIN":    "{D} Cerca de 21 minutos sem explicação após a chegada.",
    "N_BAR":      "{F} 15h15, Bar São Jorge: água Magnesiana e vale do casco.",
    "N_PRESSA":   "{F} No bar, Miguel olhava o relógio, nervoso.",
    "N_CAPAS":    "{F} 14h45, Casa Brasília: 2 capas a Cr$ 9.400; não vestiram.",
    "N_PHILIPS":  "{F} Fluscop: queriam peças Philips. A loja não tinha.",
    "N_SIMPSON":  "{F} Dias antes, Manoel mostrou o anúncio do Simpson 480.",
    "N_SP":       "{F} Convidaram o dono da Fluscop para ir a São Paulo.",
    "N_1520":     "{F} Por volta de 15h20 entram no mato. 16:30 no local.",
    "N_ATAFONA":  "{X} Osmar: \"pergunte em Atafona, em maio\".",
})

# ---------------------------------------------------------------- Rodoviária de Campos
rule(room="ROD_CAMPOS", verb="ENTRAR", forbid=["CHEGOU_RC"], set=["CHEGOU_RC"],
     text="CAPÍTULO 2 - O ÚLTIMO DIA\f"
          "{F} Campos dos Goytacazes. Na quarta-feira, 24, Miguel e Manoel "
          "foram sepultados no Cemitério do Caju.\f"
          "{X} Otávio quer saber quem eram os dois e para onde disseram que "
          "iam. Álvaro começa por onde eles partiram.")
rule(room="ROD_CAMPOS", hot="GUICHE", verb="EXAMINAR",
     text="{R} O guichê da Auto Viação Santo Antônio, com a tabela de "
          "horários para Niterói.")
rule(room="ROD_CAMPOS", hot="GUICHE", verb="CONVERSAR", req=["PASSAGEM"],
     text="{X} Bilheteiro: - Já falei com a polícia e com o senhor. Mais "
          "nada.")
rule(room="ROD_CAMPOS", hot="GUICHE", verb="CONVERSAR", set=["PASSAGEM"],
     notes=["N_PASSAGEM"],
     text="{X} Bilheteiro: - A polícia já veio. Os dois compraram para "
          "Niterói, no ônibus das nove da quarta-feira.\f"
          "{F} Passagens da Auto Viação Santo Antônio, poltronas 25 e 26.\f"
          "Niterói, e não São Paulo. Mapa atualizado: a oficina de Miguel.")
rule(room="ROD_CAMPOS", hot="ONIBUS", verb="EXAMINAR",
     text="{R} Um ônibus da linha Campos-Niterói. São horas de estrada.")
rule(room="ROD_CAMPOS", hot="RELOGIO", verb="EXAMINAR",
     text="{R} O relógio da rodoviária. O ônibus deles saiu às nove.")
rule(room="ROD_CAMPOS", hot="BANCOS", verb="EXAMINAR",
     text="{R} Passageiros esperando, malas de papelão, um engraxate.")

# ---------------------------------------------------------------- Oficina de Miguel
rule(room="OFICINA", verb="ENTRAR", forbid=["CHEGOU_OF"], set=["CHEGOU_OF"],
     text="{R} Uma oficina pequena, com cheiro de solda e poeira. Televisores "
          "à espera de conserto que ninguém vai buscar.\f"
          "{X} Um homem arruma as coisas de Miguel, a pedido da família.")
rule(room="OFICINA", hot="BANCADA", verb="EXAMINAR", set=["BANCADA"], notes=["N_BANCADA"],
     text="{R} Válvulas, resistores, um ferro de solda e esquemas desenhados "
          "à mão. Trabalho de técnico de televisão.\f"
          "Nada de chumbo aqui.")
rule(room="OFICINA", hot="TV", verb="EXAMINAR",
     text="{R} Um televisor de válvulas com a tampa traseira aberta.")
rule(room="OFICINA", hot="ESTANTE", verb="EXAMINAR", set=["LIVRO"], notes=["N_LIVRO"],
     text="{R} Manuais de rádio e televisão, revistas técnicas.\f"
          "{F} Entre os livros de Miguel: \"A Vida no Planeta Marte\", de "
          "Hercílio Maes, um livro espírita.\f"
          "{D} A imprensa vai usar esse livro para falar em marcianos.")
rule(room="OFICINA", hot="OSMAR", verb="EXAMINAR",
     text="{X} Osmar Teixeira. Amigo dos dois e frequentador do mesmo "
          "centro espírita. Papel real, nome fictício.")
rule(room="OFICINA", hot="OSMAR", verb="CONVERSAR", req=["TRILHA2"], set=["ATAFONA"],
     notes=["N_ATAFONA"],
     text="Você conta o que apurou: Niterói, as capas, a água, as peças "
          "Philips, a trilha às três e vinte.\f"
          "{X} Osmar fica muito tempo calado.\f"
          "{X} Osmar: - Se o senhor quer entender, não pergunte o que eles "
          "foram fazer lá. Pergunte em Atafona. Em maio.\f"
          "{X} E não diz mais nada.\f"
          "Mapa atualizado.")
rule(room="OFICINA", hot="OSMAR", verb="CONVERSAR", req=["OSMAR1"],
     text="{X} Osmar: - Já disse. Eram bons homens. O resto não é para "
          "jornal.")
rule(room="OFICINA", hot="OSMAR", verb="CONVERSAR", set=["OSMAR1"], notes=["N_OSMAR"],
     text="{X} Osmar: - Miguel me ensinava eletrônica. Eu ia lá no centro "
          "com eles.\f"
          "{X} - O que faziam? Consertavam televisão, moço. Eram bons homens.\f"
          "Ele desvia os olhos quando você fala em chumbo.\f"
          "Mapa atualizado: a casa de Manoel.")
rule(room="OFICINA", hot="PORTA", verb="EXAMINAR",
     text="{R} A porta dá para uma rua calma de Campos.")

# ---------------------------------------------------------------- Casa de Manoel
rule(room="CASA_MANOEL", verb="ENTRAR", forbid=["CHEGOU_MAN"], set=["CHEGOU_MAN"],
     text="{R} Uma casa térrea com quintal. Roupa no varal e um silêncio "
          "pesado.")
rule(room="CASA_MANOEL", hot="IRACEMA", verb="EXAMINAR",
     text="{X} Dona Iracema, esposa de Manoel. Papel real, nome fictício.")
rule(room="CASA_MANOEL", hot="IRACEMA", verb="CONVERSAR", req=["IRACEMA"],
     text="{X} Dona Iracema: - Não sei mais nada, moço. Desculpe.")
rule(room="CASA_MANOEL", hot="IRACEMA", verb="CONVERSAR", req=["VIZINHO"],
     set=["IRACEMA", "VIAGEM"], notes=["N_SAOPAULO", "N_MACAE"], doc="DOC_VIAGEM",
     text="Álvaro se apresenta e pede licença. Ela aceita falar pouco.\f"
          "{F} Na terça à noite, Manoel disse a ela que ia a São Paulo "
          "comprar um carro usado e peças.\f"
          "{F} Dois dias antes, na segunda, eles já tinham tentado viajar. "
          "Manoel passou mal na parada de Macaé, e os dois voltaram.\f"
          "Você monta a ficha da semana com o que já sabe.\f"
          "Campos já disse o que podia. Mapa atualizado: Niterói.")
rule(room="CASA_MANOEL", hot="IRACEMA", verb="CONVERSAR", set=["IRACEMA"],
     notes=["N_SAOPAULO", "N_MACAE"], doc="DOC_VIAGEM",
     text="Álvaro se apresenta e pede licença. Ela aceita falar pouco.\f"
          "{F} Na terça à noite, Manoel disse a ela que ia a São Paulo "
          "comprar um carro usado e peças.\f"
          "{F} Dois dias antes, na segunda, eles já tinham tentado viajar. "
          "Manoel passou mal na parada de Macaé, e os dois voltaram.\f"
          "Você monta a ficha da semana com o que já sabe.")
rule(room="CASA_MANOEL", hot="BALDE", verb="EXAMINAR", req=["MASC"], set=["BALDE"],
     notes=["N_BALDE", "N_MAOS"],
     text="{F} Num balde no quintal, restos de chumbo.\f"
          "{X} Pedaços de cano aberto e martelado. É o mesmo metal fosco das "
          "placas que você viu na delegacia.\f"
          "As máscaras não foram compradas. Foram feitas aqui.")
rule(room="CASA_MANOEL", hot="BALDE", verb="EXAMINAR", set=["BALDE"], notes=["N_BALDE"],
     text="{F} Num balde no quintal, restos de chumbo. Pedaços de cano "
          "aberto e martelado.")
rule(room="CASA_MANOEL", hot="BALDE", verb="USAR", item="CAMERA",
     text="Você fotografa o balde com os restos de chumbo.")
rule(room="CASA_MANOEL", hot="BALDE", verb="PEGAR",
     text="Não é seu. E a polícia ainda vai querer ver.")
rule(room="CASA_MANOEL", hot="VIZINHO", verb="EXAMINAR",
     text="{X} Seu Ademar, o vizinho. Papel real, nome fictício.")
rule(room="CASA_MANOEL", hot="VIZINHO", verb="CONVERSAR", req=["VIZINHO"],
     text="{X} Seu Ademar: - Fim do mundo. Foi o que eles disseram.")
rule(room="CASA_MANOEL", hot="VIZINHO", verb="CONVERSAR", req=["BALDE", "IRACEMA"],
     set=["VIZINHO", "VIAGEM"], notes=["N_1968"],
     text="Você aponta o balde.\f"
          "{F} Na sexta, 12, o vizinho viu os dois martelando um cano de "
          "chumbo no quintal.\f"
          "{F} Perguntou o que era. Ouviu que era para \"evitar o fim do "
          "mundo em 1968\".\f"
          "{D} Uma brincadeira, uma desculpa, ou o que eles acreditavam? As "
          "fontes não dizem.\f"
          "Campos já disse o que podia. Mapa atualizado: Niterói.")
rule(room="CASA_MANOEL", hot="VIZINHO", verb="CONVERSAR", req=["BALDE"],
     set=["VIZINHO"], notes=["N_1968"],
     text="Você aponta o balde.\f"
          "{F} Na sexta, 12, o vizinho viu os dois martelando um cano de "
          "chumbo no quintal.\f"
          "{F} Perguntou o que era. Ouviu que era para \"evitar o fim do "
          "mundo em 1968\".\f"
          "{D} Uma brincadeira, uma desculpa, ou o que eles acreditavam? As "
          "fontes não dizem.")
rule(room="CASA_MANOEL", hot="VIZINHO", verb="CONVERSAR",
     text="{X} Seu Ademar: - Eu vi coisa, sim. Mas o senhor nem sabe o que "
          "perguntar.")
rule(room="CASA_MANOEL", hot="CASA", verb="EXAMINAR",
     text="{R} Uma casa simples de Campos, como tantas.")
rule(room="CASA_MANOEL", hot="TANQUE", verb="EXAMINAR",
     text="{R} Um tanque de cimento. Nada de chumbo por aqui.")

# ---------------------------------------------------------------- Rodoviária de Niterói
rule(room="ROD_NIT", verb="ENTRAR", forbid=["CHEGOU_RN"], set=["CHEGOU_RN"],
     notes=["N_CHEGADA", "N_21MIN"],
     text="{F} Foi aqui que eles desceram, às 14 horas de 17 de agosto, sob "
          "chuva.\f"
          "{D} Logo depois, há cerca de 21 minutos que ninguém explica.\f"
          "O único papel que liga os dois a um lugar de Niterói é o vale do "
          "casco.")
rule(room="ROD_NIT", hot="PLATAF", verb="EXAMINAR",
     text="{R} A plataforma onde param os ônibus de Campos.")
rule(room="ROD_NIT", hot="BANCA", verb="EXAMINAR",
     text="{R} A banca de jornais. O caso das máscaras está em todas as "
          "capas.")
rule(room="ROD_NIT", hot="BANCA", verb="CONVERSAR", req=["VALE"],
     text="{X} Jornaleiro: - É logo ali na Marquês do Paraná, moço.")
rule(room="ROD_NIT", hot="BANCA", verb="CONVERSAR", req=["FICHA_OBJ"], set=["VALE"],
     text="Você mostra ao jornaleiro a cópia do vale do casco.\f"
          "{R} O vale traz o carimbo do estabelecimento.\f"
          "{X} Jornaleiro: - Bar São Jorge? É na Marquês do Paraná, aqui "
          "pertinho.\f"
          "Mapa atualizado.")
rule(room="ROD_NIT", hot="BANCA", verb="CONVERSAR",
     text="{X} Jornaleiro: - Jornal, moço? O das máscaras está esgotando.")
rule(room="ROD_NIT", hot="RELOGIO", verb="EXAMINAR",
     text="{R} O relógio da rodoviária. Duas da tarde: foi a hora deles.")
rule(room="ROD_NIT", hot="RUA", verb="EXAMINAR",
     text="{R} A saída para o Centro de Niterói.")

# ---------------------------------------------------------------- Bar São Jorge
rule(room="BAR", verb="ENTRAR", forbid=["CHEGOU_BAR"], set=["CHEGOU_BAR"],
     text="{F} Bar e Mercearia São Jorge, Avenida Marquês do Paraná, 172.")
rule(room="BAR", hot="ATENDENTE", verb="EXAMINAR",
     text="{X} Dona Conceição, a atendente. Papel real, nome fictício.")
rule(room="BAR", hot="ATENDENTE", verb="CONVERSAR", req=["BAR_OK"],
     text="{X} Dona Conceição: - Já disse: o pacote era da Casa Brasília.")
rule(room="BAR", hot="ATENDENTE", verb="CONVERSAR", set=["BAR_OK"],
     notes=["N_BAR", "N_PRESSA"],
     text="{F} Eles passaram aqui às três e quinze, na quarta. Compraram uma "
          "garrafa de água Magnesiana e pediram o vale do casco.\f"
          "{F} Um deles olhava o relógio o tempo todo, nervoso.\f"
          "{X} Dona Conceição: - Traziam um pacote embrulhado em papel da "
          "Casa Brasília, debaixo do braço.\f"
          "Mapa atualizado.")
rule(room="BAR", hot="PRATELEIRA", verb="EXAMINAR",
     text="{R} Garrafas de água Magnesiana, cachaça e refrigerante.")
rule(room="BAR", hot="BALCAO", verb="EXAMINAR",
     text="{R} Um balcão de madeira com tampo de mármore.")
rule(room="BAR", hot="SANTO", verb="EXAMINAR",
     text="{R} Uma imagem de São Jorge, com uma vela acesa.")

# ---------------------------------------------------------------- Casa Brasília
rule(room="CASA_BRAS", verb="ENTRAR", forbid=["CHEGOU_CB"], set=["CHEGOU_CB"],
     text="{F} Casa Brasília, Rua Coronel Gomes Machado, 69.")
rule(room="CASA_BRAS", hot="VENDEDORA", verb="EXAMINAR",
     text="{X} Dona Ivone, a vendedora. Papel real, nome fictício.")
rule(room="CASA_BRAS", hot="VENDEDORA", verb="CONVERSAR", req=["CAPAS_OK"],
     text="{X} Dona Ivone: - Peça de rádio é na Fluscop, moço. Foi o que eu "
          "disse a eles.")
rule(room="CASA_BRAS", hot="VENDEDORA", verb="CONVERSAR", set=["CAPAS_OK"],
     notes=["N_CAPAS"],
     text="{F} Às quinze para as três, dois homens compraram duas capas de "
          "chuva, a Cr$ 9.400 cada.\f"
          "{F} Estavam com pressa. Chovia, mas saíram sem vesti-las.\f"
          "{X} Dona Ivone: - Um deles disse que tinham acabado de vir da "
          "Fluscop e não acharam a peça.\f"
          "Mapa atualizado.")
rule(room="CASA_BRAS", hot="CAPAS", verb="EXAMINAR",
     text="{R} Capas de chuva de plástico, dobradas em envelopes.")
rule(room="CASA_BRAS", hot="TECIDOS", verb="EXAMINAR",
     text="{R} Rolos de tecido, linhas, botões, aviamentos.")
rule(room="CASA_BRAS", hot="BALCAO", verb="EXAMINAR",
     text="{R} Um balcão com a fita métrica pregada na borda.")

# ---------------------------------------------------------------- Fluscop
rule(room="FLUSCOP", verb="ENTRAR", forbid=["CHEGOU_FL"], set=["CHEGOU_FL"],
     text="{F} Fluscop, Travessa Alberto Vítor, 13. Peças de rádio e "
          "televisão.")
rule(room="FLUSCOP", hot="DONO", verb="EXAMINAR",
     text="{X} Sr. Rubens, o dono. Papel real, nome fictício.")
rule(room="FLUSCOP", hot="DONO", verb="CONVERSAR", req=["FLUSCOP_OK"],
     text="{X} Sr. Rubens: - Técnicos bons. Por que iam morrer num morro?")
rule(room="FLUSCOP", hot="DONO", verb="CONVERSAR", set=["FLUSCOP_OK"],
     notes=["N_PHILIPS", "N_SIMPSON", "N_SP"], doc="DOC_TARDE",
     text="{F} Os dois pediram componentes Philips. A loja não tinha.\f"
          "{F} Dias antes, Manoel tinha passado por aqui e mostrado o "
          "anúncio de um gerador de sinais Simpson 480.\f"
          "{F} Na quarta, convidaram o dono a ir com eles a São Paulo.\f"
          "Com o vale, as capas e as peças, a tarde de 17 de agosto se fecha. "
          "Você monta a ficha.\fMapa atualizado.")
rule(room="FLUSCOP", hot="VITRINE", verb="EXAMINAR",
     text="{R} Válvulas em caixinhas amarelas e azuis. Muitas Philips.")
rule(room="FLUSCOP", hot="VITRINE", verb="CONSULTAR", req=["BILHETE"],
     text="Você procura os códigos do bilhete: EY88, ECL82, 12AU7.\f"
          "{F} São válvulas de rádio e televisão. Eles montavam algum "
          "aparelho.")
rule(room="FLUSCOP", hot="ANUNCIO", verb="EXAMINAR",
     text="{R} Anúncios de instrumentos de medição para técnicos.")
rule(room="FLUSCOP", hot="BALCAO", verb="EXAMINAR",
     text="{R} Um balcão de vidro com resistores e capacitores.")

# ---------------------------------------------------------------- Rua Andrade Pinto, de tarde
rule(room="ANDRADE", verb="ENTRAR", forbid=["CHEGOU_AND"], set=["CHEGOU_AND"],
     text="{F} O fim da Rua Andrade Pinto. Daqui eles subiram, por volta "
          "das três e vinte.\f"
          "{R} Sem polícia, sem bombeiros. Só o morro e a tarde.")
rule(room="ANDRADE", hot="TRILHA", verb="EXAMINAR", set=["TRILHA2"], notes=["N_1520"],
     text="{F} Entre as três e vinte e as quatro e meia, eles subiram. Às 16:30, "
          "diz o bilhete, deviam estar no \"local determinado\".\f"
          "Tudo o que veio antes tem fonte. O que veio depois, só os dois "
          "sabiam.\f"
          "Volte a Campos. O amigo de Miguel sabe mais do que disse.")
rule(room="ANDRADE", hot="TRILHA", verb="IR",
     text="Subir agora não mostra nada que a perícia não tenha visto.")
rule(room="ANDRADE", hot="CASAS", verb="EXAMINAR",
     text="{R} Santa Rosa à tarde. Crianças soltam pipa nos terrenos.")
rule(room="ANDRADE", hot="RELOGIO", verb="EXAMINAR",
     text="Três e vinte. A mesma hora deles, doze dias depois.")
