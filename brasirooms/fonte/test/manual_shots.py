"""Fila do openMSX com a solução canônica e capturas para o manual."""
import solucao
from sim import Sim

# índice do passo -> lista de capturas: ("msg", nome) = 1a página da mensagem;
# ("pg", nome) = página seguinte; ("idle", nome) = tela ociosa; ("mid", nome, sleeps) = no meio da telefoto
SHOTS = {
  0: [("msg", "m_livro")],
  1: [("msg", "m_jornal")],
  3: [("idle", "subsolo")],
  9: [("idle", "apto")],
  12: [("msg", "sala_msg"), ("idle", "sala")],
  15: [("msg", "m_cracha")],
  20: [("tape", "t1_a", 1), ("tape2", "t1_b", 6)],
  21: [("tape", "t2_a", 1)],
  23: [("tape", "t3_a", 1), ("tape2", "t3_b", 7)],
  24: [("tape", "t4_a", 1), ("tape2", "t4_b", 7)],
  29: [("idle", "nivel0")],
  32: [("idle", "oshkosh")],
  33: [("msg", "m_tomada")],
  35: [("idle", "castelinho")],
  37: [("tape", "t5_a", 2)],
  38: [("idle", "guarita")],
  40: [("fim", "fim_rec")],
}

def gen():
    Q = ["shot 00_titulo", "page"] + ["page"] * 9 + ["drain"]
    S = Sim(Q)
    for i, (op, args, note) in enumerate(solucao.STEPS):
        getattr(S, op)(*args)
        for sh in SHOTS.get(i, []):
            if Q[-1] == "drain": Q.pop()
            if sh[0] == "tape":
                obj = Q.pop()
                Q += [obj, "page", "wait"] + ["sleep"] * sh[2] + ["rawshot " + sh[1]]
                Q.append("drain"); continue
            if sh[0] == "tape2":
                Q += ["sleep"] * sh[2] + ["rawshot " + sh[1]]
                Q.append("drain"); continue
            if sh[0] == "mid":
                obj = Q.pop()
                Q += [obj, "wait"] + ["sleep"] * sh[2] + ["rawshot " + sh[1]]
            elif sh[0] == "fim":
                Q.append("shot " + sh[1])
                for k in range(1, 9): Q += ["page", "shot memoria_%d" % k]
            elif sh[0] == "msg": Q.append("shot " + sh[1])
            elif sh[0] == "pg": Q += ["page", "shot " + sh[1]]
            elif sh[0] == "idle": Q += ["drain", "shot " + sh[1]]
            Q.append("drain")
        if i == 39:   # caderno antes do fim
            if Q[-1] == "drain": Q.pop()
            Q += ["drain", "verb 8", "shot caderno", "drain"]
    if Q[-1] == "drain": Q.pop()
    Q += ["drain", "shot fim_reinicio", "exit"]
    return Q, {}, S
