# -*- coding: utf-8 -*-
"""Solução canônica de ZONA DO SILÊNCIO.

  python3 test/solucao.py check            valida no simulador (100% das anotações)
  python3 test/solucao.py md > X.md        roteiro de finalização em Markdown
  python3 test/solucao.py tcl OUT [B]      fila para o openMSX (final A ou B),
                                           com capturas das cenas-chave, um
                                           SALVAR no meio e um CARREGAR no fim
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sim import Sim, cap

# (capítulo, ação, args, comentário, captura?)
STEPS = [
 (1, "do", ("CONVERSAR", "RADIO"), "Fale com a equipe pelo rádio: a base fica liberada.", "c1_inicio"),
 (1, "do", ("EXAMINAR", "PEGADAS"), "Pegadas no regolito (fato sobre a LRO).", None),
 (1, "do", ("EXAMINAR", "SOL"), "O sol baixo: dia e noite lunares.", None),
 (1, "do", ("EXAMINAR", "CEU"), "O céu sem a Terra.", None),
 (1, "do", ("IR", "BASE"), "Entre na base pela eclusa.", "c1_eclusa"),
 (1, "do", ("EXAMINAR", "TRAJES"), "Faltam dois trajes: González e Carlos.", None),
 (1, "do", ("CONSULTAR", "PAINEL"), "Registro da eclusa: datas das saídas.", None),
 (1, "do", ("IR", "P_HAB"), "Alojamento.", None),
 (1, "do", ("EXAMINAR", "CHAO"), "O que está no chão.", "c1_juana"),
 (1, "do", ("CONVERSAR", "RADIO"), "Ingrid identifica Juana Ortiz.", None),
 (1, "do", ("EXAMINAR", "CADEIRAS"), "Sinais de luta.", None),
 (1, "do", ("EXAMINAR", "FILTRO"), "O cheiro (fato: a poeira lunar e a pólvora).", None),
 (1, "do", ("EXAMINAR", "ARMARIO"), "O cartão-postal da Luna 3 e a dica da senha.", "c1_luna3"),
 (1, "do", ("CONSULTAR", "ARMARIO"), "Ficha 1, O lado oculto: a data é 07/10/1959.", None),
 (1, "do", ("IR", "SAIDA"), "De volta à eclusa.", None),
 (1, "do", ("IR", "P_EST"), "Estufa (opcional).", None),
 (1, "do", ("EXAMINAR", "PLANTAS"), "As plantas roxas.", None),
 (1, "do", ("IR", "SAIDA"), "Eclusa.", None),
 (1, "do", ("IR", "P_LAB"), "Módulo de rádio.", None),
 (1, "do", ("EXAMINAR", "CONSOLE"), "O enlace com o satélite está mudo.", None),
 (1, "do", ("CONSULTAR", "CONSOLE"), "A antena aponta para o chão.", None),
 (1, "do", ("EXAMINAR", "TERMINAL"), "Senha 07101959: diário de Carlos, parte 1.", "c1_diario"),
 (1, "save", (), "(Teste: salvar no disquete pelo menu do ESC.)", None),
 (1, "go", ("MAS",), "MAPA: mastro da antena.", None),
 (1, "do", ("EXAMINAR", "ANTENA"), "Marcas de dedos no aro.", None),
 (1, "use", ("KIT", "MOTOR"), "Kit de ferramentas no motor: a antena volta ao satélite.", None),
 (1, "do", ("EXAMINAR", "TRILHAS"), "O jipe da base foi para noroeste.", None),
 (1, "go", ("LAB",), "MAPA: rádio.", None),
 (1, "do", ("CONVERSAR", "CONSOLE"), "Chame Houston. Fim do capítulo 1.", "c1_houston"),
 (2, "go", ("PLA",), "MAPA: planície a noroeste. Capítulo 2.", "c2_planicie"),
 (2, "do", ("EXAMINAR", "JIPE"), "O jipe vazio.", None),
 (2, "do", ("CONSULTAR", "JIPE"), "Destino gravado: K7.", None),
 (2, "do", ("EXAMINAR", "PEGADAS"), "Pegadas de uma pessoa, a pé.", None),
 (2, "do", ("IR", "SEGUIR"), "Siga as pegadas até a borda do fosso.", None),
 (2, "do", ("EXAMINAR", "FOSSO"), "Um módulo de pouso lá embaixo.", "c2_borda"),
 (2, "do", ("EXAMINAR", "BEIRADA"), "Por que as sondas não o viram.", None),
 (2, "do", ("EXAMINAR", "CORDA"), "A corda dos colonos.", None),
 (2, "do", ("IR", "CORDA"), "Desça.", "c2_fundo"),
 (2, "do", ("CONSULTAR", "LK"), "Ficha 2, O programa lunar soviético.", "c2_lk"),
 (2, "do", ("EXAMINAR", "INSCRICAO"), "CCCP pintado à mão.", None),
 (2, "do", ("EXAMINAR", "ARRASTE"), "O LK foi arrastado.", None),
 (2, "do", ("EXAMINAR", "PEGADAS"), "As pegadas de Esteban somem na sombra.", None),
 (2, "use", ("KIT", "ESCOTILHA"), "Kit na escotilha.", None),
 (2, "do", ("IR", "ESCOTILHA"), "Entre no LK.", None),
 (2, "do", ("EXAMINAR", "KIT"), "Coldre vazio.", None),
 (2, "do", ("PEGAR", "DIARIO"), "O diário de bordo, em russo.", None),
 (2, "do", ("CONVERSAR", "RADIO"), "Dana traduz o diário do major Varnakov.", None),
 (2, "inv", ("DIARIO_LK",), "INVENTÁRIO, diário: Ficha 3, Os cosmonautas perdidos.", None),
 (2, "do", ("IR", "SAIDA"), "Saia do LK.", None),
 (2, "do", ("CONVERSAR", "RADIO"), "Dana manda voltar. Fim do capítulo 2.", None),
 (3, "go", ("RDN",), "MAPA: rádio, à noite. Capítulo 3.", "c3_noite"),
 (3, "do", ("CONVERSAR", "CONSOLE"), "Houston responde em eco.", None),
 (3, "do", ("EXAMINAR", "RECEPTOR"), "Um sinal que vem de baixo do chão.", None),
 (3, "do", ("CONSULTAR", "RECEPTOR"), "Ficha 4, Varredura lenta.", None),
 (3, "do", ("IR", "P_HAB"), "Alojamento.", None),
 (3, "do", ("IR", "P_DEP"), "Depósito.", None),
 (3, "do", ("EXAMINAR", "CANTO"), "Santiago.", None),
 (3, "do", ("EXAMINAR", "PAREDE"), "Marcas de tiros.", None),
 (3, "do", ("PEGAR", "ESTOJOS"), "Estojos de 9x18 mm: a pistola do LK.", None),
 (3, "do", ("PEGAR", "GRAVADOR"), "O gravador de Carlos.", None),
 (3, "inv", ("GRAVADOR",), "INVENTÁRIO, gravador: diário de Carlos, parte 2.", None),
 (3, "do", ("IR", "P_HAB"), "Alojamento.", None),
 (3, "do", ("EXAMINAR", "VIGIA"), "A luz verde sobre a borda.", "c3_verde"),
 (3, "do", ("CONVERSAR", "RADIO"), "Turnos de vigia. De manhã, Kenji sumiu.", None),
 (3, "go", ("ECN",), "MAPA: eclusa.", None),
 (3, "do", ("EXAMINAR", "TRAJES"), "O traje de Kenji ficou.", None),
 (3, "do", ("CONSULTAR", "PAINEL"), "Ciclo às 03h12.", None),
 (3, "do", ("CONVERSAR", "RADIO"), "De volta ao fosso. Fim do capítulo 3.", None),
 (4, "go", ("FSN",), "MAPA: fosso, à noite. Capítulo 4.", "c4_fosso"),
 (4, "do", ("EXAMINAR", "VAZIO"), "O LK sumiu sem deixar marca.", None),
 (4, "do", ("EXAMINAR", "CHAO"), "Nenhuma pegada de Kenji.", None),
 (4, "do", ("EXAMINAR", "PROTUB"), "A protuberância.", None),
 (4, "do", ("PEGAR", "CAIXA"), "O repetidor de rádio.", None),
 (4, "use", ("KIT", "PROTUB"), "Kit na protuberância: ela se abre.", None),
 (4, "do", ("IR", "PROTUB"), "Entre na passagem.", "c4_passagem"),
 (4, "do", ("EXAMINAR", "PAREDES"), "Paredes que não são rocha.", None),
 (4, "do", ("EXAMINAR", "DESCIDA"), "Marcas de dedos longos.", None),
 (4, "do", ("EXAMINAR", "LUZ"), "O sinal: traje 5, câmera de Carlos.", None),
 (4, "do", ("EXAMINAR", "OBJETO"), "O relógio de Kenji.", None),
 (4, "do", ("CONVERSAR", "RADIO"), "Dana proíbe a descida.", None),
 (4, "use", ("REPETIDOR", "DESCIDA"), "Repetidor na descida. Fim do capítulo 4.", None),
 (5, "go", ("RD5",), "MAPA: rádio, última noite. Capítulo 5.", None),
 (5, "use", ("CADERNO", "RECEPTOR"), "Tablet no receptor: o decodificador de varredura lenta.", None),
 (5, "do", ("EXAMINAR", "MONITOR"), "Imagem 1: o túnel.", "c5_img1"),
 (5, "do", ("EXAMINAR", "MONITOR"), "Imagem 2: a câmara.", "c5_img2"),
 (5, "do", ("EXAMINAR", "MONITOR"), "A visita.", "c5_visita"),
 (5, "do", ("EXAMINAR", "MONITOR"), "Imagem 3.", "c5_img3"),
 (5, "do", ("CONVERSAR", "RADIO"), "Dana decide partir.", None),
 (5, "do", ("IR", "PORTA"), "Para o Orfeu.", "c5_orfeu"),
 (5, "do", ("EXAMINAR", "MONITOR"), "A quarta imagem começa a chegar.", None),
]
ENDINGS = {
 "A": (5, "do", ("EXAMINAR", "MONITOR"), "Final A: olhar até o fim.", "fim_a"),
 "B": (5, "do", ("IR", "TERRA"), "Final B: decolar.", "fim_b"),
}

MID = {"c1_luna3", "c5_img1", "c5_visita"}   # capturas no meio da transmissão
REC = "c1_luna3"
IDLE = {"c2_fundo", "c5_orfeu", "c3_noite"}   # capturas com a interface ociosa                              # grava o som desta transmissão

def run(ending="A", shots=False, mid=False):
    Q = ["shot 00_titulo", "page"] + ["page"] * 9 + ["drain"]
    S = Sim(Q)
    expect = {}
    for (c, op, args, note, shot) in STEPS + [ENDINGS[ending]]:
        if op == "do": S.do(*args)
        elif op == "use": S.use(*args)
        elif op == "inv": S.inv(*args)
        elif op == "go": S.go(*args)
        elif op == "save":
            Q.extend(["key esc", "raw space", "drain"]); continue
        if shot and shots and mid and shot in MID:
            if Q[-1] == "drain": Q.pop()
            obj = Q.pop()
            if shot == REC: Q.append("rec")
            Q += [obj, "wait", "rawshot %s_meio" % shot]
            if shot == "c5_img1":
                Q += ["sleep", "rawshot c5_img1_meio2", "sleep", "rawshot c5_img1_meio3"]
            if shot == REC: Q.append("recstop")
        if shot and shots and mid and shot in IDLE:
            Q.append("shot %s_ocioso" % shot)
        if shot and shots:
            if Q[-1] == "drain": Q.pop()
            Q.append("shot " + shot)
            expect[shot] = (list(cap.ROOMS).index(S.room), None)
            Q.append("drain")
    return Q, S, expect

def check():
    for e in ENDINGS:
        Q, S, _ = run(e)
        miss = [n for n in cap.NOTES if n not in S.notes]
        assert S.ended, "não terminou"
        print("final %s: %d/%d anotações, %d/%d marcas, %d comandos%s" %
              (e, len(S.notes), len(cap.NOTES), len(S.flags), len(cap.FLAGS), len(Q),
               "" if not miss else " | faltam " + ", ".join(miss)))

def md():
    names = {}
    for r, R in cap.ROOMS.items():
        for h in R["hotspots"]: names[(r, h[0])] = h[1]
    items = {i[0]: i[1] for i in cap.ITEMS}
    maps = {m[0]: m[1] for m in cap.MAP}
    S = Sim([])
    out, cur = [], 0
    def line_of(op, args, room):
        if op == "do": return "%s **%s**" % (args[0], names.get((room, args[1]), args[1]))
        if op == "use": return "USAR **%s** em **%s**" % (items[args[0]], names.get((room, args[1]), args[1]))
        if op == "inv": return "INVENTÁRIO, **%s**" % items[args[0]]
        if op == "go": return "MAPA, **%s**" % maps[args[0]]
    for (c, op, args, note, shot) in STEPS:
        if op == "save": continue
        if c != cur:
            cur = c; out.append("\n### Capítulo %d\n" % c)
        out.append("- %s. %s" % (line_of(op, args, S.room), note))
        {"do": S.do, "use": S.use, "inv": S.inv, "go": S.go}[op](*args)
    out.append("\n### Os dois finais\n")
    for e in ("A", "B"):
        c, op, args, note, shot = ENDINGS[e]
        out.append("- %s. %s" % (line_of(op, args, S.room), note))
    return "\n".join(out)

if __name__ == "__main__":
    if sys.argv[1] == "check": check()
    elif sys.argv[1] == "md": print(md())
