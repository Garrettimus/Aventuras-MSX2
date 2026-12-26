# -*- coding: utf-8 -*-
"""Roteiro técnico do Capítulo 5 — O outro lado (11 e 12 de setembro de 1966) e os finais.

Álvaro consegue a válvula, sobe o Vintém à noite com o Gerador e o gravador, ouve as vozes
e, na redação, escolhe a manchete. Três finais; todos terminam com os fatos registrados
depois de 1966 e a tela EM MEMÓRIA.
Fatos do epílogo: relatório policial de setembro de 1966; exumação e exame toxicológico
negativo (jornal de 1967); pedido de arquivamento "por falta de provas"; a confissão
desmentida de um preso de São Paulo; a visita de um pesquisador francês em 1980.
"""

FLAGS += ["VALVULA", "CHEGOU_ANN", "CHEGOU_CLN", "LIGOU", "VOZ", "LANTERNAS",
          "CHEGOU_RDN"]

ROOMS["ANDRADE_N"] = {
    "name": "Vintém - à noite",
    "scene": "encosta_noite",
    "date": "11/09/66",
    "hotspots": [
        ("TRILHA", "trilha de terra", 120, 40, 50, 70),
        ("CASAS",  "casas de Santa Rosa", 0, 64, 56, 48),
        ("CEU",    "céu sem lua", 60, 8, 196, 24),
    ],
}
ROOMS["CLAREIRA_N"] = {
    "name": "Alto do Vintém - à noite",
    "scene": "clareira_noite",
    "date": "11/09/66",
    "hotspots": [
        ("CONTORNOS", "marcas no capim", 60, 96, 130, 24),
        ("TORRE",     "torre da Boa Vista", 180, 8, 60, 50),
        ("LANTERNAS", "lanternas na trilha", 10, 60, 50, 30),
        ("DESCIDA",   "descida", 0, 112, 40, 20),
    ],
}
ROOMS["REDACAO_N"] = {
    "name": "Redação - à noite",
    "scene": "redacao_noite",
    "date": "12/09/66",
    "hotspots": [
        ("OFICIAL", "manchete: a versão oficial", 26, 64, 50, 40),
        ("DISCO",   "manchete: o disco voador", 196, 40, 50, 60),
        ("MATERIA", "manchete: a sua reportagem", 100, 56, 60, 32),
        ("JANELA",  "janela", 120, 8, 62, 46),
    ],
}

NOTES.update({
    "N_VALV2":    "{X} Osmar deu uma ECL82 nova para o Gerador.",
    "N_LACOMBE":  "{X} Um ufólogo estrangeiro e Celso também sobem o morro.",
    "N_VOZPT":    "{X} No gravador, uma voz em português. De quem?",
})

# ---------------------------------------------------------------- a válvula (oficina, à noite)
rule(room="OFICINA_N", hot="CAIXA", verb="PEGAR", req=["GERADOR"], forbid=["VALVULA"],
     set=["VALVULA"], notes=["N_VALV2"],
     text="{X} Osmar tira uma ECL82 nova da caixa e põe na sua mão.\f"
          "{X} Osmar: - Se for subir aquele morro, não suba sozinho. E não "
          "tome nada.\f"
          "Você troca a válvula queimada do Gerador.\fMapa atualizado.")
rule(room="OFICINA_N", hot="CAIXA", verb="PEGAR",
     text="{X} Osmar: - Para que o senhor quer válvula?")

# ---------------------------------------------------------------- Rua Andrade Pinto, à noite
rule(room="ANDRADE_N", verb="ENTRAR", forbid=["CHEGOU_ANN"], set=["CHEGOU_ANN"],
     text="CAPÍTULO 5 - O OUTRO LADO\f"
          "{X} ...Agora é ele quem sobe com a caixa de metal. Eu vejo, e não "
          "posso dizer nada.\f"
          "{X} Domingo, 11 de setembro, noite sem lua. Álvaro leva o Gerador, "
          "o gravador de Miguel e uma lanterna.\f"
          "{F} 17 de agosto de 1966 também foi noite de lua nova.")
rule(room="ANDRADE_N", hot="TRILHA", verb="EXAMINAR",
     text="{R} A trilha de terra some no escuro, entre o mato.")
rule(room="ANDRADE_N", hot="TRILHA", verb="IR", go="CLAREIRA_N")
rule(room="ANDRADE_N", hot="CASAS", verb="EXAMINAR",
     text="{R} Janelas acesas em Santa Rosa. Um rádio toca longe.")
rule(room="ANDRADE_N", hot="CEU", verb="EXAMINAR",
     text="{R} Estrelas e nenhuma lua.")

# ---------------------------------------------------------------- Clareira, à noite
rule(room="CLAREIRA_N", verb="ENTRAR", forbid=["CHEGOU_CLN"], set=["CHEGOU_CLN"],
     text="{R} A clareira, no escuro. Só a luz vermelha da torre da Boa "
          "Vista, piscando.\f"
          "{X} Lá embaixo, outras lanternas sobem por outra trilha.")
rule(room="CLAREIRA_N", hot="CONTORNOS", verb="EXAMINAR",
     text="{X} Na luz da lanterna, dois contornos no capim, lado a lado, onde "
          "nada voltou a brotar.\f"
          "{X} Você coloca o Gerador entre os dois.")
rule(room="CLAREIRA_N", hot="CONTORNOS", verb="USAR", item="GERADOR", req=["LIGOU"],
     text="O Gerador está ligado. As válvulas brilham.")
rule(room="CLAREIRA_N", hot="CONTORNOS", verb="USAR", item="GERADOR", req=["VALVULA"],
     set=["LIGOU"],
     text="{X} Você liga o Gerador na bateria da lanterna grande. As três "
          "válvulas acendem, alaranjadas.\f"
          "{X} Um zumbido baixo. A luz da torre parece piscar no mesmo "
          "ritmo.\f"
          "Você não toma cápsula nenhuma, não põe chumbo nos olhos. Só "
          "escuta.")
rule(room="CLAREIRA_N", hot="CONTORNOS", verb="USAR", item="GRAVADOR", req=["VOZ"],
     text="{X} Só chiado, agora.")
rule(room="CLAREIRA_N", hot="CONTORNOS", verb="USAR", item="GRAVADOR", req=["LIGOU"],
     set=["VOZ"], notes=["N_VOZPT"],
     text="Você liga o gravador de Miguel, com o fio de três metros "
          "estendido no capim.\f"
          "{X} Chiado. Depois, as vozes das fitas, no dialeto antigo, "
          "repetindo os mesmos trechos.\f"
          "{X} E então, por três segundos, baixinha, uma voz em português:\f"
          "{X} \"...daqui eu vejo vocês.\"\f"
          "{X} A ECL82 estala e escurece. O zumbido para. Silêncio.\f"
          "Mapa atualizado.")
rule(room="CLAREIRA_N", hot="CONTORNOS", verb="USAR", item="GRAVADOR",
     text="{X} Só o chiado comum. Falta alguma coisa.")
rule(room="CLAREIRA_N", hot="TORRE", verb="EXAMINAR",
     text="{F} A torre da estação repetidora do Morro da Boa Vista, ao "
          "lado.\f{R} Uma luz vermelha pisca no alto.")
rule(room="CLAREIRA_N", hot="LANTERNAS", verb="EXAMINAR",
     text="{X} Duas lanternas. Vozes de quem sobe reclamando do barro.")
rule(room="CLAREIRA_N", hot="LANTERNAS", verb="CONVERSAR", set=["LANTERNAS"],
     notes=["N_LACOMBE"],
     text="{X} Chegam Celso Barreto e um senhor estrangeiro de capa, o Dr. "
          "Henri Lacombe, ufólogo famoso.\f"
          "{X} Lacombe: - Luz laranja, máscaras contra radiação, morte sem "
          "causa. É um contato, meu jovem. Está tudo aí.\f"
          "{X} Celso: - Isso vende jornal, Nogueira. Veneno não vende mais.")
rule(room="CLAREIRA_N", hot="DESCIDA", verb="IR", go="ANDRADE_N")
rule(room="CLAREIRA_N", hot="DESCIDA", verb="EXAMINAR",
     text="A trilha de volta.")

# ---------------------------------------------------------------- Redação, à noite: os finais
EPILOGO = (
    "{F} Em setembro de 1966, o relatório da polícia conclui que os dois "
    "morreram numa experiência parapsicológica, depois de tomar cápsulas de "
    "composição desconhecida.\f"
    "{F} Em 1967, os corpos são exumados em Campos. O exame toxicológico não "
    "acha veneno. O caso vai à Justiça com pedido de arquivamento, por falta "
    "de provas para saber se houve crime ou acidente.\f"
    "{F} Depois, um preso de São Paulo diz ter participado de um crime no "
    "Vintém e logo desmente tudo. A polícia conclui que é invenção.\f"
    "{F} Em 1980, um pesquisador francês sobe o morro e nota que a vegetação "
    "da clareira cresce diferente.\f"
    "{F} A causa das mortes nunca foi determinada.\f")

rule(room="REDACAO_N", verb="ENTRAR", forbid=["CHEGOU_RDN"], set=["CHEGOU_RDN"],
     text="{F} Segunda-feira, 12 de setembro. O Cruzeiro publica o caso, com "
          "o desenho do disco feito pela filha de Dona Amélia.\f"
          "{X} Otávio: - Amanhã sai a sua matéria. Três manchetes possíveis. "
          "Escolha.\f"
          "Use o caderno (USAR, caderno) na manchete que vai publicar.")
rule(room="REDACAO_N", hot="OFICIAL", verb="EXAMINAR",
     text="{X} A nota da polícia: experiência espírita, cápsulas, morte "
          "acidental. Segura.")
rule(room="REDACAO_N", hot="DISCO", verb="EXAMINAR",
     text="{X} O telegrama de Lacombe: contato extraterrestre no Vintém. "
          "Vende.")
rule(room="REDACAO_N", hot="MATERIA", verb="EXAMINAR",
     text="{X} A sua reportagem: o grupo, as fitas, a carta, o Gerador, as "
          "vozes. Ninguém vai acreditar.")
rule(room="REDACAO_N", hot="JANELA", verb="EXAMINAR",
     text="{R} Niterói à noite. Lá no fundo, a luz vermelha da Boa Vista.")
rule(room="REDACAO_N", hot="OFICIAL", verb="USAR", item="CADERNO", special="FIMJOGO",
     text="{X} A manchete: TÉCNICOS MORRERAM FAZENDO EXPERIÊNCIAS. Otávio "
          "aprova. Ninguém processa o jornal.\f"
          "{X} A caixa de metal fica no fundo da sua gaveta.\f" + EPILOGO +
          "{X} ...E eu continuo aqui, sem nome no jornal.")
rule(room="REDACAO_N", hot="DISCO", verb="USAR", item="CADERNO", special="FIMJOGO",
     text="{X} A manchete: DISCO VOADOR NO MORRO DO VINTÉM. A edição esgota "
          "antes do meio-dia.\f"
          "{X} Lacombe dá entrevistas por um mês.\f" + EPILOGO +
          "{X} ...Será que um dia vão procurar vida em outros universos, e não "
          "só em outros planetas?")
rule(room="REDACAO_N", hot="MATERIA", verb="USAR", item="CADERNO", req=["CARTA", "VOZ"],
     special="FIMJOGO",
     text="{X} Você entrega tudo: o grupo, as fitas, a carta, a receita, o "
          "Gerador, a voz.\f"
          "{X} Otávio lê duas vezes. - Não posso publicar isso, Álvaro. Não "
          "tenho como provar uma linha.\f"
          "{X} A reportagem vai para a gaveta, junto com o gravador.\f" + EPILOGO +
          "{X} ...Daqui vejo a clareira em 1966 e em 1980 ao mesmo tempo. Nunca "
          "encontrei os anfitriões. Nem o Manoel.\f"
          "{X} Talvez este tempo-lugar seja, simplesmente, a morte.")
rule(room="REDACAO_N", hot="MATERIA", verb="USAR", item="CADERNO",
     text="Faltam provas para essa reportagem. Você ainda não leu a carta, ou "
          "não ouviu o morro.")

# ---------------------------------------------------------------- inventário
rule(room="INV", hot="VALVULA", verb="EXAMINAR",
     text="{X} Uma válvula ECL82 nova, já instalada no Gerador.")
