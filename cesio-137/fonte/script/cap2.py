# -*- coding: utf-8 -*-
"""Roteiro técnico do Capítulo 2 — A primeira desmontagem (Rua 57).

Executado dentro do namespace de cap1.py (usa rule, FLAGS, ROOMS, DOCS, NOTES, IMAGES).
Helena chega em outubro de 1987. O lote está isolado; ela fica do lado de fora.
Setembro é reconstruído só por fichas (regras 1 a 3 do cabeçalho de cap1.py).

Fonte principal: Governo de Goiás, "A percepção dos envolvidos"
  https://goias.gov.br/saude/a-percepcao-dos-envolvidos-cesio/
"""

FLAGS += ["CHEGOU_R57", "FICHA3", "FICHA4", "VIZINHA", "RUA26A", "FOTO_R57"]

IMAGES += ["involucro"]

ROOMS["RUA57"] = {
    "name": "Rua 57 - Setor Central",
    "scene": "rua57",
    "hotspots": [
        ("TAPUMES", "tapumes", 120, 56, 110, 54),
        ("CASA",    "casa atrás dos tapumes", 130, 30, 90, 26),
        ("VIZINHA", "vizinha", 34, 60, 20, 50),
        ("CASAS",   "casas da rua", 0, 30, 110, 60),
        ("RUA",     "rua", 60, 112, 196, 24),
    ],
}

DOCS["FICHA3"] = ("FICHA 3 - IRRADIAÇÃO E CONTAMINAÇÃO",
    "{F} A radiação de uma fonte como a de Goiânia não se vê e não tem "
    "cheiro nem gosto. Os sentidos não avisam do perigo.\n"
    "{F} Irradiação: o corpo recebe radiação por estar perto da fonte. A "
    "dose aumenta com o tempo de exposição e diminui com a distância e "
    "com a blindagem.\n"
    "{F} Contaminação: o próprio material radioativo sai da fonte e se "
    "espalha. Em Goiânia era cloreto de césio, um pó de alta "
    "solubilidade, que passava para mãos, roupas, objetos e casas.\n"
    "{F} A blindagem de chumbo do aparelho existia para conter a "
    "radiação. Sem ela, a fonte ficou exposta.\n"
    "Por isso a resposta ao acidente exigiu isolar áreas, monitorar "
    "pessoas e recolher objetos, entulho e solo.\n"
    "Fontes: princípios de radioproteção (CNEN); Gov. de Goiás.")

DOCS["FICHA4"] = ("FICHA 4 - RUA 57, SETEMBRO DE 1987",
    "{F} 13/9, à noite: o conjunto com a fonte, de cerca de 200 kg, chega "
    "num carrinho de mão à casa de Roberto Santos Alves.\n"
    "{F} Nos dias seguintes, Roberto remove o revestimento de chumbo que "
    "protegia a cápsula de aço. Em 18/9, com uma chave de fenda, tira um "
    "tampo de vidro espesso e deixa a cápsula de lado.\n"
    "{F} Desde 13/9, Roberto e Wagner Mota Pereira passam mal e atribuem "
    "o mal-estar à comida. Em 18/9, Wagner procura atendimento; o quadro "
    "não é associado à radiação.\n"
    "{F} Na tarde de 18/9, Devair Alves Ferreira compra o conjunto. As "
    "peças seguem em carrinho de mão para o ferro-velho dele, na Rua 26-A.\n"
    "{F} Nenhum dos envolvidos sabia que havia uma fonte radioativa no "
    "aparelho. Procuravam o valor do chumbo.\n"
    "{F} Segundo o mesmo relato, em 21/9 Devair já tinha extraído o pó "
    "de dentro da cápsula.\n"
    "{D} Onde a cápsula se rompeu: para a AIEA, já na tentativa de "
    "desmontagem em casa. Para o Gov. de Goiás, Roberto a deixou de lado "
    "e o pó foi extraído no ferro-velho.\n"
    "Fontes: Gov. de Goiás, \"A percepção dos envolvidos\"; AIEA, "
    "boletim 30/4; MPF.\n"
    "Ficha montada para o jogo a partir das fontes. Não reproduz um "
    "documento de 1987.")

NOTES.update({
    "N_R57_ISO":  "{R} Rua 57: lote isolado por tapumes. Fiquei do lado de fora.",
    "N_IRR":      "{F} Irradiação: estar perto da fonte. Tempo, distância e blindagem.",
    "N_CONT":     "{F} Contaminação: o pó solúvel se espalha por mãos, roupas e objetos.",
    "N_200":      "{F} 13/9: conjunto de cerca de 200 kg chega à Rua 57.",
    "N_CHUMBO":   "{F} 14 a 18/9: Roberto remove o chumbo; deixa a cápsula de lado.",
    "N_VENDA_D":  "{F} 18/9: venda a Devair; peças vão para a Rua 26-A.",
    "N_ABRE":     "{F} 21/9: Devair já havia extraído o pó da cápsula (Gov. GO).",
    "N_VIZ":      "{X} Vizinha: monitoramento no Estádio e afastamento das pessoas.",
    "N_ESTIGMA":  "{F} O acidente trouxe medo e estigma contra moradores de Goiânia.",
    "N_INVOL":    "{F} Foto da AIEA mostra o invólucro de aço e chumbo da fonte.",
    "N_ROMPE":    "{D} Cápsula rompida na Rua 57 (AIEA) ou aberta no ferro-velho (Gov. GO).",
})

# --- Chegada
rule(room="RUA57", verb="ENTRAR", forbid=["CHEGOU_R57"], set=["CHEGOU_R57"],
     notes=["N_R57_ISO"],
     text="CAPÍTULO 2 - A PRIMEIRA DESMONTAGEM\f"
          "Rua 57, Setor Central. Casas baixas, um bairro de moradias "
          "populares.\f"
          "{R} Tapumes isolam um dos lotes. Ali só entram as equipes "
          "técnicas. Helena fica do lado de fora.")

# --- Tapumes: ficha educativa
rule(room="RUA57", hot="TAPUMES", verb="EXAMINAR",
     text="{R} Tábuas de madeira cercam o lote. O isolamento impede que "
          "pessoas e objetos levem a contaminação adiante.\f"
          "Para entender por quê, CONSULTAR os tapumes.")
rule(room="RUA57", hot="TAPUMES", verb="CONSULTAR", set=["FICHA3"],
     notes=["N_IRR", "N_CONT"], doc="FICHA3",
     text="Agora Helena sabe o que separa estar perto da fonte de levar "
          "o pó consigo.")
rule(room="RUA57", hot="TAPUMES", verb="USAR", item="CAMERA", set=["FOTO_R57"],
     text="Você fotografa os tapumes, de longe.")
rule(room="RUA57", hot="TAPUMES", verb="IR",
     text="Não. Ali só entram as equipes técnicas.")
rule(room="RUA57", hot="TAPUMES", verb="PEGAR",
     text="Nada sai deste lote, a não ser pelas mãos das equipes.")

# --- Casa: ficha histórica + imagem
rule(room="RUA57", hot="CASA", verb="EXAMINAR",
     text="{R} Acima dos tapumes, só o telhado aparece. Segundo os "
          "registros, era a casa de Roberto Santos Alves.")
rule(room="RUA57", hot="CASA", verb="CONSULTAR", req=["FICHA3"], set=["FICHA4", "RUA26A"],
     notes=["N_200", "N_CHUMBO", "N_VENDA_D", "N_ABRE", "N_ROMPE", "N_INVOL"], doc="FICHA4",
     image="involucro",
     text="{F} Registro: o invólucro de aço e chumbo da fonte, fotografado "
          "pela AIEA. Ilustração do jogo; a legenda não informa local nem "
          "data da foto.\f"
          "Na legenda, a AIEA também atribui a abertura ao dono do "
          "ferro-velho, como o relato do Governo de Goiás.\f"
          "As peças seguiram para o ferro-velho da Rua 26-A.\n"
          "Mapa atualizado.")
rule(room="RUA57", hot="CASA", verb="CONSULTAR",
     text="Antes dos registros de setembro, entenda por que o lote está "
          "isolado (CONSULTAR os tapumes).")
rule(room="RUA57", hot="CASA", verb="IR",
     text="Não. Ali só entram as equipes técnicas.")

# --- Vizinha (fictícia)
rule(room="RUA57", hot="VIZINHA", verb="EXAMINAR",
     text="{X} Uma moradora da rua. Personagem fictícia.")
rule(room="RUA57", hot="VIZINHA", verb="CONVERSAR", req=["VIZINHA"],
     text="{X} Vizinha: - O resto, moça, só quem estava lá dentro sabe. "
          "E isso eu não era.")
rule(room="RUA57", hot="VIZINHA", verb="CONVERSAR", set=["VIZINHA"],
     notes=["N_VIZ", "N_ESTIGMA"],
     text="{X} Vizinha: - Cercaram a casa. Mandaram a gente ao Estádio "
          "Olímpico, para medir.\f"
          "{X} - Agora, se a gente diz que mora na Rua 57, as pessoas se "
          "afastam. Ninguém quer encostar.\f"
          "{X} - O que aconteceu lá dentro eu não vi. Sei o que deu no "
          "jornal.\f"
          "{F} O medo e o estigma contra moradores de Goiânia estão "
          "registrados nos relatórios da época.")
rule(room="RUA57", hot="VIZINHA", verb="USAR", item="CRACHA",
     text="{X} Vizinha: - Jornal? Pode perguntar, mas não põe meu nome.")
rule(room="RUA57", hot="VIZINHA", verb="USAR", item="CAMERA",
     text="Ela não quer ser fotografada. Você guarda a câmera.")

rule(room="RUA57", hot="CASAS", verb="EXAMINAR",
     text="{R} Casas baixas, telhados de telha, paredes caiadas. "
          "Desenho feito a partir de fotografias do bairro.")
rule(room="RUA57", hot="RUA", verb="EXAMINAR",
     text="{F} A Rua 57 fica a cerca de três quadras da Avenida "
          "Paranaíba (Santos, UFG, 2017).")
