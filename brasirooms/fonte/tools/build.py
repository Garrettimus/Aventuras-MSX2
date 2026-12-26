# -*- coding: utf-8 -*-
"""Compila o roteiro (script/cap1.py a cap5.py) e os cenários para o motor MSX2.

Saídas:
  gen/tables.c, gen/tables.h  -> tabelas no banco 0 (código)
  build/banks.bin             -> bancos 1..N (textos e cenários), 16 KB cada
"""
import gzip, os, sys, importlib.util
from PIL import Image, ImageDraw, PcfFontFile, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import art

spec = importlib.util.spec_from_file_location("cap", os.path.join(ROOT, "script", "cap1.py"))
cap = importlib.util.module_from_spec(spec); spec.loader.exec_module(cap)

GEN = os.path.join(ROOT, "gen"); BUILD = os.path.join(ROOT, "build")
os.makedirs(GEN, exist_ok=True); os.makedirs(BUILD, exist_ok=True)

MSG_COLS, MSG_LINES = 41, 9
PAN_COLS, PAN_LINES = 40, 22
CROP_Y, VIEW_H = 8, 120

TAGS = {"{F}": ("[FATO]", 2), "{D}": ("[DIVERG]", 3), "{R}": ("[RECONST]", 4), "{X}": ("[FICÇÃO]", 5)}

# ---------------------------------------------------------------- charset
EXTRA = "áàâãéêíóôõúüçÁÀÂÃÉÊÍÓÔÕÚÇºª"
CHARMAP = {chr(c): c for c in range(0x20, 0x7F)}
for i, ch in enumerate(EXTRA):
    CHARMAP[ch] = 0x80 + i
CONT = 0x7F  # glifo "continuar"

def make_font():
    pcf = PcfFontFile.PcfFontFile(gzip.open("/usr/share/fonts/X11/misc/5x8-ISO8859-1.pcf.gz", "rb"), "iso8859-1")
    pcf.save(os.path.join(BUILD, "f5x8"))
    fn = ImageFont.load(os.path.join(BUILD, "f5x8.pil"))
    glyphs = []
    order = [chr(c) for c in range(0x20, 0x7F)] + [None] + list(EXTRA)
    for ch in order:
        rows = [0] * 8
        if ch is None:  # triângulo "continuar"
            rows = [0, 0x20, 0x30, 0x38, 0x30, 0x20, 0, 0]
        else:
            im = Image.new("1", (6, 8), 0)
            ImageDraw.Draw(im).text((0, 0), ch, font=fn, fill=1)
            for y in range(8):
                v = 0
                for x in range(6):
                    if im.getpixel((x, y)):
                        v |= 0x20 >> x
                rows[y] = v
        glyphs.append(rows)
    return glyphs

# ---------------------------------------------------------------- texto
def tokenize(text):
    """Divide em palavras; cada palavra = lista de (bytes, largura)."""
    for k, (lab, col) in TAGS.items():
        text = text.replace(k, "\x00TAG%d%s\x00" % (col, lab))
    return text

def encode_word(w):
    out = bytearray(); width = 0
    i = 0
    while i < len(w):
        if w[i] == "\x00":
            j = w.index("\x00", i + 1)
            tag = w[i + 1:j]
            col = int(tag[3]); lab = tag[4:]
            out.append(col)
            for ch in lab:
                out.append(CHARMAP[ch]); width += 1
            out.append(1)
            i = j + 1
            continue
        ch = w[i]
        if ch not in CHARMAP:
            raise SystemExit("caractere sem glifo: %r em %r" % (ch, w))
        out.append(CHARMAP[ch]); width += 1
        i += 1
    return out, width

def wrap(text, cols, lines_per_page=None):
    """Quebra em linhas; \\n = nova linha; \\f = nova página."""
    text = tokenize(text)
    pages = text.split("\f")
    out_pages = []
    for pg in pages:
        lines = []
        for para in pg.split("\n"):
            if para == "":
                lines.append(bytearray()); continue
            cur = bytearray(); cw = 0
            for word in para.split(" "):
                if word == "":
                    continue
                b, w = encode_word(word)
                if cw and cw + 1 + w > cols:
                    lines.append(cur); cur = bytearray(); cw = 0
                if cw:
                    cur.append(0x20); cw += 1
                cur += b; cw += w
            lines.append(cur)
        if lines_per_page:
            for i in range(0, len(lines), lines_per_page):
                out_pages.append(lines[i:i + lines_per_page])
        else:
            out_pages.append(lines)
    res = bytearray()
    for pi, pg in enumerate(out_pages):
        if pi:
            res.append(0x0C)
        res += b"\n".join(bytes(l) for l in pg)
    res.append(0)
    return bytes(res)

def raw(text):
    b, _ = encode_word(tokenize(text))
    return bytes(b) + b"\0"

STRINGS = []; SIDX = {}
def S(data):
    if data in SIDX:
        return SIDX[data]
    SIDX[data] = len(STRINGS); STRINGS.append(data)
    return SIDX[data]
def msg(t): return S(wrap(t, MSG_COLS, MSG_LINES))
def pan(t): return S(wrap(t, PAN_COLS, PAN_LINES))
def note(t): return S(wrap(t, PAN_COLS))
def rs(t): return S(raw(t))

# ---------------------------------------------------------------- RLE
def rle(data):
    out = bytearray(); i = 0; n = len(data); lit = bytearray()
    def flush():
        nonlocal lit
        while lit:
            chunk = lit[:128]; lit = lit[128:]
            out.append(len(chunk) - 1); out.extend(chunk)
    while i < n:
        j = i
        while j < n and data[j] == data[i] and j - i < 128:
            j += 1
        run = j - i
        if run >= 3:
            flush(); out.append(0x80 | (run - 2)); out.append(data[i]); i = j
        else:
            lit.append(data[i]); i += 1
    flush(); out.append(0xFF)  # marca de fim
    return bytes(out)

def scene_bytes(im):
    im = im.crop((0, CROP_Y, art.W, CROP_Y + VIEW_H))
    px = im.load(); out = bytearray()
    for y in range(VIEW_H):
        for x in range(0, art.W, 2):
            out.append((px[x, y] << 4) | px[x + 1, y])
    return bytes(out)

# ---------------------------------------------------------------- montar
def main():
    glyphs = make_font()
    FL = {f: i for i, f in enumerate(cap.FLAGS)}
    NONE, NEVER = 0xFF, 0xFE
    VERB = {v: i for i, v in enumerate(cap.VERBS)}; VERB["ENTRAR"] = 9
    ITEM = {it[0]: i for i, it in enumerate(cap.ITEMS)}
    ROOMS = list(cap.ROOMS.keys()); RIDX = {r: i for i, r in enumerate(ROOMS)}

    # cenários
    scene_names = list(dict.fromkeys(["title"] + [cap.ROOMS[r]["scene"] for r in ROOMS] + list(cap.IMAGES)
        + [st[0] for t in getattr(cap, "TAPES", []) for st in t["steps"] if st[0] not in (None, "APAGA")]))
    os.makedirs(os.path.join(ROOT, "art"), exist_ok=True)
    scene_blobs = []
    for sn in scene_names:
        im = art.SCENES[sn]()
        im.save(os.path.join(ROOT, "art", sn + ".png"))
        scene_blobs.append(rle(scene_bytes(im)))

    # strings da interface
    ui = {}
    for k, v in [("BTN0", "EXAMINAR"), ("BTN1", "CONVERSAR"), ("BTN2", "PEGAR"), ("BTN3", "USAR"),
                 ("BTN4", "CONSULTAR"), ("BTN5", "IR"), ("BTN6", "INVENTÁRIO"), ("BTN7", "MAPA"), ("BTN8", "CADERNO"),
                 ("H_AQUI", "AQUI HÁ:"), ("H_USAR", "USAR O QUÊ?"), ("H_EM", "EM QUÊ?"), ("H_ONDE", "PARA ONDE?"),
                 ("H_TEM", "VOCÊ TEM:"), ("H_DEST", "DESTINOS:"), ("LOCAL", "LOCAL:"), ("DATA", getattr(cap, "UI", {}).get("DATA", "AGO/1966")),
                 ("NOTA", "ANOTADO"),
                 ("V0", "Ir para"), ("V1", "Examinar"), ("V2", "Conversar com"), ("V3", "Pegar"),
                 ("V4", "Usar"), ("V5", "Consultar"), ("EM", "em"),
                 ("ANOTADO", "Anotado no caderno."), ("CADERNO_T", "CADERNO DE INVESTIGAÇÃO"),
                 ("INV_T", "INVENTÁRIO"), ("MAPA_T", getattr(cap, "UI", {}).get("MAPA_T", "MAPA (esquemático)")),
                 ("BLOQ", "? ? ?"), ("AQUI", "Você já está aqui."),
                 ("NAOLIB", "Esse local ainda não faz parte da investigação."),
                 ("VAZIO", "Nenhuma anotação ainda."),
                 ("PRESS", "ESPAÇO ou botão: começar"),
                 ("NOVO", "NOVO JOGO"), ("CONT", "CARREGAR JOGO SALVO"),
                 ("MENU_T", "MENU"), ("MENU_S", "SALVAR O JOGO NO DISCO"), ("MENU_V", "VOLTAR AO JOGO"),
                 ("MENU_H", "ESC ou botão B abre este menu."),
                 
                 ("PAG", "ESPAÇO: continuar"),
                 ("CREDITO", getattr(cap, "UI", {}).get("CREDITO", "Cenário provisório")),
                 ("CRED_T", cap.UI.get("CRED_T", "Ficção com fatos documentados")),
                 ("CRED_CONTOS", cap.UI.get("CRED_CONTOS", "")),
                 ("CRED_MUS", cap.UI.get("CRED_HOM", ""))]:
        ui[k] = rs(v)
    ui["END"] = pan(cap.END_TEXT)
    ui["SAVE_OK"] = msg("Jogo salvo no disquete.")
    ui["SAVE_ERR"] = msg("Não foi possível salvar. O disquete está protegido contra gravação, ou cheio?")
    ui["LOAD_NONE"] = msg("Não há jogo salvo neste disquete.")
    ui["LOAD_ERR"] = msg("O jogo salvo neste disquete é de outra versão e não pode ser carregado.")
    title_sids = [rs(t) for t in cap.TITLE_LINES]
    prologue_sids = [msg(t) for t in cap.PROLOGUE]
    defaults = [0xFFFF] + [msg(cap.DEFAULTS[v]) for v in cap.VERBS[1:]]

    NOTES = list(cap.NOTES.keys()); NIDX = {n: i for i, n in enumerate(NOTES)}
    note_sids = [note(cap.NOTES[n]) for n in NOTES]
    DOCS = list(cap.DOCS.keys()); DIDX = {d: i for i, d in enumerate(DOCS)}
    doc_sids = [(rs(cap.DOCS[d][0]), pan(cap.DOCS[d][1])) for d in DOCS]

    item_long = [rs(it[1]) for it in cap.ITEMS]
    item_short = [rs(it[1].split()[0].lower()) for it in cap.ITEMS]

    assert len(cap.MAP) <= 32 and len(cap.ITEMS) <= 32
    assert all(len(R["hotspots"]) <= 32 for R in cap.ROOMS.values())
    rooms = []; hots = []
    for r in ROOMS:
        R = cap.ROOMS[r]
        first = len(hots)
        HIDX = {}
        exits = {k["hot"] for k in cap.RULES if k.get("room") == r and k["verb"] == "IR" and "hot" in k}
        for (hid, name, x, y, w, h) in R["hotspots"]:
            HIDX[hid] = len(hots) - first
            my = min(max(y + h // 2 - CROP_Y, 4), VIEW_H - 4)
            hots.append((min(x + w // 2, 250), my, 1 if hid in exits else 0, rs(name)))
        R["_hidx"] = HIDX
        rooms.append((scene_names.index(R["scene"]), rs(R["name"]), first, len(R["hotspots"]), rs(R.get("date", getattr(cap, "UI", {}).get("DATA", "AGO/1966")))))

    SPECIAL = {None: 0, "MAPA": 1, "CADERNO": 2, "SELECT": 3, "FIM": 4, "FIMJOGO": 5}
    TAPES = getattr(cap, "TAPES", [])
    for i, t in enumerate(TAPES): SPECIAL["FITA:" + t["id"]] = 10 + i
    rules = []
    for k in cap.RULES:
        room = k["room"]
        if room == "INV":
            ri = 0xFE; hi = ITEM[k["hot"]] if "hot" in k else NONE
        else:
            ri = RIDX[room]; hi = cap.ROOMS[room]["_hidx"][k["hot"]] if "hot" in k else NONE
        req = [FL[f] for f in k.get("req", [])] + [NONE, NONE]
        fb = [FL[f] for f in k.get("forbid", [])] + [NONE]
        st = [FL[f] for f in k.get("set", [])] + [NONE, NONE]
        nt = [NIDX[n] for n in k.get("notes", [])] + [NONE] * 6
        assert len(k.get("notes", [])) <= 6 and len(k.get("set", [])) <= 2
        assert len(k.get("req", [])) <= 2 and len(k.get("forbid", [])) <= 1, k
        rules.append([ri, hi, VERB[k["verb"]], ITEM[k["item"]] if "item" in k else NONE,
                      req[0], req[1], fb[0], st[0], st[1], nt[0], nt[1], nt[2], nt[3], nt[4], nt[5],
                      scene_names.index(k["image"]) if "image" in k else NONE,
                      DIDX[k["doc"]] if "doc" in k else NONE,
                      RIDX[k["go"]] if "go" in k else NONE,
                      SPECIAL[k.get("special")],
                      msg(k["text"]) if "text" in k else 0xFFFF])

    # ---- fitas VHS
    tf, tl, ss, sr, sx, sc, sh, td, tlab, aft = [], [], [], [], [], [], [], [], [], []
    for t in TAPES:
        tf.append(len(ss)); tl.append(len(t["steps"]))
        for st in t["steps"]:
            scn, cap_t, secs = st[0], st[1], st[2]
            roll = st[3] if len(st) > 3 else 40
            ss.append(NONE if scn in (None, "APAGA") else scene_names.index(scn))
            sx.append(1 if scn == "APAGA" else 0); sr.append(roll)
            sc.append(msg(cap_t) if cap_t else 0); sh.append(int(secs * 60))
        td.append(t["date"]); tlab.append(t["label"])
        aft.append(msg(t["after"]) if t.get("after") else 0xFFFF)
    # ---- senhas: estado canônico no início de cada capítulo
    pw_words, pw_room, pw_flags, pw_notes = [], [], [], []
    for c in sorted(cap.PASSWORDS):
        fl, nt = [], []
        for k in cap.RULES[:cap.CAP_START[c]]:
            for f in k.get("set", []):
                if FL[f] not in fl: fl.append(FL[f])
            for n in k.get("notes", []):
                if NIDX[n] not in nt: nt.append(NIDX[n])
        w = cap.PASSWORDS[c]
        assert len(w) == 6 and w.isalpha() and w.isupper()
        pw_words += [ord(ch) for ch in w]
        pw_room.append(RIDX[cap.CHAPTER_ROOM[c]])
        pw_flags.append(fl); pw_notes.append(nt)

    mapent = []
    for m in cap.MAP:
        (mid, name, flag, dest) = m[:4]
        hide = m[4] if len(m) > 4 else None
        f = NONE if flag is None else (NEVER if flag == "NUNCA" else FL[flag])
        d = NONE if dest is None else (0xFE if dest == "FIM" else RIDX[dest])
        mapent.append((rs(name), f, d, NONE if hide is None else FL[hide]))

    # ---- arquivos do disquete
    # TEXTOS.DAT: todos os textos, carregados na VRAM a partir de 0x10000 (páginas 2 e 3)
    # CENAS.DAT: cenários em RLE, lidos do disco ao entrar em cada local
    VBASE = 0x0C000        # VRAM livre: depois do buffer de cenário (0x8000-0xBBFF) até 0x1FFFF
    txt = bytearray(); str_loc = []
    for st in STRINGS:
        a = VBASE + len(txt); txt += st
        str_loc.append((a >> 16, a & 0xFFFF))
    if VBASE + len(txt) > 0x20000:
        raise SystemExit("textos passam de 80 KB de VRAM")
    longest = max(len(x) for x in STRINGS)
    if longest > 2047: raise SystemExit("texto com mais de 2047 bytes")
    scn = bytearray(); scn_loc = []
    for blob in scene_blobs:
        scn_loc.append((len(scn) >> 16, len(scn) & 0xFFFF)); scn += blob
    open(os.path.join(BUILD, "TEXTOS.DAT"), "wb").write(txt)
    open(os.path.join(BUILD, "CENAS.DAT"), "wb").write(scn)
    banks = [txt, scn]

    # ---- C
    def arr(name, typ, vals, per=16):
        s = "const %s %s[%d] = {\n" % (typ, name, len(vals))
        for i in range(0, len(vals), per):
            s += "  " + ",".join(str(v) for v in vals[i:i + per]) + ",\n"
        return s + "};\n"
    pal = []
    for r, g, b in art.PALETTE:
        pal += [(r << 4) | b, g]
    c = ['#include "tables.h"\n']
    c.append(arr("palette", "uint8_t", pal))
    c.append(arr("font", "uint8_t", [v for g in glyphs for v in g]))
    c.append(arr("str_bank", "uint8_t", [b for b, _ in str_loc]))
    c.append(arr("str_off", "uint16_t", [o for _, o in str_loc], 12))
    c.append(arr("scene_bank", "uint8_t", [b for b, _ in scn_loc]))
    c.append(arr("scene_off", "uint16_t", [o for _, o in scn_loc]))
    c.append(arr("room_tab", "Room", ["{%d,%d,%d,%d,%d}" % r for r in rooms], 4))
    c.append(arr("hot_tab", "Hot", ["{%d,%d,%d,%d}" % h for h in hots], 4))
    rules_c = ['#include "tables.h"\n',
               arr("rule_tab", "Rule", ["{" + ",".join(map(str, r)) + "}" for r in rules], 1)]
    open(os.path.join(GEN, "rules.c"), "w").write("\n".join(rules_c))
    shape = ["X", "XX", "XXX", "XXXX", "XXXXX", "XXXXXX", "XXXXXXX", "XXXX", "XX.XX", "X...XX", "....XX"]
    fill = [[0] * 16 for _ in range(16)]
    for y, row in enumerate(shape):
        for x, ch in enumerate(row):
            if ch == "X": fill[y + 1][x + 1] = 1
    line = [[0] * 16 for _ in range(16)]
    for y in range(16):
        for x in range(16):
            line[y][x] = int(any(0 <= y + dy < 16 and 0 <= x + dx < 16 and fill[y + dy][x + dx]
                                 for dy in (-1, 0, 1) for dx in (-1, 0, 1)))
    def spr(m):
        out = []
        for qx in (0, 8):
            for y in range(16):
                out.append(sum(m[y][qx + b] << (7 - b) for b in range(8)))
        return out
    c.append(arr("cursor_pat", "uint8_t", spr(fill) + spr(line)))
    c.append(arr("note_sid", "uint16_t", note_sids))
    c.append(arr("doc_title", "uint16_t", [a for a, _ in doc_sids]))
    c.append(arr("doc_text", "uint16_t", [b for _, b in doc_sids]))
    c.append(arr("item_long", "uint16_t", item_long))
    c.append(arr("item_short", "uint16_t", item_short))
    c.append(arr("item_flag", "uint8_t", [FL[it[2]] if len(it) > 2 else NONE for it in cap.ITEMS]))
    c.append(arr("map_tab", "MapEnt", ["{%d,%d,%d,%d}" % m for m in mapent], 4))
    c.append(arr("scene_fx", "uint8_t", [getattr(art, "SCENE_FX", {}).get(sn, 0) for sn in scene_names]))
    lum = [min(15, (r * 2 + g * 3 + b) * 15 // 42) for r, g, b in art.PALETTE]
    c.append(arr("scene_lum", "uint8_t", lum))
    palx = []
    for r, g, b in getattr(art, "PAL_SSTV", art.PALETTE):
        palx += [(r << 4) | b, g]
    c.append(arr("pal_sstv", "uint8_t", palx))
    c.append(arr("default_sid", "uint16_t", defaults))
    c.append(arr("title_sid", "uint16_t", title_sids))
    c.append(arr("prologue_sid", "uint16_t", prologue_sids))
    c.append(arr("tape_first", "uint8_t", tf or [0])); c.append(arr("tape_len", "uint8_t", tl or [0]))
    c.append(arr("step_scene", "uint8_t", ss or [0])); c.append(arr("step_roll", "uint8_t", sr or [0]))
    c.append(arr("step_fx", "uint8_t", sx or [0])); c.append(arr("step_cap", "uint16_t", sc or [0]))
    c.append(arr("step_hold", "uint16_t", sh or [0])); c.append(arr("after_tape", "uint16_t", aft or [0xFFFF]))
    def cstr(v, n):
        assert all(ord(ch) < 128 for ch in v) and len(v) < n, v
        return '"%s"' % v
    c.append("const char tape_date[][18] = {%s};" % ",".join(cstr(v, 18) for v in td or [""]))
    c.append("const char tape_label[][24] = {%s};" % ",".join(cstr(v, 24) for v in tlab or [""]))
    def packlists(name, lists):
        off, flat = [], []
        for l in lists:
            off.append(len(flat)); flat += l + [0xFF]
        c.append(arr(name, "uint8_t", flat))
        c.append(arr(name + "_off", "uint16_t", off))
    open(os.path.join(GEN, "tables.c"), "w").write("\n".join(c))

    h = ["#ifndef TABLES_H\n#define TABLES_H\n#include <stdint.h>\n",
         "typedef struct { uint8_t scene; uint16_t name; uint8_t first, count; uint16_t date; } Room;",
         "typedef struct { uint8_t mx, my, exit; uint16_t name; } Hot;",
         "typedef struct { uint8_t room, hot, verb, item, req1, req2, forbid, set1, set2,"
         " n1, n2, n3, n4, n5, n6, image, doc, go, special; uint16_t text; } Rule;",
         "typedef struct { uint16_t name; uint8_t flag, dest, hide; } MapEnt;",
         "#define N_STR %d" % len(STRINGS), "#define N_ROOMS %d" % len(rooms),
         "#define N_RULES %d" % len(rules), "#define N_NOTES %d" % len(NOTES),
         "#define N_ITEMS %d" % len(cap.ITEMS), "#define N_MAP %d" % len(mapent),
         "#define N_FLAGS %d" % len(cap.FLAGS), "#define N_TITLE %d" % len(title_sids),
         "#define N_PROLOGUE %d" % len(prologue_sids), "#define START_ROOM %d" % RIDX[cap.START_ROOM],
         "#define SCENE_TITLE 0", "#define DOC_MEMORIA %d" % DIDX["MEMORIA"], "#define N_GLYPHS %d" % len(glyphs),
         "#define N_TXT %d" % len(txt), "#define SAVE_SIZE %d" % (4 + len(cap.FLAGS) + 1 + len(NOTES) + 1)]
    for k, v in ui.items():
        h.append("#define S_%s %d" % (k, v))
    for i, sn in enumerate(scene_names):
        h.append("#define SC_%s %d" % (sn.upper(), i))
    for n, t in [("palette", "uint8_t"), ("cursor_pat", "uint8_t"), ("font", "uint8_t"), ("str_bank", "uint8_t"), ("str_off", "uint16_t"),
                 ("scene_bank", "uint8_t"), ("scene_off", "uint16_t"), ("room_tab", "Room"), ("hot_tab", "Hot"),
                 ("rule_tab", "Rule"), ("note_sid", "uint16_t"), ("doc_title", "uint16_t"),
                 ("doc_text", "uint16_t"), ("item_long", "uint16_t"), ("item_short", "uint16_t"), ("item_flag", "uint8_t"),
                 ("map_tab", "MapEnt"), ("default_sid", "uint16_t"), ("title_sid", "uint16_t"),
                 ("prologue_sid", "uint16_t"), ("scene_fx", "uint8_t"), ("scene_lum", "uint8_t"), ("pal_sstv", "uint8_t"),
                 ("tape_first", "uint8_t"), ("tape_len", "uint8_t"), ("step_scene", "uint8_t"), ("step_roll", "uint8_t"),
                 ("step_fx", "uint8_t"), ("step_cap", "uint16_t"), ("step_hold", "uint16_t"), ("after_tape", "uint16_t")]:
        h.append("extern const %s %s[];" % (t, n))
    h.append("extern const char tape_date[][18];")
    h.append("extern const char tape_label[][24];")
    h.append("#endif")
    open(os.path.join(GEN, "tables.h"), "w").write("\n".join(h) + "\n")
    print("strings:", len(STRINGS), "bytes:", sum(map(len, STRINGS)),
          "| cenas:", [len(b) for b in scene_blobs], "| TEXTOS.DAT:", len(txt), "| CENAS.DAT:", len(scn),
          "| regras:", len(rules))

if __name__ == "__main__":
    main()
