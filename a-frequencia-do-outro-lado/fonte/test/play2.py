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
shot("01_prologo"); page(); page(); page(); shot("01_prologo_tags"); 
Q.append("drain"); shot("02_tela")
key("down"); key("down"); shot("03_seta_verbos")
key("up"); key("up"); key("right"); shot("04_aqui_ha"); key("down"); key("down"); shot("05_seta_janela"); key("left")
verb(0); obj(0); shot("06_examinar_parede"); Q.append("drain")
verb(4); obj(0); shot("07_ficha1"); page(); shot("07_ficha1_msg"); Q.append("drain")
verb(1); obj(5); shot("08_morador"); Q.append("drain")
verb(6); shot("09_inventario"); obj(1); shot("09_camera"); Q.append("drain")
verb(3); shot("10_usar_o_que"); obj(1); shot("10_em_que"); obj(0); shot("10_foto"); Q.append("drain")
verb(0); obj(1); shot("11_abertura"); page(); shot("11_abertura_2"); Q.append("drain")
verb(5); shot("12_para_onde"); obj(0); shot("13_interior"); Q.append("drain"); shot("13_interior_lista")
verb(0); obj(0); shot("14_local"); Q.append("drain")
verb(4); obj(0); shot("15_ficha2"); page(); shot("15_msg"); Q.append("drain")
verb(4); obj(5); shot("15_relato"); page(); shot("15_relato_msg"); Q.append("drain")
verb(8); shot("16_caderno"); Q.append("drain")
verb(7); shot("17_mapa"); obj(1); shot("20_cap2_titulo"); Q.append("drain"); shot("21_rua57")
verb(0); obj(0); shot("22_tapumes"); Q.append("drain")
verb(4); obj(1); shot("23_casa_bloqueada"); Q.append("drain")
verb(4); obj(0); shot("24_ficha3"); Q.append("drain")
verb(1); obj(2); shot("25_vizinha"); page(); shot("25_vizinha_2"); Q.append("drain")
verb(4); obj(1); shot("26_ficha4"); page(); shot("26_ficha4_p2"); page(); sleep(); shot("27_involucro"); Q.append("drain"); shot("28_rua57_depois")
verb(8); shot("29_caderno"); Q.append("drain")
verb(7); shot("30_mapa"); obj(2); shot("32_cap3"); Q.append("drain"); shot("33_rua26a")
verb(0); obj(2); shot("34_tecnicos"); Q.append("drain")
verb(1); obj(4); shot("35_bar"); Q.append("drain")
verb(0); obj(5); shot("35_placa"); Q.append("drain")
verb(4); obj(0); shot("36_ficha5"); page(); page(); sleep(); shot("36_brilho"); Q.append("drain")
verb(7); shot("37_mapa"); obj(0); shot("38_redacao"); Q.append("drain"); shot("38_redacao_lista")
verb(3); obj(0); obj(1); shot("39_maquina_antes"); Q.append("drain")
verb(4); obj(2); shot("40_ficha6"); page(); page(); sleep(); shot("40_encerramento"); Q.append("drain")
verb(0); obj(3); shot("41_mapa_parede"); Q.append("drain")
verb(8); shot("42_caderno"); page(); shot("42_caderno_p2"); page(); shot("42_caderno_p3"); Q.append("drain")
verb(7); shot("43_mapa"); obj(4); shot("50_cap4"); Q.append("drain"); shot("51_p19")
verb(4); obj(1); shot("52_viaja"); Q.append("drain")
verb(4); obj(0); shot("53_ficha7"); Q.append("drain")
verb(7); shot("54_mapa"); obj(5); shot("55_rua6"); Q.append("drain"); shot("55_rua6_lista")
verb(4); obj(0); shot("56_ficha8"); Q.append("drain")
verb(7); obj(0); Q.append("drain")
verb(4); obj(2); shot("57_ficha9"); Q.append("drain")
verb(7); shot("58_mapa"); obj(7); shot("60_cap5"); Q.append("drain"); shot("61_visa")
verb(4); obj(0); shot("62_bloq"); Q.append("drain")
verb(4); obj(1); shot("63_ficha10"); page(); page(); sleep(); shot("63_sacola"); Q.append("drain")
verb(4); obj(2); shot("64_ficha12"); Q.append("drain")
verb(4); obj(0); shot("65_ficha11"); Q.append("drain")
verb(8); shot("66_caderno"); Q.append("drain")
verb(7); shot("67_mapa"); obj(8); shot("70_cap6"); Q.append("drain"); shot("71_estadio")
verb(1); obj(3); shot("72_senhora"); Q.append("drain")
verb(4); obj(0); shot("73_ficha13"); Q.append("drain")
verb(4); obj(1); shot("74_ficha14"); Q.append("drain")
verb(7); shot("75_mapa"); obj(9); shot("76_demol"); Q.append("drain"); shot("76_demol_lista")
verb(4); obj(0); shot("77_ficha15"); Q.append("drain")
verb(4); obj(2); shot("78_ficha16"); Q.append("drain")
verb(7); shot("79_mapa"); obj(10); shot("90_cap7"); Q.append("drain"); shot("91_abadia")
verb(4); obj(0); shot("92_ficha17"); Q.append("drain")
verb(7); shot("93_mapa"); obj(11); shot("94_red97"); Q.append("drain")
verb(4); obj(0); shot("95_ficha18"); Q.append("drain")
verb(4); obj(2); shot("96_ficha19"); Q.append("drain")
verb(4); obj(3); shot("97_ficha20"); Q.append("drain")
verb(3); obj(0); obj(1); shot("98_relatorio"); page(); sleep(); shot("98_final_txt"); page(); page(); page(); page(); page(); sleep(); shot("99_memoria"); Q.append("drain"); shot("99_titulo")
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
