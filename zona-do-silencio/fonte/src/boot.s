; BOOT.BIN — carregador da versão em disquete (BLOAD"BOOT.BIN",R a partir do AUTOEXEC.BAS).
; Põe a RAM na página 1, carrega GAME.BIN (0x4000) e TABLES.BIN (0x8000) e salta para 0x4000.
	.module boot
BDOS   = 0xF37D
ENASLT = 0x0024
CHPUT  = 0x00A2
RAMAD1 = 0xF342
HIMEM  = 0xFC4A
EXPTBL = 0xFCC1

	.area _BOOT (ABS)
	.org 0xC800
start:
	ld hl, (HIMEM)
	ld a, h
	cp #0xD0
	jr nc, mem_ok
	ld hl, #msg_mem
	jp puts
mem_ok:
	ld hl, #msg_load
	call puts
	; GAME.BIN em 0x8000 e cópia para a página 1 (a BDOS não grava na página 1)
	ld hl, #fcb_game
	call load
	jr c, err
	ld a, (RAMAD1)
	ld h, #0x40
	call ENASLT
	ei
	ld bc, (count)
	ld hl, #0x8000
	ld de, #0x4000
	ldir
	ld hl, #fcb_tab
	call load
	jr c, err
	jp 0x4000
err:
	ld a, (EXPTBL)
	ld h, #0x40
	call ENASLT
	ei
	ld hl, #msg_err
	jp puts

; HL = FCB. Abre e lê até 16 KB para 0x8000. Carry em caso de erro; (count) = bytes lidos.
load:
	ld (fcb), hl
	ex de, hl
	ld c, #0x0F
	call BDOS
	or a
	scf
	ret nz
	ld de, #0x8000
	ld c, #0x1A
	call BDOS
	ld ix, (fcb)
	ld 14(ix), #1
	ld 15(ix), #0
	xor a
	ld 33(ix), a
	ld 34(ix), a
	ld 35(ix), a
	ld 36(ix), a
	ld de, (fcb)
	ld hl, #0x4000
	ld c, #0x27
	call BDOS
	ld (count), hl
	ld a, h
	or l
	scf
	ret z
	or a
	ret

puts:
	ld a, (hl)
	or a
	ret z
	call CHPUT
	inc hl
	jr puts

fcb:	.dw 0
count:	.dw 0
fcb_game:
	.db 0
	.ascii "GAME    BIN"
	.ds 25
fcb_tab:
	.db 0
	.ascii "TABLES  BIN"
	.ds 25
msg_load:
	.ascii "Carregando..."
	.db 13, 10, 0
msg_err:
	.ascii "Erro ao ler o disquete."
	.db 13, 10, 0
msg_mem:
	.ascii "Pouca memoria. Desligue e religue"
	.db 13, 10
	.ascii "segurando CTRL (desativa o drive B)."
	.db 13, 10, 0
