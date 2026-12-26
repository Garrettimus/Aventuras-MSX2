"""Simulador da lógica do roteiro (mesmas regras do motor em main.c).
Executa a fila de comandos do teste (verb/obj) e oferece ajudantes por nome,
que calculam os índices das listas a partir do estado simulado."""
import os, importlib.util
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
spec = importlib.util.spec_from_file_location("cap", os.path.join(ROOT, "script", "cap1.py"))
cap = importlib.util.module_from_spec(spec)
_cwd = os.getcwd(); os.chdir(os.path.join(ROOT, "script"))
try: spec.loader.exec_module(cap)
finally: os.chdir(_cwd)

VCODE = ["EXAMINAR", "CONVERSAR", "PEGAR", "USAR", "CONSULTAR", "IR", "INV", "MAPA", "CADERNO"]

class Sim:
    def __init__(self, Q):
        self.Q = Q
        self.flags = set(); self.notes = []
        self.room = None; self.log = []; self.ended = None
        self.mode = None; self.lst = []; self.use_item = None; self.verb = None
        self.trace = []
        self.enter(cap.START_ROOM)

    # -------- mecânica
    def find(self, room, hot, verb, item):
        for k in cap.RULES:
            if k["room"] != room or k["verb"] != verb or k.get("hot") != hot or k.get("item") != item: continue
            if any(f not in self.flags for f in k.get("req", [])): continue
            if any(f in self.flags for f in k.get("forbid", [])): continue
            return k
        return None

    def run(self, k):
        for f in k.get("set", []): self.flags.add(f)
        for n in k.get("notes", []):
            if n not in self.notes: self.notes.append(n)
        t = k.get("text", "")
        self.log.append((self.room, k["verb"], k.get("hot"), t[:70].replace("\f", " | ")))
        sp = k.get("special")
        if sp == "MAPA": self.mode = "MAP"; self.lst = self.open_map(); return
        if sp == "FIMJOGO": self.ended = k.get("hot"); return
        if "go" in k: self.enter(k["go"])

    def act(self, room, hot, verb, item):
        k = self.find(room, hot, verb, item)
        self.mode = None
        if k: self.run(k); return k
        self.log.append((room, verb, hot, "(padrão)")); return None

    def enter(self, r):
        self.room = r; self.mode = None
        k = self.find(r, None, "ENTRAR", None)
        if k: self.run(k)

    def hots(self, exits_only):
        hs = [h[0] for h in cap.ROOMS[self.room]["hotspots"]]
        if not exits_only: return hs
        ex = {k["hot"] for k in cap.RULES if k.get("room") == self.room and k["verb"] == "IR" and "hot" in k}
        return [h for h in hs if h in ex]

    def items(self):
        return [it[0] for it in cap.ITEMS if len(it) < 3 or it[2] in self.flags]

    def open_map(self):
        return [m for m in cap.MAP if m[2] is None or m[2] in self.flags]

    # -------- interpretar a fila
    def op_verb(self, i):
        c = VCODE[i]; self.verb = c; self.use_item = None
        if c == "CADERNO": self.mode = None; return
        if c == "MAPA": self.mode = "MAP"; self.lst = self.open_map()
        elif c in ("INV", "USAR"): self.mode = "ITEMS"; self.lst = self.items()
        elif c == "IR": self.mode = "HOT"; self.lst = self.hots(True)
        else: self.mode = "HOT"; self.lst = self.hots(False)

    def op_obj(self, j):
        assert self.mode, "obj sem lista aberta (%s)" % self.room
        v = self.lst[j]
        before = set(self.flags); room0 = self.room
        self._op_obj(v)
        if self.mode != "HOT" or not self.use_item or self.verb != "USAR" or True:
            pass
        rec = self._last
        if rec: self.trace.append((room0, rec, self.flags - before))

    def _op_obj(self, v):
        self._last = None
        if self.mode == "MAP":
            self._last = ("go", v[0])
            self.mode = None
            if v[3] == "FIM": self.ended = "FIM"; return
            if v[3] != self.room: self.enter(v[3])
            return
        if self.mode == "ITEMS":
            if self.verb == "USAR":
                self.use_item = v; self.mode = "HOT"; self.lst = self.hots(False); return
            self._last = ("inv", v)
            self.act("INV", v, "EXAMINAR", None); return
        if self.use_item:
            self._last = ("use", self.use_item, v); self.act(self.room, v, "USAR", self.use_item)
        else:
            self._last = ("do", self.verb, v); self.act(self.room, v, self.verb, None)

    def replay(self):
        for c in list(self.Q):
            op, *a = c.split()
            if op == "verb": self.op_verb(int(a[0]))
            elif op == "obj": self.op_obj(int(a[0]))

    # -------- ajudantes por nome (executam e acrescentam à fila)
    def _emit(self, s):
        self.Q.append(s); op, *a = s.split()
        if op == "verb": self.op_verb(int(a[0]))
        elif op == "obj": self.op_obj(int(a[0]))

    def do(self, verb, hot, expect=None):
        self._emit("verb %d" % VCODE.index(verb))
        self._emit("obj %d" % self.lst.index(hot))
        self._check(expect, verb, hot); self.Q.append("drain")

    def use(self, item, hot, expect=None):
        self._emit("verb 3"); self._emit("obj %d" % self.lst.index(item))
        self._emit("obj %d" % self.lst.index(hot))
        self._check(expect, "USAR " + item, hot); self.Q.append("drain")

    def inv(self, item):
        self._emit("verb 6"); self._emit("obj %d" % self.lst.index(item)); self.Q.append("drain")

    def go(self, code, expect_room=None):
        self._emit("verb 7")
        codes = [m[0] for m in self.lst]
        assert code in codes, "destino %s fechado (abertos: %s)" % (code, codes)
        self._emit("obj %d" % codes.index(code)); self.Q.append("drain")
        if expect_room: assert self.room == expect_room, (self.room, expect_room)

    def _check(self, expect, what, hot):
        if expect and expect not in self.flags:
            raise AssertionError("%s %s em %s não marcou %s; último: %s" % (what, hot, self.room, expect, self.log[-1]))
