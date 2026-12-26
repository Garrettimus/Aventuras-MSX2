
set throttle off
set save_settings_on_exit off
set Q {{shot 00_titulo} {page} {page} {page} {page} {page} {page} {page} {page} {drain} {shot 01_encosta} {verb 0} {obj 0} {shot 02_trilha} {drain} {verb 1} {obj 2} {shot 03_celso} {drain} {verb 5} {shot 04_ir} {obj 0} {drain} {shot 05_clareira} {verb 1} {obj 2} {shot 06_policial_cedo} {drain} {verb 0} {obj 0} {shot 07_lonas} {drain} {verb 0} {obj 1} {shot 08_esteira} {drain} {verb 3} {obj 1} {obj 1} {shot 09_foto} {drain} {verb 0} {obj 3} {shot 10_boavista} {drain} {verb 1} {obj 2} {shot 11_ident} {page} {shot 11_ident2} {drain} {verb 7} {shot 12_mapa} {obj 1} {drain} {shot 13_redacao} {verb 1} {obj 0} {shot 14_otavio} {drain} {verb 1} {obj 1} {shot 15_dirce} {drain} {verb 7} {obj 2} {drain} {shot 16_iml} {verb 1} {obj 0} {shot 17_laudo} {drain} {verb 7} {obj 3} {drain} {shot 18_deleg} {verb 1} {obj 0} {shot 19_delegado_nao} {drain} {verb 7} {obj 4} {drain} {shot 20_casa} {verb 1} {obj 0} {shot 21_amelia} {drain} {verb 7} {obj 3} {drain} {verb 1} {obj 0} {shot 22_delegado_sim} {drain} {verb 0} {obj 1} {shot 23_mesa} {drain} {verb 4} {obj 1} {shot 24_ficha_obj} {drain} {verb 0} {obj 2} {shot 25_mascaras} {drain} {verb 4} {obj 3} {shot 26_bilhete} {drain} {verb 7} {obj 1} {drain} {verb 1} {obj 0} {shot 27_otavio_campos} {drain} {verb 8} {shot 28_caderno} {drain} {verb 7} {shot 29_mapa_final} {obj 5} {shot 30_fim} {exit}}
proc dump {n} {
  set f [open test/c1/$n.bin w]; fconfigure $f -translation binary
  puts -nonewline $f [debug read_block {physical VRAM} 0 32768]
  puts -nonewline $f [debug read_block {VDP palette} 0 32]; close $f
  set g [open test/c1/state.txt a]
  puts $g "$n pc=[format %04x [reg pc]] lsel=[peek 49220] room=[peek 49217] focus=[peek 49218] vsel=[peek 49219] notas=[peek 49216] esperando=[peek 49171]"
  close $g
}
proc psglog {} {
  set g [open test/c1/psg.txt a]
  puts $g "[machine_info time] r0=[debug read {PSG regs} 0] r7=[format %02x [debug read {PSG regs} 7]] r8=[debug read {PSG regs} 8]"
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
    if {[peek 49171] == 0} { after time 0.1 tstep; return }
    dump [lindex $c 1]; set Q [lrange $Q 1 end]; after time 0.05 tstep; return
  }
  if {$op eq "exit"} { exit }
  if {$op eq "sleep"} { set Q [lrange $Q 1 end]; after time 1.5 tstep; return }
  if {$op eq "drain"} {
    set w [peek 49171]
    if {$w == 1} { press 8 0x01; after time 0.3 tstep } elseif {$w == 2} { set Q [lrange $Q 1 end]; after time 0.1 tstep } else { after time 0.1 tstep }
    return
  }
  set w [peek 49171]
  if {$op eq "page"} {
    if {$w == 1} { press 8 0x01; set Q [lrange $Q 1 end]; after time 1.3 tstep } else { after time 0.1 tstep }
    return
  }
  # comandos de interface só rodam com o jogo ocioso
  if {$w == 1} { press 8 0x01; after time 0.3 tstep; return }
  if {$w != 2} { after time 0.1 tstep; return }
  set Q [lrange $Q 1 end]
  set g [open test/c1/trace.txt a]; puts $g "[machine_info time] $c w=$w focus=[peek 49218] vsel=[peek 49219] lsel=[peek 49220] pc=[format %04x [reg pc]]"; close $g
  switch $op {
    key  { press {*}$K([lindex $c 1]); after time 0.03 psglog }
    verb { poke 49218 0; poke 49219 [lindex $c 1]; press 8 0x01 }
    obj  { poke 49220 [lindex $c 1]; press 8 0x01 }
  }
  after time 0.2 tstep
}
after time 5 tstep
after time 1400 exit
