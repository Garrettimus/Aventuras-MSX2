"""Resolve o jogo sozinho no simulador: em cada passo procura uma ação que faça a
investigação avançar (marca nova, anotação nova ou sala nova) e a executa.
A ordem das tentativas e ações aleatórias entre os passos variam com a semente."""
import random, sys
sys.path.insert(0, "test")
from sim import Sim, cap

ROOMS = list(cap.ROOMS)
ENDING_SPECIALS = ("FIMJOGO", "FIM")

def gains(S, k):
    if not k: return 0
    g = len(set(k.get("set", [])) - S.flags) + len(set(k.get("notes", [])) - set(S.notes))
    return g

def gen(seed, noise_p=0.3, max_steps=3000):
    rnd = random.Random(seed)
    Q = ["shot 00_titulo", "page"] + ["page"] * 9 + ["drain"]
    S = Sim(Q)
    expect = {}; nshot = [0]
    def shot(tag):
        nshot[0] += 1; n = "%03d_%s" % (nshot[0], tag)
        Q.append("shot " + n); expect[n] = (ROOMS.index(S.room), len(S.notes))
    parent = {}
    for k in cap.RULES:
        if k["verb"] == "IR" and "go" in k and "hot" in k:
            parent.setdefault(k["go"], (k["room"], k["hot"]))

    def local_actions():
        acts = []
        hs = S.hots(False)
        for v in ("EXAMINAR", "CONVERSAR", "PEGAR", "CONSULTAR"):
            for h in hs: acts.append(("do", v, h))
        for h in S.hots(True): acts.append(("do", "IR", h))
        for it in S.items():
            for h in hs: acts.append(("use", it, h))
            acts.append(("inv", it))
        return acts

    def rule_of(a):
        if a[0] == "do": return S.find(S.room, a[2], a[1], None)
        if a[0] == "use": return S.find(S.room, a[2], "USAR", a[1])
        if a[0] == "inv": return S.find("INV", a[1], "EXAMINAR", None)

    def run(a):
        if a[0] == "do": S.do(a[1], a[2])
        elif a[0] == "use": S.use(a[1], a[2])
        elif a[0] == "inv": S.inv(a[1])
        elif a[0] == "go": S.go(a[1])

    def ok(k): return all(f in S.flags for f in k.get("req", [])) and not any(f in S.flags for f in k.get("forbid", []))
    def effective(dest):
        """Só a primeira regra válida de cada (objeto, verbo, item) dispara."""
        seen = set()
        for k in cap.RULES:
            if k["room"] != dest or not ok(k): continue
            key = (k.get("hot"), k["verb"], k.get("item"))
            if key in seen: continue
            seen.add(key); yield k
    def room_has_gain(dest, depth=0):
        if any(gains(S, k) for k in effective(dest)): return True
        return depth < 2 and any(room_has_gain(r, depth + 1) for r, (pr, h) in parent.items() if pr == dest)
    visited_no_gain = set()
    steps = 0
    ending = None
    while steps < max_steps and not S.ended:
        steps += 1
        if rnd.random() < noise_p:            # ação qualquer, sem objetivo
            acts = [a for a in local_actions() if not (rule_of(a) or {}).get("special") in ENDING_SPECIALS]
            a = rnd.choice(acts); k = rule_of(a)
            run(a)
            if rnd.random() < 0.05: Q.extend(["key esc", "raw space", "drain"])
            continue
        acts = local_actions(); rnd.shuffle(acts)
        best = None
        for a in acts:
            k = rule_of(a)
            if not k: continue
            if k.get("special") in ENDING_SPECIALS: ending = (S.room, a); continue
            if gains(S, k) or ("go" in k and k["go"] != S.room and room_has_gain(k["go"])):
                best = a; break
        if best:
            k = rule_of(best); before = (len(S.flags), len(S.notes))
            if "go" in k and not gains(S, k): visited_no_gain.add((S.room, k["go"]))
            run(best)
            if (len(S.flags), len(S.notes)) != before and len(S.notes) % 5 == 0: shot(S.room)
            continue
        # nada a ganhar aqui: viajar para outro destino aberto
        opts = [m for m in S.open_map() if m[3] not in (S.room, "FIM")]
        rnd.shuffle(opts)
        moved = False
        for m in opts:
            dest = m[3]
            saved = (S.room,)
            # só viaja se lá houver algo a ganhar (olhando as regras da sala)
            cand = room_has_gain(dest)
            if cand:
                S.go(m[0]); moved = True; break
        if moved: continue
        if ending:
            er, ea = ending
            if er != S.room:            # volta à sala do final pelo mapa
                back = [m for m in S.open_map() if m[3] == er]
                if not back: ending = None; continue
                S.go(back[0][0])
            shot("antes_do_fim"); run(ea); break
        # sem progresso possível: tenta o destino FIM do mapa
        fim = [m for m in S.open_map() if m[3] == "FIM"]
        if fim:
            shot("antes_do_fim"); S.go(fim[0][0]); break
        raise AssertionError("travou em %s com %d anotações; último: %s" % (S.room, len(S.notes), S.log[-3:]))
    assert S.ended, "não terminou: %s %s %s" % (S.room, sorted(set(cap.FLAGS) - S.flags), S.log[-8:])
    if Q[-1] == "drain": Q.pop()
    for i in range(16): Q.append("page")
    Q.append("drain"); Q.append("shot fim_reinicio"); expect["fim_reinicio"] = (ROOMS.index(cap.START_ROOM), None)
    Q.append("exit")
    return Q, expect, S

if __name__ == "__main__":
    for seed in range(1, 6):
        Q, ex, S = gen(seed)
        print(seed, "comandos", len(Q), "notas", len(S.notes), "/", len(cap.NOTES), "flags", len(S.flags), "/", len(cap.FLAGS), "fim", S.ended)
