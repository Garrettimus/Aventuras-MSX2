"""Fila do openMSX com a solução canônica e capturas para o manual."""
import solucao
from sim import Sim

# índice do passo -> lista de capturas: ("msg", nome) = 1a página da mensagem;
# ("pg", nome) = página seguinte; ("idle", nome) = tela ociosa; ("mid", nome, sleeps) = no meio da telefoto
SHOTS = {
  0: [("msg", "m_coveiro")],
  3: [("idle", "vila_ocioso")],
  6: [("msg", "m_receptor"), ("pg", "ficha_telefoto")],
  9: [("mid", "entrada_meio", 4), ("msg", "entrada_msg"), ("idle", "entrada_ociosa")],
  10: [("mid", "caldeiras_meio", 7)],
  17: [("idle", "corredor_ocioso")],
  21: [("idle", "necroterio_ocioso")],
  22: [("msg", "m_livro")],
  29: [("idle", "escada_ociosa")],
  33: [("idle", "fantoma_sala")],
  34: [("mid", "fantoma_perto_meio", 6), ("msg", "fantoma_perto")],
  38: [("idle", "fundo_ocioso")],
  42: [("msg", "fim_voz")],
}

def gen():
    Q = ["shot 00_titulo", "page"] + ["page"] * 9 + ["drain"]
    S = Sim(Q)
    for i, (op, args, note) in enumerate(solucao.STEPS):
        getattr(S, op)(*args)
        for sh in SHOTS.get(i, []):
            if Q[-1] == "drain": Q.pop()
            if sh[0] == "mid":
                obj = Q.pop()
                Q += [obj, "wait"] + ["sleep"] * sh[2] + ["rawshot " + sh[1]]
            elif sh[0] == "msg": Q.append("shot " + sh[1])
            elif sh[0] == "pg": Q += ["page", "shot " + sh[1]]
            elif sh[0] == "idle": Q += ["drain", "shot " + sh[1]]
            Q.append("drain")
        if i == 37:   # caderno antes do fim
            if Q[-1] == "drain": Q.pop()
            Q += ["drain", "verb 8", "shot caderno", "drain"]
    if Q[-1] == "drain": Q.pop()
    Q += ["drain", "shot fim_reinicio", "exit"]
    return Q, {}, S
