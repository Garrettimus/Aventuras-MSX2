# Simula, no openMSX com C-BIOS, o ambiente do Disk BASIC depois de BLOAD"BOOT.BIN",R:
# RAM nas páginas 2 e 3, RAMAD1, HIMEM e a BDOS em 0xF37D (funções FCB do DOS 1),
# atendida aqui em Tcl com os arquivos da pasta DISKDIR.
set DMA 0x80
set TXTN 0
array set FH {}
proc rd8 {a} { return [debug read memory $a] }
proc rd16 {a} { return [expr {[debug read memory $a] | ([debug read memory [expr {$a+1}]] << 8)}] }
proc wr8 {a v} { debug write memory $a [expr {$v & 0xFF}] }
proc wr16 {a v} { wr8 $a $v; wr8 [expr {$a+1}] [expr {$v >> 8}] }
proc fcbname {f} {
  set n ""; set e ""
  for {set i 1} {$i <= 8} {incr i} { append n [format %c [rd8 [expr {$f+$i}]]] }
  for {set i 9} {$i <= 11} {incr i} { append e [format %c [rd8 [expr {$f+$i}]]] }
  return "[string trim $n].[string trim $e]"
}
proc fsize {p} { if {[file exists $p]} { return [file size $p] } { return 0 } }
proc setsize {f s} { for {set i 0} {$i < 4} {incr i} { wr8 [expr {$f+16+$i}] [expr {($s >> (8*$i)) & 0xFF}] } }
proc rrec {f rs} {
  set r [expr {[rd8 [expr {$f+33}]] | ([rd8 [expr {$f+34}]]<<8) | ([rd8 [expr {$f+35}]]<<16)}]
  if {$rs < 64} { set r [expr {$r | ([rd8 [expr {$f+36}]]<<24)}] }
  return $r
}
proc setrrec {f v} { for {set i 0} {$i < 4} {incr i} { wr8 [expr {$f+33+$i}] [expr {($v >> (8*$i)) & 0xFF}] } }
proc bdos {} {
  global DMA DISKDIR LOG
  set c [expr {[reg bc] & 0xFF}]; set de [reg de]; set hl [reg hl]; set a 0
  set path [file join $DISKDIR [fcbname $de]]
  switch -- $c {
    26 { set DMA $de }
    15 { if {[file exists $path]} { for {set i 12} {$i < 33} {incr i} { wr8 [expr {$de+$i}] 0 }; wr16 [expr {$de+14}] 128; setsize $de [file size $path] } else { set a 255 } }
    22 { close [open $path w]; for {set i 12} {$i < 33} {incr i} { wr8 [expr {$de+$i}] 0 }; wr16 [expr {$de+14}] 128; setsize $de 0 }
    16 { }
    39 {
      global TXTN; if {[fcbname $de] eq "TEXTOS.DAT"} { incr TXTN; if {$TXTN == 12 && [info procs dump] ne ""} { dump 00_carga } }
      set rs [rd16 [expr {$de+14}]]; set r [rrec $de $rs]
      set fh [open $path rb]; seek $fh [expr {$r*$rs}]; set data [read $fh [expr {$hl*$rs}]]; close $fh
      set got [string length $data]; set recs [expr {($got + $rs - 1) / $rs}]
      if {$got} { debug write_block memory $DMA $data }
      setrrec $de [expr {$r + $recs}]
      set a [expr {$recs == $hl ? 0 : 1}]; set hl $recs
    }
    38 {
      set rs [rd16 [expr {$de+14}]]; set r [rrec $de $rs]
      set data [debug read_block memory $DMA [expr {$hl*$rs}]]
      set fh [open $path r+b]; seek $fh [expr {$r*$rs}]; puts -nonewline $fh $data; close $fh
      setsize $de [file size $path]; setrrec $de [expr {$r + $hl}]
    }
    default { set a 255 }
  }
  if {[info exists LOG]} { set g [open $LOG a]; puts $g "bdos c=$c [fcbname $de] hl=[reg hl] -> a=$a hl=$hl"; close $g }
  reg af [expr {($a << 8) | ([reg af] & 0xFF)}]
  reg hl $hl
  set sp [reg sp]; reg pc [rd16 $sp]; reg sp [expr {$sp + 2}]
}
proc disk_boot {} {
  global DISKDIR
  # páginas 2 e 3 = RAM (slot 3-2), como no Disk BASIC; página 1 continua ROM
  debug write ioports 0xA8 0xF0
  debug write memory 0xFFFF 0xA8
  wr8 0xFCC8 0xA8
  wr8 0xF341 0x8B; wr8 0xF342 0x8B; wr8 0xF343 0x8B; wr8 0xF344 0x8B
  wr16 0xFC4A 0xDC00
  wr8 0xF37D 0xC9
  debug set_bp 0xF37D {} bdos
  set fh [open [file join $DISKDIR BOOT.BIN] rb]; set b [read $fh]; close $fh
  debug write_block memory 0xC800 [string range $b 7 end]
  reg sp 0xDC00
  reg pc 0xC800
}
