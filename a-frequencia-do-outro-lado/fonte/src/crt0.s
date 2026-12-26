; crt0 da versão em disquete. O carregador (BOOT.BIN) já pôs a RAM na página 1,
; copiou GAME.BIN para 0x4000 e TABLES.BIN para 0x8000.
	.module crt0
	.globl	_main
	.globl	l__INITIALIZER
	.globl	s__INITIALIZER
	.globl	s__INITIALIZED

HIMEM = 0xFC4A

	.area _HEADER (ABS)
	.org 0x4000
init:
	di
	ld sp, (HIMEM)
	; zera a RAM de trabalho 0xC000-0xC7FF
	ld hl, #0xC000
	ld de, #0xC001
	ld bc, #0x07FF
	ld (hl), #0
	ldir
	ld bc, #l__INITIALIZER
	ld a, b
	or c
	jr z, 1$
	ld de, #s__INITIALIZED
	ld hl, #s__INITIALIZER
	ldir
1$:
	ei
	call _main
2$:
	jr 2$

	.area _HOME
	.area _CODE
	.area _INITIALIZER
	.area _GSINIT
	.area _GSFINAL
	.area _TABLES
	.area _DATA
	.area _INITIALIZED
	.area _BSEG
	.area _BSS
	.area _HEAP
