# -*- coding: utf-8 -*-
"""Solução canônica de O FANTOMA.
  python3 test/solucao.py check     valida no simulador
  python3 test/solucao.py json      roteiro (para o documento de dicas)
"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sim import Sim, cap

# (ação, args, comentário)
STEPS = [
 ("do", ("CONVERSAR", "COVEIRO"), "A luz que anda de madrugada."),
 ("do", ("CONVERSAR", "ATENDENTE"), "O ex-atendente viu o Fantoma."),
 ("do", ("CONVERSAR", "LAVADEIRA"), "A lavadeira e os que não voltaram."),
 ("do", ("CONVERSAR", "CARRO"), "Eliot desdenha das histórias do povo."),
 ("do", ("IR", "SANAT"), "Suba até a casa do zelador."),
 ("do", ("CONSULTAR", "ARQUIVO"), "Falta um volume no arquivo."),
 ("do", ("EXAMINAR", "RECEPTOR"), "O receptor de telefoto, pronto."),
 ("do", ("EXAMINAR", "PLANTA"), "A planta do sanatório."),
 ("do", ("CONVERSAR", "FIO"), "Eliot se prepara para descer."),
 ("do", ("IR", "PORTAO_G"), "Eliot entra. Daqui em diante você só o vê pelas fotos."),
 ("do", ("IR", "PORTA_C"), "Casa das caldeiras."),
 ("do", ("EXAMINAR", "CHAMINE"), "O rombo na chaminé."),
 ("do", ("EXAMINAR", "CANOS"), "O som nos canos."),
 ("do", ("IR", "VOLTA_E"), "De volta à portaria."),
 ("do", ("IR", "CORR"), "Pavilhão 3, a enfermaria."),
 ("do", ("IR", "CORR_C"), "Corredor das celas."),
 ("do", ("CONSULTAR", "ARQUIVO"), "O recorte com o horário da ferrovia."),
 ("do", ("EXAMINAR", "JANELA"), "23h10: a janela alta."),
 ("do", ("IR", "VOLTA"), "De volta à enfermaria."),
 ("do", ("EXAMINAR", "CAMAS"), "Oitenta camas."),
 ("do", ("CONVERSAR", "FIO"), "Duas lendas, duas explicações."),
 ("do", ("IR", "PORTA_N"), "Necrotério."),
 ("do", ("CONSULTAR", "ARQUIVO"), "O volume que faltava: o Livro de Remessa."),
 ("do", ("EXAMINAR", "ETIQUETAS"), "As etiquetas numeradas."),
 ("do", ("CONVERSAR", "FIO"), "Leia o livro para Eliot."),
 ("do", ("IR", "PORTA_A"), "Sala de anatomia."),
 ("do", ("EXAMINAR", "QUADRO"), "O aviso do anexo de radiologia."),
 ("do", ("CONVERSAR", "FIO"), "Eliot decide descer ao subsolo."),
 ("do", ("IR", "ESC"), "A escada do subsolo."),
 ("do", ("EXAMINAR", "PLACA"), "A placa de radiação."),
 ("do", ("IR", "PORTA_CO"), "A sala da bomba de cobalto."),
 ("do", ("EXAMINAR", "CABECOTE"), "O compartimento da fonte."),
 ("do", ("CONSULTAR", "CABECOTE"), "Ficha 4: a bomba de cobalto (opcional)."),
 ("do", ("IR", "PORTA_F"), "A sala do fantoma."),
 ("do", ("EXAMINAR", "FANTOMA"), "A foto de perto."),
 ("do", ("CONSULTAR", "ARQUIVO"), "O inventário do anexo, de 1964."),
 ("do", ("EXAMINAR", "FATIAS"), "Peça que Eliot conte as fatias."),
 ("do", ("CONVERSAR", "FIO"), "Eliot insiste na explicação dele."),
 ("do", ("IR", "PORTA_X"), "A porta entreaberta."),
 ("do", ("EXAMINAR", "MESA_F"), "Uma foto que ninguém pediu."),
 ("do", ("EXAMINAR", "MARCAS"), "A faixa limpa no pó."),
 ("do", ("CONVERSAR", "FIO"), "Chame por Eliot."),
 ("do", ("CONVERSAR", "FIO"), "Chame de novo. Quem responde é outro."),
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
    chap = "Capítulo 1 - A lenda"
    out.append({"t": chap, "items": []})
    for op, args, note in STEPS:
        room = S.room; n0 = len(S.log)
        getattr(S, op)(*args)
        line = "%s **%s**. %s" % (args[0], names.get((room, args[1]), args[1]), note)
        if args[0] == "IR": line = "IR, **%s**. %s" % (names[(room, args[1])], note)
        out[-1]["items"].append(line)
        for f, t in (("CAP2", "Capítulo 2 - Os pavilhões"), ("CAP3", "Capítulo 3 - O livro"),
                     ("CAP4", "Capítulo 4 - O subsolo"), ("CAP5", "Capítulo 5 - O fio")):
            if f in S.flags and f not in seen: seen.add(f); out.append({"t": t, "items": []})
    return out

if __name__ == "__main__":
    if sys.argv[1] == "check":
        S = run()
        print("fim", S.ended, "notas %d/%d" % (len(S.notes), len(cap.NOTES)), "flags %d/%d" % (len(S.flags), len(cap.FLAGS)))
    else:
        print(json.dumps(walk(), ensure_ascii=False, indent=1))
