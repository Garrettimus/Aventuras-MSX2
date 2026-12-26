
set throttle off
set save_settings_on_exit off
proc dump {n} {
  set f [open test/pw/$n.bin w]; fconfigure $f -translation binary
  puts -nonewline $f [debug read_block {physical VRAM} 0 32768]
  puts -nonewline $f [debug read_block {VDP palette} 0 32]; close $f
  set g [open test/pw/state.txt a]
  puts $g "$n room=[peek 49258] notas=[peek 49257] esperando=[peek 49171]"; close $g
}
after time 6.15 {keymatrixdown 8 0x40; after time 0.08 {keymatrixup 8 0x40}}
after time 6.80 {keymatrixdown 8 0x01; after time 0.08 {keymatrixup 8 0x01}}
after time 8.45 {keymatrixdown 5 0x20; after time 0.08 {keymatrixup 5 0x20}}
after time 8.85 {keymatrixdown 5 0x20; after time 0.08 {keymatrixup 5 0x20}}
after time 9.25 {keymatrixdown 5 0x20; after time 0.08 {keymatrixup 5 0x20}}
after time 9.65 {keymatrixdown 5 0x20; after time 0.08 {keymatrixup 5 0x20}}
after time 10.05 {keymatrixdown 5 0x20; after time 0.08 {keymatrixup 5 0x20}}
after time 10.45 {keymatrixdown 5 0x20; after time 0.08 {keymatrixup 5 0x20}}
after time 10.85 {keymatrixdown 8 0x01; after time 0.08 {keymatrixup 8 0x01}}
after time 12.00 {dump pw_errada}
after time 12.15 {keymatrixdown 8 0x10; after time 0.08 {keymatrixup 8 0x10}}
after time 12.30 {keymatrixdown 8 0x10; after time 0.08 {keymatrixup 8 0x10}}
after time 12.45 {keymatrixdown 8 0x10; after time 0.08 {keymatrixup 8 0x10}}
after time 12.60 {keymatrixdown 8 0x10; after time 0.08 {keymatrixup 8 0x10}}
after time 12.75 {keymatrixdown 8 0x10; after time 0.08 {keymatrixup 8 0x10}}
after time 13.40 {keymatrixdown 5 0x08; after time 0.08 {keymatrixup 5 0x08}}
after time 13.80 {keymatrixdown 3 0x40; after time 0.08 {keymatrixup 3 0x40}}
after time 14.20 {keymatrixdown 4 0x08; after time 0.08 {keymatrixup 4 0x08}}
after time 14.60 {keymatrixdown 5 0x02; after time 0.08 {keymatrixup 5 0x02}}
after time 15.00 {keymatrixdown 3 0x04; after time 0.08 {keymatrixup 3 0x04}}
after time 15.40 {keymatrixdown 4 0x04; after time 0.08 {keymatrixup 4 0x04}}
after time 15.80 {dump pw_digitada}
after time 15.95 {keymatrixdown 8 0x01; after time 0.08 {keymatrixup 8 0x01}}
after time 19.10 {dump pw_capitulo}
after time 19.25 {keymatrixdown 8 0x01; after time 0.08 {keymatrixup 8 0x01}}
after time 21.40 {dump pw_senha_msg}
after time 21.55 {keymatrixdown 8 0x01; after time 0.08 {keymatrixup 8 0x01}}
after time 23.70 {dump pw_pag0}
after time 23.85 {keymatrixdown 8 0x01; after time 0.08 {keymatrixup 8 0x01}}
after time 26.00 {dump pw_pag1}
after time 26.15 {keymatrixdown 8 0x01; after time 0.08 {keymatrixup 8 0x01}}
after time 28.30 {dump pw_pag2}
after time 28.45 {keymatrixdown 8 0x01; after time 0.08 {keymatrixup 8 0x01}}
after time 30.60 {dump pw_pag3}
after time 30.75 {dump pw_sala}
after time 30.90 exit
