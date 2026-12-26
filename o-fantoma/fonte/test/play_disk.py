"""Partida automatizada (interface tabulada). Tcl dirige o jogo por uma fila de
comandos; mensagens são avançadas automaticamente enquanto o jogo espera ESPAÇO."""
import sys, re
MAP = open("build/obj/game.map").read()
def addr(sym): return int(re.search(r"([0-9A-F]{8})\s+_%s\b" % sym, MAP).group(1), 16)
A = {k: addr(k) for k in ["waiting", "focus", "vsel", "lsel", "room", "n_notes"]}
out = sys.argv[2]
Q = []
def shot(n): Q.append("shot %s" % n)
def key(k): Q.append("key %s" % k)
def verb(i): Q.append("verb %d" % i)   # 0 EXAM 1 CONV 2 PEGAR 3 USAR 4 CONS 5 IR 6 INV 7 MAPA 8 CAD
def obj(j): Q.append("obj %d" % j)
def page(): Q.append("page")
def sleep(): Q.append("sleep")
def raw(k): Q.append("raw %s" % k)   # tecla em qualquer estado (menus)           # avança uma página de mensagem

import json as _j
sys.path.insert(0, "test")
_arg = sys.argv[3] if len(sys.argv) > 3 else "1"
if _arg in ("A", "B", "itch"):
    # solução canônica (final A ou B), com capturas e teste de SALVAR/CARREGAR
    import solucao
    Q, _S, _ex = solucao.run("A" if _arg == "itch" else _arg, shots=True, mid=(_arg == "itch"))
    Q[1:Q.index("drain") + 1] = ["drain"]
    while "page" in Q: Q.remove("page")
    if Q[-1] == "drain": Q.pop()
    Q += ["untiltitle", "shot fim_titulo", "raw down", "raw space", "untilidle", "shot carregado", "exit"]
    _ex["carregado"] = (list(solucao.cap.ROOMS).index("LAB"), None)
elif _arg == "manual":
    import manual_shots
    Q, _ex, _S = manual_shots.gen()
    Q[1:Q.index("drain") + 1] = ["drain"]
    Q = [c for i, c in enumerate(Q) if c != "page" or (i > 0 and False)] if False else Q
else:
    import autosolve
    Q, _ex, _S = autosolve.gen(int(_arg))
    Q[1:Q.index("drain") + 1] = ["drain"]
    while "page" in Q: Q.remove("page")
_j.dump(_ex, open(out + "/expect.json", "w"))

tcl = r'''
set throttle off
set save_settings_on_exit off
set Q {%(q)s}
proc dump {n} {
  set f [open %(out)s/$n.bin w]; fconfigure $f -translation binary
  puts -nonewline $f [debug read_block {physical VRAM} 0 32768]
  puts -nonewline $f [debug read_block {VDP palette} 0 32]; close $f
  set g [open %(out)s/state.txt a]
  puts $g "$n pc=[format %%04x [reg pc]] lsel=[peek %(lsel)d] room=[peek %(room)d] focus=[peek %(focus)d] vsel=[peek %(vsel)d] notas=[peek %(n_notes)d] esperando=[peek %(waiting)d]"
  close $g
}
proc psglog {} {
  set g [open %(out)s/psg.txt a]
  puts $g "[machine_info time] r0=[debug read {PSG regs} 0] r7=[format %%02x [debug read {PSG regs} 7]] r8=[debug read {PSG regs} 8]"
  close $g
}
proc press {r m} { keymatrixdown $r $m; after time 0.08 "keymatrixup $r $m" }
array set K {up {8 0x20} down {8 0x40} left {8 0x10} right {8 0x80} space {8 0x01} esc {7 0x04}}
proc tstep {} {
  global Q K
  if {[llength $Q] == 0} return
  set c [lindex $Q 0]
  set op [lindex $c 0]
  if {$op eq "shot"} {
    if {[peek %(waiting)d] == 0} { after time 0.1 tstep; return }
    dump [lindex $c 1]; set Q [lrange $Q 1 end]; after time 0.05 tstep; return
  }
  if {$op eq "exit"} { exit }
  if {$op eq "rawshot"} { dump [lindex $c 1]; set Q [lrange $Q 1 end]; after time 0.05 tstep; return }
  if {$op eq "rec"} { set Q [lrange $Q 1 end]; record start -audioonly -doublesize %(out)s/musica.wav; after time 0.1 tstep; return }
  if {$op eq "recstop"} { set Q [lrange $Q 1 end]; record stop; after time 0.1 tstep; return }
  if {$op eq "wait"} { set Q [lrange $Q 1 end]; after time 4.2 tstep; return }
  if {$op eq "raw"} { set Q [lrange $Q 1 end]; press {*}$K([lindex $c 1]); after time 0.6 tstep; return }
  if {$op eq "sleep"} { set Q [lrange $Q 1 end]; after time 1.5 tstep; return }
  if {$op eq "drain"} {
    set w [peek %(waiting)d]
    if {$w == 1 || $w == 4} { press 8 0x01; after time 0.3 tstep } elseif {$w == 2} { set Q [lrange $Q 1 end]; after time 0.1 tstep } else { after time 0.1 tstep }
    return
  }
  if {$op eq "untiltitle"} {
    set w [peek %(waiting)d]
    if {$w == 4} { set Q [lrange $Q 1 end]; after time 0.5 tstep } elseif {$w == 1} { press 8 0x01; after time 0.3 tstep } else { after time 0.1 tstep }
    return
  }
  if {$op eq "untilidle"} {
    set w [peek %(waiting)d]
    if {$w == 2} { set Q [lrange $Q 1 end]; after time 0.1 tstep } elseif {$w == 1} { press 8 0x01; after time 0.3 tstep } else { after time 0.1 tstep }
    return
  }
  set w [peek %(waiting)d]
  if {$op eq "page"} {
    if {$w == 1} { press 8 0x01; set Q [lrange $Q 1 end]; after time 1.3 tstep } else { after time 0.1 tstep }
    return
  }
  # comandos de interface só rodam com o jogo ocioso
  if {$w == 1} { press 8 0x01; after time 0.3 tstep; return }
  if {$w != 2} { after time 0.1 tstep; return }
  set Q [lrange $Q 1 end]
  set g [open %(out)s/trace.txt a]; puts $g "[machine_info time] $c w=$w focus=[peek %(focus)d] vsel=[peek %(vsel)d] lsel=[peek %(lsel)d] pc=[format %%04x [reg pc]]"; close $g
  switch $op {
    key  { press {*}$K([lindex $c 1]); after time 0.03 psglog }
    verb { poke %(focus)d 0; poke %(vsel)d [lindex $c 1]; press 8 0x01 }
    obj  { poke %(lsel)d [lindex $c 1]; press 8 0x01 }
  }
  after time 0.2 tstep
}
source test/bdos.tcl
set DISKDIR build/disk
set LOG %(out)s/bdos.log
after time 3 disk_boot
after time 6 tstep
after time 9000 exit
''' % dict(q=" ".join("{%s}" % c for c in Q), out=out, **A)
open(sys.argv[1], "w").write(tcl)
