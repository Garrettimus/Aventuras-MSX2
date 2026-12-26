# -*- coding: utf-8 -*-
"""Solução canônica de BRASIROOMS.
  python3 test/solucao.py check     valida no simulador
  python3 test/solucao.py json      roteiro (para o documento de dicas)
"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sim import Sim, cap

# (ação, args, comentário)
STEPS = [
 ("do", ("CONSULTAR", "LIVRO"), "Três noites de zumbido no subsolo."),
 ("do", ("CONSULTAR", "JORNAL"), "Ficha 1: o poço da Serra do Cachimbo."),
 ("do", ("IR", "ESC_S"), "Desça à casa de máquinas."),
 ("do", ("EXAMINAR", "PAREDE"), "A parede úmida, morna, com luz na fresta."),
 ("do", ("EXAMINAR", "QUADRO"), "Tudo desligado, e o zumbido continua."),
 ("do", ("PEGAR", "CAIXA_F"), "Leve o pé de cabra."),
 ("do", ("IR", "VOLTA_P"), "De volta à portaria."),
 ("do", ("IR", "ELEVADOR"), "Suba até o professor Romero."),
 ("do", ("CONVERSAR", "ROMERO"), "Conte o que viu: ele desce com você."),
 ("do", ("CONSULTAR", "PLANTA"), "Ficha 2: a sala que sumiu da planta."),
 ("do", ("IR", "ELEV"), "Desça."),
 ("do", ("IR", "ESC_S"), "De volta ao subsolo."),
 ("use", ("PE", "PAREDE"), "Quebre a parede, com Romero ao lado."),
 ("do", ("EXAMINAR", "CAIXA"), "As fitas, de 1983 a 1987."),
 ("do", ("PEGAR", "CAIXA"), "Leve a caixa."),
 ("do", ("EXAMINAR", "CRACHA"), "O crachá de I. Beck, da Atalaia Sondagens."),
 ("do", ("EXAMINAR", "PORTA_CH"), "A porta de chapa lacrada."),
 ("do", ("IR", "VOLTA"), "Volte ao subsolo."),
 ("do", ("IR", "VOLTA_P"), "À portaria."),
 ("do", ("IR", "ELEVADOR"), "Ao apartamento do Romero."),
 ("use", ("FITAS", "VIDEO"), "Fita 1983-04."),
 ("use", ("FITAS", "VIDEO"), "Fita 1984-11."),
 ("do", ("CONVERSAR", "ROMERO"), "Trezentos e vinte metros: o segundo Tango."),
 ("use", ("FITAS", "VIDEO"), "Fita 1985-03: o caminho de volta."),
 ("use", ("FITAS", "VIDEO"), "Fita 1986-07: a sala estrangeira e a escada."),
 ("do", ("IR", "ELEV"), "Desça."),
 ("do", ("IR", "ESC_S"), "Ao subsolo."),
 ("do", ("IR", "PAREDE"), "Pelo buraco, até a sala."),
 ("use", ("PE", "PORTA_CH"), "Abra a porta de chapa."),
 ("do", ("IR", "DEGRAUS"), "Desça o poço."),
 ("do", ("IR", "PORTA_E"), "Uma porta qualquer devolve ao mesmo corredor."),
 ("do", ("EXAMINAR", "LUMIN"), "Conte as luminárias: na sétima, à direita."),
 ("do", ("IR", "PORTA_D"), "A porta debaixo da sétima luminária."),
 ("do", ("EXAMINAR", "TOMADA"), "Ficha 4: a foto que ainda não existe."),
 ("do", ("IR", "VAO"), "O vão entre as divisórias."),
 ("do", ("EXAMINAR", "ESCADA_M"), "Ficha 5: o Castelinho da Rua Apa."),
 ("do", ("PEGAR", "FILM"), "A filmadora do Ivan."),
 ("use", ("FITAS", "FILM"), "Fita 1987-02, no visor da filmadora."),
 ("do", ("IR", "TOPO"), "Suba a escada."),
 ("do", ("CONSULTAR", "LIVRO"), "A última página do livro."),
 ("use", ("FILMADORA", "BALCAO"), "Aperte REC."),
]

def run():
    S = Sim([])
    for op, args, note in STEPS:
        getattr(S, op)(*args)
    return S

def walk():
    names = {}
    for r, R in cap.ROOMS.items():
        for h in R["hotspots"]: names[(r, h[0])] = h[1]
    S = Sim([]); out = []; seen = set()
    chap = "Capítulo 1 - O zumbido"
    out.append({"t": chap, "items": []})
    for op, args, note in STEPS:
        room = S.room; n0 = len(S.log)
        getattr(S, op)(*args)
        if op == "use":
            it = dict((i[0], i[1]) for i in cap.ITEMS)
            line = "USAR **%s** em **%s**. %s" % (it[args[0]], names.get((room, args[1]), args[1]), note)
        else:
            line = "%s **%s**. %s" % (args[0], names.get((room, args[1]), args[1]), note)
        if op == "do" and args[0] == "IR": line = "IR, **%s**. %s" % (names[(room, args[1])], note)
        out[-1]["items"].append(line)
        for f, t in (("CAP2", "Capítulo 2 - A caixa"), ("CAP3", "Capítulo 3 - Tango"),
                     ("CAP4", "Capítulo 4 - O Castelinho"), ("CAP5", "Capítulo 5 - A última fita")):
            if f in S.flags and f not in seen: seen.add(f); out.append({"t": t, "items": []})
    return out

if __name__ == "__main__":
    if sys.argv[1] == "check":
        S = run()
        print("fim", S.ended, "notas %d/%d" % (len(S.notes), len(cap.NOTES)), "flags %d/%d" % (len(S.flags), len(cap.FLAGS)))
    else:
        print(json.dumps(walk(), ensure_ascii=False, indent=1))
