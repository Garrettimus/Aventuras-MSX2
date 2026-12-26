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
def sleep(): Q.append("sleep")           # avança uma página de mensagem

shot("00_titulo"); page()
for i in range(7): page()
Q.append("drain"); shot("01_encosta")
verb(0); obj(0); shot("02_trilha"); Q.append("drain")
verb(1); obj(2); shot("03_celso"); Q.append("drain")
verb(5); shot("04_ir"); obj(0); Q.append("drain"); shot("05_clareira")
verb(1); obj(2); shot("06_policial_cedo"); Q.append("drain")
verb(0); obj(0); shot("07_lonas"); Q.append("drain")
verb(0); obj(1); shot("08_esteira"); Q.append("drain")
verb(3); obj(1); obj(1); shot("09_foto"); Q.append("drain")
verb(0); obj(3); shot("10_boavista"); Q.append("drain")
verb(1); obj(2); shot("11_ident"); page(); shot("11_ident2"); Q.append("drain")
verb(7); shot("12_mapa"); obj(1); Q.append("drain"); shot("13_redacao")
verb(1); obj(0); shot("14_otavio"); Q.append("drain")
verb(1); obj(1); shot("15_dirce"); Q.append("drain")
verb(7); obj(2); Q.append("drain"); shot("16_iml")
verb(1); obj(0); shot("17_laudo"); Q.append("drain")
verb(7); obj(3); Q.append("drain"); shot("18_deleg")
verb(1); obj(0); shot("19_delegado_nao"); Q.append("drain")
verb(7); obj(4); Q.append("drain"); shot("20_casa")
verb(1); obj(0); shot("21_amelia"); Q.append("drain")
verb(7); obj(3); Q.append("drain")
verb(1); obj(0); shot("22_delegado_sim"); Q.append("drain")
verb(0); obj(1); shot("23_mesa"); Q.append("drain")
verb(4); obj(1); shot("24_ficha_obj"); Q.append("drain")
verb(0); obj(2); shot("25_mascaras"); Q.append("drain")
verb(4); obj(3); shot("26_bilhete"); Q.append("drain")
verb(7); obj(1); Q.append("drain")
verb(1); obj(0); shot("27_otavio_campos"); Q.append("drain")
verb(8); shot("28_caderno"); Q.append("drain")
verb(7); shot("29_mapa_c1"); obj(5); shot("30_cap2"); page(); shot("30_cap2b"); page(); page(); shot("30_senha"); Q.append("drain"); shot("31_rod_campos")
verb(1); obj(0); shot("32_bilheteiro"); Q.append("drain")
verb(7); obj(6); Q.append("drain"); shot("33_oficina")
verb(0); obj(0); Q.append("drain"); verb(0); obj(2); shot("34_estante"); Q.append("drain")
verb(1); obj(3); shot("35_osmar"); Q.append("drain")
verb(7); obj(7); Q.append("drain"); shot("36_quintal")
verb(0); obj(1); shot("37_balde"); Q.append("drain")
verb(1); obj(2); shot("38_vizinho"); Q.append("drain")
verb(1); obj(0); shot("39_iracema"); Q.append("drain")
verb(7); obj(8); Q.append("drain"); shot("40_rod_nit")
verb(1); obj(1); shot("41_jornaleiro"); Q.append("drain")
verb(7); obj(9); Q.append("drain"); shot("42_bar")
verb(1); obj(0); shot("43_conceicao"); Q.append("drain")
verb(7); obj(10); Q.append("drain"); shot("44_armarinho")
verb(1); obj(0); shot("45_ivone"); Q.append("drain")
verb(7); obj(11); Q.append("drain"); shot("46_fluscop")
verb(1); obj(0); shot("47_rubens"); Q.append("drain")
verb(4); obj(1); shot("48_valvulas"); Q.append("drain")
verb(7); obj(12); Q.append("drain"); shot("49_andrade")
verb(0); obj(0); shot("50_trilha"); Q.append("drain")
verb(7); obj(6); Q.append("drain"); verb(1); obj(3); shot("51_atafona"); Q.append("drain")
verb(8); shot("52_caderno"); Q.append("drain")
verb(7); shot("53_mapa_c2"); obj(13); shot("54_fim")
Q.append("exit")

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
array set K {up {8 0x20} down {8 0x40} left {8 0x10} right {8 0x80} space {8 0x01}}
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
  if {$op eq "sleep"} { set Q [lrange $Q 1 end]; after time 1.5 tstep; return }
  if {$op eq "drain"} {
    set w [peek %(waiting)d]
    if {$w == 1} { press 8 0x01; after time 0.3 tstep } elseif {$w == 2} { set Q [lrange $Q 1 end]; after time 0.1 tstep } else { after time 0.1 tstep }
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
after time 5 tstep
after time 1400 exit
''' % dict(q=" ".join("{%s}" % c for c in Q), out=out, **A)
open(sys.argv[1], "w").write(tcl)
