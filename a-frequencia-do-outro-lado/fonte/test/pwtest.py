"""Teste das senhas: abertura -> CONTINUAR COM SENHA -> senha errada -> senha certa."""
import sys, re
MAP = open("build/obj/game.map").read()
def addr(sym): return int(re.search(r"([0-9A-F]{8})\s+_%s\b" % sym, MAP).group(1), 16)
A = {k: addr(k) for k in ["waiting", "room", "n_notes"]}
out, word = sys.argv[2], sys.argv[3]
def km(ch):
    i = ord(ch) - ord('A') + 6
    return (2 + i // 8, 1 << (i % 8))
steps = [("wait", 6), ("key", 8, 0x40), ("wait", 0.5), ("key", 8, 0x01), ("wait", 1.5)]
for ch in "XXXXXX": steps += [("key",) + km(ch), ("wait", 0.25)]
steps += [("key", 8, 0x01), ("wait", 1), ("dump", "pw_errada")]
steps += [("key", 8, 0x10)] * 5 + [("wait", 0.5)]  # volta ao início com a seta esquerda
for ch in word: steps += [("key",) + km(ch), ("wait", 0.25)]
steps += [("dump", "pw_digitada"), ("key", 8, 0x01), ("wait", 3), ("dump", "pw_capitulo")]
steps += [("key", 8, 0x01), ("wait", 2), ("dump", "pw_senha_msg")]
for j in range(4): steps += [("key", 8, 0x01), ("wait", 2), ("dump", "pw_pag%d" % j)]
steps += [("dump", "pw_sala"), ("exit",)]
t = 0.0; lines = []
for s in steps:
    if s[0] == "wait": t += s[1]; continue
    t += 0.15
    if s[0] == "key": lines.append('after time %.2f {keymatrixdown %d 0x%02x; after time 0.08 {keymatrixup %d 0x%02x}}' % (t, s[1], s[2], s[1], s[2]))
    elif s[0] == "dump": lines.append('after time %.2f {dump %s}' % (t, s[1]))
    else: lines.append('after time %.2f exit' % t)
tcl = r'''
set throttle off
set save_settings_on_exit off
proc dump {n} {
  set f [open %(out)s/$n.bin w]; fconfigure $f -translation binary
  puts -nonewline $f [debug read_block {physical VRAM} 0 32768]
  puts -nonewline $f [debug read_block {VDP palette} 0 32]; close $f
  set g [open %(out)s/state.txt a]
  puts $g "$n room=[peek %(room)d] notas=[peek %(n_notes)d] esperando=[peek %(waiting)d]"; close $g
}
''' % dict(out=out, **A) + "\n".join(lines) + "\n"
open(sys.argv[1], "w").write(tcl)
