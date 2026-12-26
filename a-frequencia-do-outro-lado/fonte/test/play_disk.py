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
key("esc"); shot("15b_menu"); raw("space"); shot("15c_salvo"); Q.append("drain")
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
verb(7); shot("29_mapa_c1"); obj(5); shot("30_cap2"); page(); shot("30_cap2b"); Q.append("drain"); shot("31_rod_campos")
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
verb(7); shot("53_mapa_c2"); obj(13); Q.append("drain"); shot("54_atafona")

# ---- capítulos 3 a 5: índices calculados pelo simulador da lógica
sys.path.insert(0, "test"); from sim import Sim
S = Sim(Q); S.replay()
assert S.room == "ATAFONA", S.room
def st(n): shot(n)
S.do("EXAMINAR", "FAROL"); S.do("EXAMINAR", "LUGAR", "PRAIA"); st("55_lugar")
S.do("CONVERSAR", "NELSON", "NELSON"); st("56_nelson")
S.go("RAD", "RADIO"); st("57_radio")
S.do("CONVERSAR", "BRAS", "ANTENA"); S.do("CONVERSAR", "JIPE", "MOURA"); st("58_moura")
S.go("OFN", "OFICINA_N"); st("59_oficina_noite")
S.do("CONVERSAR", "OSMAR", "CODIGOS"); S.do("EXAMINAR", "GAVETA", "FITAS"); st("60_fitas")
S.inv("ROLOS"); S.use("ROLOS", "GRAVADOR", "VOZES"); st("61_vozes")
S.do("EXAMINAR", "CAIXA", "ENVELOPE"); st("62_envelope")
S.go("VID", "CASA_VIDAL"); st("63_vidal")
S.do("EXAMINAR", "FOTO"); S.do("CONVERSAR", "VIDAL", "VIDAL"); st("64_vidal2")
S.go("SAM", "CONSULT"); st("65_consultorio")
S.do("CONVERSAR", "SAMPAIO", "CARTA"); st("66_carta")
S.go("FAR", "FARMACIA"); st("67_farmacia")
S.do("CONVERSAR", "TEODORO", "CAPSULAS"); S.do("CONSULTAR", "LIVRO", "RECEITA"); st("68_receita")
S.go("DP2", "DELEG2"); st("69_deleg2")
S.do("CONVERSAR", "PAIVA", "PAIVA"); S.do("EXAMINAR", "JORNAIS"); st("70_paiva")
S.go("TER", "TERRENO"); st("71_terreno")
S.use("CAMERA", "GAROTOS", "GAROTOS"); S.do("EXAMINAR", "BARRACO", "GERADOR"); st("72_gerador")
S.inv("GERADOR")
S.go("OFN", "OFICINA_N"); S.do("PEGAR", "CAIXA", "VALVULA"); st("73_valvula")
S.go("ANN", "ANDRADE_N"); st("74_andrade_noite")
S.do("EXAMINAR", "TRILHA"); S.do("IR", "TRILHA"); assert S.room == "CLAREIRA_N"; st("75_clareira_noite")
S.do("CONVERSAR", "LANTERNAS", "LANTERNAS")
S.use("GERADOR", "CONTORNOS", "LIGOU"); st("76_gerador_ligado")
S.use("GRAVADOR", "CONTORNOS", "VOZ"); st("77_voz")
S.go("RDN", "REDACAO_N"); st("78_redacao_noite")
S.do("EXAMINAR", "OFICIAL"); S.do("EXAMINAR", "MATERIA")
Q.append("key esc"); shot("79_menu"); Q.append("raw space"); shot("79b_salvo"); Q.append("drain")
S.verb_mode = None
S.use("CADERNO", "MATERIA"); assert S.ended == "MATERIA", S.log[-1]
Q.pop()   # sem drain: capturar as páginas do final
for i in range(14): shot("80_fim_%02d" % i); page()
shot("81_depois"); Q.append("drain"); shot("82_reinicio")
for r in S.log[-6:]: print(r)
print("flags:", len(S.flags), "notas:", len(S.notes), "de", len(S.__class__.__dict__) and len(__import__("sim").cap.NOTES))
Q.append("exit")
if len(sys.argv) > 3 and sys.argv[3] == "carregar":
    Q = []
    shot("L0_titulo"); raw("down"); raw("space"); Q.append("drain"); shot("L1_carregado")
    verb(8); shot("L2_caderno"); Q.append("drain")
    Q.append("exit")
if len(sys.argv) > 3 and sys.argv[3] == "musica":
    Q = ["rec", "wait", "shot T0", "wait", "shot T1", "wait", "shot T2", "wait", "shot T3", "recstop"]
    raw("space"); Q.append("drain"); shot("T4_jogo")
    Q.append("exit")
if len(sys.argv) > 3 and sys.argv[3] == "final":
    Q = []
    shot("L0_titulo"); raw("down"); raw("space"); Q.append("drain"); shot("L1_carregado")
    verb(3); obj(0); obj(0); shot("L2_oficial")
    for i in range(12): page()
    shot("L3_depois"); Q.append("drain"); shot("L4_reinicio")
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
  if {$op eq "rec"} { set Q [lrange $Q 1 end]; record start -audioonly -doublesize %(out)s/musica.wav; after time 0.1 tstep; return }
  if {$op eq "recstop"} { set Q [lrange $Q 1 end]; record stop; after time 0.1 tstep; return }
  if {$op eq "wait"} { set Q [lrange $Q 1 end]; after time 4.2 tstep; return }
  if {$op eq "raw"} { set Q [lrange $Q 1 end]; press {*}$K([lindex $c 1]); after time 0.6 tstep; return }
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
source test/bdos.tcl
set DISKDIR build/disk
set LOG %(out)s/bdos.log
after time 3 disk_boot
after time 6 tstep
after time 4000 exit
''' % dict(q=" ".join("{%s}" % c for c in Q), out=out, **A)
open(sys.argv[1], "w").write(tcl)
