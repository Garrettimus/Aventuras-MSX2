/* Brasirooms (1986) — motor MSX2 de Césio-137, A Frequência do Outro Lado e Zona do Silêncio
 * SCREEN 5 (256x212, 16 cores). Interface tabulada à maneira de Av. Paulista:
 * lista de verbos à esquerda, lista "AQUI HÁ" à direita, seleção por setas/joystick.
 * Dados gerados por tools/build.py a partir de script/cap1.py.
 */
#include <stdint.h>
#include "tables.h"

__sfr __at 0x98 VDP0;
__sfr __at 0x99 VDP1;
__sfr __at 0x9A VDP2;
__sfr __at 0x9B VDP3;
__sfr __at 0xA0 PSGA;
__sfr __at 0xA1 PSGW;
__sfr __at 0xA2 PSGR;
__sfr __at 0xA9 PPIB;
__sfr __at 0xAA PPIC;

#define DI __asm__("di")
#define EI __asm__("ei")
#define HALT __asm__("halt")

#define NONE 0xFF
#define ROOM_INV 0xFE
/* códigos de verbo do roteiro */
#define V_IR 0
#define V_EXAMINAR 1
#define V_USAR 4
#define V_ENTRAR 9

/* layout */
#define SCENE_Y 10
#define SCENE_H 120
#define LOW_Y 131
#define LOW_H 81
#define LIST_X 82
#define C_BG 2
#define C_BOX 1
#define C_TEXT 15

/* teclas: bits de evento */
#define K_UP 1
#define K_DOWN 2
#define K_LEFT 4
#define K_RIGHT 8
#define K_FIRE 16
#define K_BACK 32

/* ------------------------------------------------------------------ VDP */
static void vreg(uint8_t r, uint8_t v) { DI; VDP1 = v; VDP1 = r | 0x80; EI; }

static void vaddr(uint16_t a) {  /* chamar com DI */
    VDP1 = (uint8_t)(a >> 14); VDP1 = 0x8E;
    VDP1 = (uint8_t)a; VDP1 = ((uint8_t)(a >> 8) & 0x3F) | 0x40;
}

static void vdp_wait(void) {
    uint8_t s;
    do {
        DI; VDP1 = 2; VDP1 = 0x8F; s = VDP1; VDP1 = 0; VDP1 = 0x8F; EI;
    } while (s & 1);
}

static void vfill(uint8_t x, uint16_t y, uint16_t w, uint8_t h, uint8_t c) {
    vdp_wait();
    DI;
    VDP1 = 36; VDP1 = 0x91;
    VDP3 = x; VDP3 = 0; VDP3 = (uint8_t)y; VDP3 = (uint8_t)(y >> 8);
    VDP3 = (uint8_t)w; VDP3 = (uint8_t)(w >> 8); VDP3 = h; VDP3 = 0;
    VDP3 = (c << 4) | c; VDP3 = 0; VDP3 = 0xC0;
    EI;
    vdp_wait();
}

static void vcopy(uint16_t sy, uint16_t dy, uint8_t h) {
    vdp_wait();
    DI;
    VDP1 = 32; VDP1 = 0x91;
    VDP3 = 0; VDP3 = 0; VDP3 = (uint8_t)sy; VDP3 = (uint8_t)(sy >> 8);
    VDP3 = 0; VDP3 = 0; VDP3 = (uint8_t)dy; VDP3 = (uint8_t)(dy >> 8);
    VDP3 = 0; VDP3 = 1; VDP3 = h; VDP3 = 0;
    VDP3 = 0; VDP3 = 0; VDP3 = 0xD0;
    EI;
    vdp_wait();
}

/* caixa com moldura */
static void box(uint8_t x, uint8_t y, uint16_t w, uint8_t h, uint8_t frame) {
    vfill(x, y, w, h, frame);
    vfill(x + 2, y + 2, w - 4, h - 4, C_BOX);
}

/* ---------------------------------------------------------------- disco (BDOS do Disk BASIC)
 * Buffers fixos na página 2, depois das tabelas: */
#define TBUF ((uint8_t *)0xB000)   /* texto paginado (2 KB) */
#define SBUF ((uint8_t *)0xB800)   /* texto curto (256 B) */
#define DBUF ((uint8_t *)0xB900)   /* leitura de disco (1 KB) */
#define STUB ((uint8_t *)0xC6F0)   /* tratadores de erro de disco, na página 3 */

uint8_t bd_c, bd_a, in_disk;
uint16_t bd_de, bd_hl, bd_sp;
uint8_t fcb_s[37], fcb_v[37];

/* Chama a BDOS (0xF37D). Em erro de disco o tratador aborta e volta daqui com bd_a = 0xFF. */
/* A BDOS real não preserva IX/IY, e o SDCC usa IX como ponteiro de quadro. */
extern void bdos_tail(void);
static void bdos_call(void) __naked {
    __asm
        push ix
        push iy
        ld (_bd_sp), sp
        ld a, #1
        ld (_in_disk), a
        ld a, (_bd_c)
        ld c, a
        ld de, (_bd_de)
        ld hl, (_bd_hl)
        call 0xF37D
        ld (_bd_a), a
        ld (_bd_hl), hl
        xor a
        ld (_in_disk), a
    _bdos_tail::
        pop iy
        pop ix
        ret
    __endasm;
}

static void put16(uint8_t *p, uint16_t v) { p[0] = (uint8_t)v; p[1] = v >> 8; }

/* Tratadores na página 3: durante a BDOS a ROM de disco ocupa a página 1. */
static void install_disk_stubs(void) {
    uint8_t *p = STUB;
    p[0] = 0x0E; p[1] = 2; p[2] = 0xC9;                 /* 0xC6F0: ld c,2 (abortar); ret */
    put16(STUB + 8, 0xC6F0); put16(STUB + 10, 0xC700);  /* 0xC6F8/0xC6FA: ponteiros */
    p = STUB + 16;                                      /* 0xC700: rotina de abortar */
    p[0] = 0xED; p[1] = 0x7B; put16(p + 2, (uint16_t)&bd_sp);   /* ld sp,(bd_sp) */
    p[4] = 0x3A; put16(p + 5, 0xF342);                  /* ld a,(RAMAD1) */
    p[7] = 0x26; p[8] = 0x40;                           /* ld h,0x40 */
    p[9] = 0xCD; put16(p + 10, 0x0024);                 /* call ENASLT */
    p[12] = 0xAF; p[13] = 0x32; put16(p + 14, (uint16_t)&in_disk);
    p[16] = 0xFB;                                       /* ei */
    p[17] = 0x3E; p[18] = 0xFF; p[19] = 0x32; put16(p + 20, (uint16_t)&bd_a);
    p[22] = 0x21; p[23] = 0; p[24] = 0; p[25] = 0x22; put16(p + 26, (uint16_t)&bd_hl);
    p[28] = 0xC3; put16(p + 29, (uint16_t)bdos_tail);   /* jp bdos_tail (repõe IY/IX) */
    DI;
    *(volatile uint16_t *)0xF323 = 0xC6F8;              /* DISKVE */
    *(volatile uint16_t *)0xF325 = 0xC6FA;              /* BREAKV */
    EI;
}

static void fcb_init(uint8_t *f, const char *name) {
    uint8_t i;
    for (i = 0; i < 37; i++) f[i] = 0;
    for (i = 0; i < 11; i++) f[i + 1] = name[i];
}
static void f_seek(uint8_t *f, uint8_t hi, uint16_t lo) { f[33] = (uint8_t)lo; f[34] = lo >> 8; f[35] = hi; f[36] = 0; }
static uint8_t f_open(uint8_t *f) {
    bd_c = 0x0F; bd_de = (uint16_t)f; bdos_call();
    if (bd_a) return 0;
    f[14] = 1; f[15] = 0; f_seek(f, 0, 0);
    return 1;
}
static void f_dma(uint8_t *d) { bd_c = 0x1A; bd_de = (uint16_t)d; bdos_call(); }
static uint16_t f_read(uint8_t *f, uint8_t *dst, uint16_t n) {
    f_dma(dst);
    bd_c = 0x27; bd_de = (uint16_t)f; bd_hl = n; bdos_call();
    return bd_a == 0xFF ? 0 : bd_hl;
}

/* endereço de VRAM de 17 bits (banco = bit 16) */
static void vaddr17(uint8_t bank, uint16_t a, uint8_t wr) {  /* chamar com DI */
    VDP1 = (bank << 2) | (uint8_t)(a >> 14); VDP1 = 0x8E;
    VDP1 = (uint8_t)a; VDP1 = ((uint8_t)(a >> 8) & 0x3F) | (wr ? 0x40 : 0);
}

/* Copia um texto da VRAM para a RAM (até o zero, no máximo max-1 bytes). */
static void vread_str(uint16_t sid, uint8_t *dst, uint16_t max) {
    uint8_t c;
    DI;
    vaddr17(str_bank[sid], str_off[sid], 0);
    do { c = VDP0; *dst++ = c; } while (c && --max > 1);
    if (c) *dst = 0;
    EI;
}

/* ---------------------------------------------------------------- texto */
static uint8_t pairs[4];
static uint8_t base_fg, base_bg;
static const uint8_t tagcol[6] = {0, 0, 14, 10, 12, 7};

static void colors(uint8_t f, uint8_t b) {
    pairs[0] = (b << 4) | b; pairs[1] = (b << 4) | f;
    pairs[2] = (f << 4) | b; pairs[3] = (f << 4) | f;
}
static void text_colors(uint8_t f, uint8_t b) { base_fg = f; base_bg = b; colors(f, b); }

static void glyph(uint8_t x, uint8_t y, uint8_t code) {
    const uint8_t *p = font + (uint16_t)(code - 0x20) * 8;
    uint16_t a = ((uint16_t)y << 7) + (x >> 1);
    uint8_t r, v;
    DI;
    for (r = 0; r < 8; r++) {
        vaddr(a);
        v = *p++;
        VDP0 = pairs[v >> 4]; VDP0 = pairs[(v >> 2) & 3]; VDP0 = pairs[v & 3];
        a += 128;
    }
    EI;
}

static const uint8_t *tp;

static void text_open(uint16_t sid) { vread_str(sid, TBUF, 2048); tp = TBUF; }

/* Desenha até fim/quebra de página. Devolve 1 se houver mais. */
static uint8_t draw_page(uint8_t x0, uint8_t y, uint8_t maxl) {
    uint8_t x = x0, c, lines = 1;
    colors(base_fg, base_bg);
    for (;;) {
        c = *tp++;
        if (c == 0) { tp--; return 0; }
        if (c == 0x0C) return 1;
        if (c == 0x0A) {
            if (++lines > maxl) return 1;
            x = x0; y += 8; continue;
        }
        if (c < 6) { colors(c == 1 ? base_fg : tagcol[c], base_bg); continue; }
        if (x <= 250) glyph(x, y, c);
        x += 6;
    }
}

static uint8_t text_at(uint16_t sid, uint8_t x, uint8_t y) {
    uint8_t c;
    const uint8_t *q = SBUF;
    vread_str(sid, SBUF, 256);
    colors(base_fg, base_bg);
    while ((c = *q++) != 0) {
        if (c < 6) { colors(c == 1 ? base_fg : tagcol[c], base_bg); continue; }
        if (c < 0x20) continue;
        if (x <= 250) glyph(x, y, c);
        x += 6;
    }
    return x;
}

static uint8_t str_len(uint16_t sid) {
    const uint8_t *p = SBUF;
    uint8_t n = 0, c;
    vread_str(sid, SBUF, 256);
    while ((c = *p++) != 0) if (c >= 0x20) n++;
    return n;
}

static void text_center(uint16_t sid, uint8_t y) {
    uint8_t n = str_len(sid);
    text_at(sid, (uint8_t)((256 - n * 6) / 2) & 0xFE, y);
}

/* ---------------------------------------------------------------- entrada */
uint8_t in_prev, rep;
static uint8_t notify, top_ok;
static void notify_end(void);

/* Leitura do teclado (linhas 7 e 8) e do joystick 1. Chamada só dentro da
 * interrupção de vídeo (gancho H.TIMI), por isso não mexe em DI/EI. */
static volatile uint8_t key_latch, key_held;
static uint8_t isr_prev;
extern uint8_t sstv_on;

static uint8_t read_raw(void) {
    uint8_t k, k7, j, v, r = 0;
    PPIC = (PPIC & 0xF0) | 8; k = PPIB;
    PPIC = (PPIC & 0xF0) | 7; k7 = PPIB;
    PSGA = 15; v = PSGR; PSGW = (v & 0xBF) | 0x0F;
    PSGA = 14; j = PSGR;
    if (!(k & 0x20) || !(j & 1)) r |= K_UP;
    if (!(k & 0x40) || !(j & 2)) r |= K_DOWN;
    if (!(k & 0x10) || !(j & 4)) r |= K_LEFT;
    if (!(k & 0x80) || !(j & 8)) r |= K_RIGHT;
    if (!(k & 0x01) || !(k7 & 0x80) || !(j & 0x10)) r |= K_FIRE;
    if (!(k7 & 0x04) || !(k7 & 0x20) || !(j & 0x20)) r |= K_BACK;  /* ESC, BS, botão B */
    return r;
}

/* Gancho de interrupção: guarda os toques novos até o jogo consumi-los,
 * mesmo que o jogo esteja ocupado desenhando. */
/* ---------------------------------------------------------------- sons (PSG, canal A)
 * Cada efeito é uma lista de quadros (período baixo, período alto, volume),
 * terminada por volume 0xFF. O jogo só pede o efeito; a interrupção toca. */
#define SFX_MOVE 1
#define SFX_SEL  2
#define SFX_BACK 3
#define SFX_PAGE 4
#define SFX_NOTE 5
static const uint8_t sfx_data[] = {
    /* 0  MOVE: tique curto */
    0x50,0,9, 0x50,0,5, 0,0,0xFF,
    /* 9  SEL: dois tons subindo */
    0x60,0,11, 0x60,0,9, 0x48,0,11, 0x48,0,8, 0x48,0,4, 0,0,0xFF,
    /* 27 BACK: dois tons descendo */
    0x48,0,10, 0x48,0,8, 0x70,0,10, 0x70,0,6, 0x70,0,3, 0,0,0xFF,
    /* 45 PAGE: toque grave e suave */
    0xA0,0,8, 0xB0,0,5, 0xC0,0,2, 0,0,0xFF,
    /* 57 NOTE: arpejo de três notas (anotação nova) */
    0x70,0,11, 0x70,0,10, 0x59,0,11, 0x59,0,10, 0x4B,0,11, 0x4B,0,10,
    0x4B,0,8, 0x4B,0,6, 0x4B,0,4, 0x4B,0,2, 0,0,0xFF,
};
static const uint8_t sfx_start[] = { 0, 0, 9, 27, 45, 57 };
static volatile uint8_t sfx_req;
static uint8_t sfx_pos, sfx_on;

static void sfx(uint8_t n) { sfx_req = n; }

static void sfx_tick(void) {
    const uint8_t *p;
    if (sfx_req) { sfx_pos = sfx_start[sfx_req]; sfx_req = 0; sfx_on = 1; }
    if (!sfx_on) return;
    p = sfx_data + sfx_pos;
    if (p[2] == 0xFF) { PSGA = 8; PSGW = 0; sfx_on = 0; return; }
    PSGA = 0; PSGW = p[0];
    PSGA = 1; PSGW = p[1];
    PSGA = 8; PSGW = p[2];
    sfx_pos += 3;
}

volatile uint16_t vframes;
void isr_keys(void) {
    vframes++;
    uint8_t in = read_raw();
    key_latch |= in & ~isr_prev;
    isr_prev = in;
    key_held = in;
    if (!sstv_on) sfx_tick();
}

static void install_hook(void) {
    DI;
    PSGA = 8; PSGW = 0;                   /* canal A mudo */
    PSGA = 7; PSGW = 0xBE;                /* só o tom do canal A; porta B saída */
    {   /* trampolim em 0xC720: pula o jogo durante a BDOS e encadeia o gancho antigo
         * (a ROM de disco usa H.TIMI para desligar o motor do drive) */
        uint8_t *t = (uint8_t *)0xC720, i;
        t[0] = 0x3A; put16(t + 1, (uint16_t)&in_disk);   /* ld a,(in_disk) */
        t[3] = 0xB7; t[4] = 0x20; t[5] = 3;              /* or a; jr nz,+3 */
        t[6] = 0xCD; put16(t + 7, (uint16_t)isr_keys);   /* call isr_keys */
        for (i = 0; i < 5; i++) t[9 + i] = *(volatile uint8_t *)(0xFD9F + i);
        t[14] = 0xC9;
        *(volatile uint8_t *)0xFD9F = 0xC3;              /* JP 0xC720 */
        *(volatile uint16_t *)0xFDA0 = 0xC720;
    }
    EI;
}

/* Um quadro: devolve teclas recém-pressionadas (setas com repetição). */
static uint8_t poll(void) {
    uint8_t in, ev;
    HALT;
    DI; ev = key_latch; key_latch = 0; in = key_held; EI;
    if ((in & 15) && (in & 15) == (in_prev & 15)) {
        if (++rep > 18) { rep = 14; ev |= in & 15; }
    } else rep = 0;
    in_prev = in;
    if (notify && --notify == 0) notify_end();
    return ev;
}

uint8_t waiting;   /* 1 esperando confirmação, 2 ocioso, 3 menu, 4 título (usado pelos testes) */
static void wait_fire(void) { waiting = 1; while (!(poll() & (K_FIRE | K_RIGHT | K_BACK))) ; waiting = 0; sfx(SFX_PAGE); }

/* ---------------------------------------------------------------- sprite (seta no cenário) */
static void marker(uint8_t x, uint8_t y) {
    DI;
    vaddr(0x7600);
    if (y == NONE) { VDP0 = 216; }
    else {
        VDP0 = y - 2; VDP0 = x; VDP0 = 0; VDP0 = 0;
        VDP0 = y - 2; VDP0 = x; VDP0 = 4; VDP0 = 0;
        VDP0 = 216;
    }
    EI;
}

/* ---------------------------------------------------------------- estado */
uint8_t flags[N_FLAGS];
uint8_t notes[N_NOTES], n_notes;
uint8_t room;
uint8_t focus, vsel, lsel;          /* foco: 0 verbos, 1 lista */
uint8_t lkind, ln, use_item, ltop;
uint8_t lval[32];
static uint16_t lhead;
static uint8_t restart, map_shown;

#define L_HOT 0
#define L_EXIT 1
#define L_ITEMS 2
#define L_MAP 3

#define N_VERBS 9
static const uint16_t verb_sid[N_VERBS] = {S_BTN0, S_BTN1, S_BTN2, S_BTN3, S_BTN4, S_BTN5, S_BTN6, S_BTN7, S_BTN8};
/* 0..5 = códigos do roteiro; 10 inventário, 11 mapa, 12 caderno */
static const uint8_t verb_code[N_VERBS] = {1, 2, 3, 4, 5, 0, 10, 11, 12};

/* ---------------------------------------------------------------- telas */
static void draw_top(void) {
    uint8_t x;
    top_ok = 1;
    vfill(0, 0, 256, SCENE_Y, C_BG);
    text_colors(12, C_BG);
    x = text_at(S_LOCAL, 4, 1);
    text_colors(15, C_BG);
    text_at(room_tab[room].name, x + 6, 1);
    vfill(202, 0, 54, SCENE_Y, 7);
    text_colors(notify ? 14 : 15, 7);
    text_at(notify ? S_NOTA : room_tab[room].date, 206, 1);
}

static void notify_end(void) { if (top_ok) draw_top(); }

static void set_palette(const uint8_t *p);
static void pal_default(void);
static void sstv_reveal(void);
static uint8_t pal_alt;
#define SSTV_FRAMES 15   /* lentidão da telefoto: quadros por linha (~30 s por foto a 60 Hz) */
static uint8_t seen[8];
static uint8_t load_only;   /* imagens já recebidas: ao rever, aparecem de uma vez */
static uint16_t dpos, dlen, vpos;
static uint8_t dget(void) {            /* chamar com DI; reabastece o buffer do disco */
    if (dpos == dlen) {
        EI;
        dlen = f_read(fcb_s, DBUF, 1024); dpos = 0;
        DI;
        vaddr(vpos);
        if (!dlen) return 0xFF;
    }
    return DBUF[dpos++];
}

static void load_scene(uint8_t s) {
    uint8_t c, n, v;
    f_seek(fcb_s, scene_bank[s], scene_off[s]);
    dpos = dlen = 0; vpos = 0x8000;    /* página 1, y=256 */
    DI;
    vaddr(vpos);
    for (;;) {
        c = dget();
        if (c == 0xFF) break;
        if (c & 0x80) { n = (c & 0x7F) + 2; v = dget(); vpos += n; while (n--) VDP0 = v; }
        else { n = c + 1; while (n--) { v = dget(); VDP0 = v; vpos++; } }
    }
    EI;
    if (load_only) return;
    if (scene_fx[s] == 3) { set_palette(pal_sstv); pal_alt = 1; vcopy(256, SCENE_Y, SCENE_H); return; }
    if (scene_fx[s] && !(seen[s >> 3] & (1 << (s & 7)))) {
        seen[s >> 3] |= 1 << (s & 7);
        vfill(0, SCENE_Y, 256, SCENE_H, 0);
        if (scene_fx[s] == 2) { set_palette(pal_sstv); pal_alt = 1; }
        else pal_default();
        sstv_reveal();
        return;
    }
    pal_default();
    vcopy(256, SCENE_Y, SCENE_H);
}
static void restore_scene(void) { vcopy(256, SCENE_Y, SCENE_H); map_shown = 0; }

/* ---------------------------------------------------------------- paleta e transmissão SSTV
 * scene_fx: 0 normal; 1 chega linha por linha (SSTV); 2 idem, com a paleta colorida
 * pal_sstv. A paleta colorida só troca cores que a caixa de mensagens não usa. */
static void set_palette(const uint8_t *p) {
    uint8_t i;
    DI; VDP1 = 0; VDP1 = 0x90; for (i = 0; i < 32; i++) VDP2 = p[i]; EI;
}
static void pal_default(void) { if (pal_alt) { set_palette(palette); pal_alt = 0; } }

/* Tom do PSG (canal A) direto, fora da interrupção. */
static void tone(uint8_t per_lo, uint8_t per_hi, uint8_t vol) {
    DI; PSGA = 0; PSGW = per_lo; PSGA = 1; PSGW = per_hi; PSGA = 8; PSGW = vol; EI;
}

/* Brilho médio de uma linha da página 1 (amostra 16 bytes), 0..15. */
static uint8_t line_lum(uint16_t y) {
    uint8_t k, v;
    uint16_t s = 0, a = (uint16_t)(y << 7);
    for (k = 0; k < 16; k++) {
        DI;
        VDP1 = (uint8_t)(a >> 14) | 0x00; VDP1 = 0x8E;   /* banco 0 */
        VDP1 = (uint8_t)a; VDP1 = ((uint8_t)(a >> 8) & 0x3F);
        v = VDP0;
        EI;
        s += scene_lum[v >> 4] + scene_lum[v & 15];
        a += 8;
    }
    return (uint8_t)(s >> 2);   /* 32 amostras de 0..15 -> 0..120 */
}

/* Revela a cena da página 1 de cima para baixo, como na varredura lenta:
 * um pulso de sincronismo (1200 Hz) e um tom entre 1500 Hz (preto) e 2300 Hz (branco),
 * como no SSTV de verdade. */
uint8_t sstv_on;
static void sstv_reveal(void) {
    uint8_t y, l, vol, fast = 0, k;
    sstv_on = 1;
    DI; key_latch = 0; EI;
    for (y = 0; y < SCENE_H; y++) {
        if (!fast) {
            /* telefoto: portadora de 1800 Hz (período 62) em AM, volume conforme o brilho;
             * um instante de silêncio a cada volta do tambor */
            l = line_lum(256 + y);
            vol = 3 + l / 11;
            /* SSTV_FRAMES quadros por linha */
            tone(62, 0, 0); HALT;
            for (k = 1; k < SSTV_FRAMES && !fast; k++) {
                tone(62, 0, (k & 1) && vol > 1 ? vol - 1 : vol); HALT;
                DI; if (key_latch & (K_FIRE | K_RIGHT)) fast = 1; key_latch = 0; EI;
            }
            if (fast) tone(0, 0, 0);
        }
        vdp_wait();
        DI;
        VDP1 = 32; VDP1 = 0x91;
        VDP3 = 0; VDP3 = 0; VDP3 = (uint8_t)(256 + y); VDP3 = 1;
        VDP3 = 0; VDP3 = 0; VDP3 = SCENE_Y + y; VDP3 = 0;
        VDP3 = 0; VDP3 = 1; VDP3 = 1; VDP3 = 0;
        VDP3 = 0; VDP3 = 0; VDP3 = 0xD0;
        EI;
    }
    tone(0, 0, 0);
    sstv_on = 0;
}

static void draw_verbs(void) {
    uint8_t i;
    box(0, LOW_Y, 80, LOW_H, 12);
    for (i = 0; i < N_VERBS; i++) {
        uint8_t sel = (i == vsel);
        text_colors(sel ? (focus ? 5 : 15) : 4, C_BOX);
        if (sel) glyph(4, LOW_Y + 4 + i * 8, 0x7F);
        text_at(verb_sid[i], 12, LOW_Y + 4 + i * 8);
    }
}

static uint16_t lname(uint8_t i) {
    uint8_t v = lval[i];
    if (lkind == L_ITEMS) return item_long[v];
    if (lkind == L_MAP) return map_tab[v].name;
    return hot_tab[room_tab[room].first + v].name;
}

static void draw_list(void) {
    uint8_t i;
    box(LIST_X, LOW_Y, 256 - LIST_X, LOW_H, 7);
    text_colors(10, C_BOX);
    text_at(lhead, LIST_X + 6, LOW_Y + 4);
    /* janela de 8 linhas com rolagem */
    if (lsel < ltop) ltop = lsel;
    if (lsel >= ltop + 8) ltop = lsel - 7;
    for (i = ltop; i < ln && i < ltop + 8; i++) {
        uint8_t sel = focus && i == lsel, y = LOW_Y + 14 + (i - ltop) * 8;
        text_colors(sel ? 15 : 5, C_BOX);
        if (sel) glyph(LIST_X + 6, y, 0x7F);
        text_at(lname(i), LIST_X + 14, y);
    }
    text_colors(14, C_BOX);
    if (ltop) glyph(244, LOW_Y + 4, '^');
    if (ltop + 8 < ln) glyph(244, LOW_Y + LOW_H - 11, 'v');
    /* seta no cenário para o objeto selecionado */
    if (focus && (lkind == L_HOT || lkind == L_EXIT) && ln) {
        const Hot *h = hot_tab + room_tab[room].first + lval[lsel];
        marker(h->mx, SCENE_Y + h->my);
    } else marker(0, NONE);
}

static void list_hots(uint8_t exits_only, uint16_t head) {
    uint8_t i, n = room_tab[room].count;
    const Hot *h = hot_tab + room_tab[room].first;
    ln = 0;
    for (i = 0; i < n; i++, h++)
        if (!exits_only || h->exit) lval[ln++] = i;
    lkind = exits_only ? L_EXIT : L_HOT; lhead = head; ltop = 0;
}
static void list_items(uint16_t head) {
    uint8_t i, n = 0, f;
    for (i = 0; i < N_ITEMS; i++) {
        f = item_flag[i];
        if (f == NONE || flags[f]) lval[n++] = i;
    }
    ln = n; lkind = L_ITEMS; lhead = head; ltop = 0;
}

static uint8_t map_open(uint8_t i) {
    uint8_t f = map_tab[i].flag, h = map_tab[i].hide;
    if (h != NONE && flags[h]) return 0;
    if (f == NONE) return 1;
    if (f == 0xFE) return 0;
    return flags[f];
}
static void list_map(void) {
    uint8_t i;
    ln = 0;
    for (i = 0; i < N_MAP; i++) if (map_open(i)) lval[ln++] = i;
    lkind = L_MAP; lhead = S_H_DEST; ltop = 0;
}

static void reset_lists(void) {
    focus = 0; lsel = 0; use_item = NONE;
    list_hots(0, S_H_AQUI);
}

static void draw_low(void) {
    vfill(0, LOW_Y - 1, 256, LOW_H + 1, C_BG);
    draw_verbs();
    draw_list();
}

static void low_clear(void) { box(0, LOW_Y, 256, LOW_H, 5); }

static void show_msg(uint16_t sid) {
    uint8_t more;
    if (sid == 0xFFFF) return;
    marker(0, NONE);
    text_open(sid);
    do {
        uint16_t save = (uint16_t)tp;
        low_clear();
        tp = (const uint8_t *)save;
        text_colors(C_TEXT, C_BOX);
        more = draw_page(6, LOW_Y + 4, 9);
        save = (uint16_t)tp;
        colors(14, C_BOX); glyph(244, LOW_Y + LOW_H - 11, 0x7F);
        wait_fire();
        tp = (const uint8_t *)save;
    } while (more);
}

static void full_panel(uint16_t title) {
    top_ok = 0;
    marker(0, NONE);
    box(0, 0, 256, 212, 4);
    if (title == 0xFFFF) return;
    vfill(2, 13, 252, 1, 3);
    text_colors(6, C_BOX);
    text_at(title, 8, 3);
}

static void page_footer(void) {
    text_colors(5, C_BOX);
    text_at(S_PAG, 8, 200);
    wait_fire();
}

static void redraw_all(void) {
    draw_top();
    restore_scene();
    draw_low();
}

static void show_doc(uint8_t d) {
    uint8_t more;
    text_open(doc_text[d]);
    do {
        uint16_t save = (uint16_t)tp;
        full_panel(doc_title[d]);
        tp = (const uint8_t *)save;
        text_colors(C_TEXT, C_BOX);
        more = draw_page(8, 18, 22);
        save = (uint16_t)tp;
        page_footer();
        tp = (const uint8_t *)save;
    } while (more);
}

static uint8_t note_lines(uint16_t sid) {
    const uint8_t *p = SBUF;
    uint8_t n = 1, c;
    vread_str(sid, SBUF, 256);
    while ((c = *p++) != 0) if (c == 0x0A) n++;
    return n;
}

static void show_caderno(void) {
    uint8_t i = 0, y, l;
    do {
        full_panel(S_CADERNO_T);
        y = 18;
        if (!n_notes) { text_colors(5, C_BOX); text_at(S_VAZIO, 8, 18); }
        while (i < n_notes) {
            uint16_t sid = note_sid[notes[i]];
            l = note_lines(sid);
            if (y + l * 8 > 194) break;
            text_colors(C_TEXT, C_BOX);
            text_open(sid);
            draw_page(8, y, 4);
            y += l * 8 + 1;
            i++;
        }
        page_footer();
    } while (i < n_notes);
}

static void draw_map(void) {
    /* Lista só os destinos abertos. Se passarem de 13, mostra os 13 mais
       recentes (os do capítulo em andamento); a lista DESTINOS rola e tem todos. */
    uint8_t i, y, n = 0, skip;
    marker(0, NONE);
    box(0, SCENE_Y, 256, SCENE_H, 4);
    text_colors(6, C_BOX);
    text_at(S_MAPA_T, 8, SCENE_Y + 4);
    for (i = 0; i < N_MAP; i++) if (map_open(i)) n++;
    skip = n > 13 ? n - 13 : 0;
    if (skip) glyph(244, SCENE_Y + 4, '^');
    y = SCENE_Y + 14;
    for (i = 0; i < N_MAP; i++) {
        if (!map_open(i)) continue;
        if (skip) { skip--; continue; }
        vfill(10, y + 2, 4, 4, 14);
        text_colors(C_TEXT, C_BOX);
        text_at(map_tab[i].name, 20, y);
        y += 8;
    }
    map_shown = 1;
}

static void end_screen(void) {
    full_panel(0xFFFF);
    text_colors(C_TEXT, C_BOX);
    text_open(S_END);
    draw_page(8, 30, 14);
    page_footer();
    restart = 1;
}

/* ---------------------------------------------------------------- regras */
static uint8_t flag_ok(uint8_t f) { return f == NONE || flags[f]; }

static const Rule *find_rule(uint8_t r, uint8_t hot, uint8_t v, uint8_t item) {
    uint16_t i;
    const Rule *p = rule_tab;
    for (i = 0; i < N_RULES; i++, p++) {
        if (p->room != r || p->verb != v || p->hot != hot || p->item != item) continue;
        if (!flag_ok(p->req1) || !flag_ok(p->req2)) continue;
        if (p->forbid != NONE && flags[p->forbid]) continue;
        return p;
    }
    return 0;
}

static void add_note(uint8_t n) {
    uint8_t i;
    if (n == NONE) return;
    for (i = 0; i < n_notes; i++) if (notes[i] == n) return;
    notes[n_notes++] = n;
    notify = 150; sfx(SFX_NOTE);
    draw_top();
}

static void enter_room(uint8_t r);
static void play_tape(uint8_t t);

/* Executa uma regra. Devolve 1 se a tela inteira precisa ser redesenhada. */
static void run_rule(const Rule *p) {
    if (p->set1 != NONE) flags[p->set1] = 1;
    if (p->set2 != NONE) flags[p->set2] = 1;
    add_note(p->n1); add_note(p->n2); add_note(p->n3); add_note(p->n4);
    add_note(p->n5); add_note(p->n6);
    if (p->doc != NONE) { show_doc(p->doc); redraw_all(); }
    if (p->image != NONE) load_scene(p->image);   /* ilustração documental */
    if (p->text != 0xFFFF) show_msg(p->text);
    if (p->image != NONE) load_scene(room_tab[room].scene);
    if (p->special == 1) { draw_map(); list_map(); focus = 1; lsel = 0; draw_low(); return; }
    if (p->special == 2) { show_caderno(); redraw_all(); }
    if (p->special == 5) { show_doc(DOC_MEMORIA); restart = 1; return; }
    if (p->special >= 10) {                       /* uma fita no videocassete */
        play_tape(p->special - 10);
        load_scene(room_tab[room].scene); redraw_all();
        if (after_tape[p->special - 10] != 0xFFFF) show_msg(after_tape[p->special - 10]);
    }
    if (p->go != NONE) enter_room(p->go);
}

static void act(uint8_t r, uint8_t hot, uint8_t v, uint8_t item) {
    const Rule *p = find_rule(r, hot, v, item);
    reset_lists();
    if (p) run_rule(p);
    else if (v != V_IR) show_msg(default_sid[v]);
    if (lkind != L_MAP) {
        if (map_shown) restore_scene();
        draw_low();
    }
}

static void enter_room(uint8_t r) {
    const Rule *p;
    room = r;
    reset_lists();
    load_scene(room_tab[r].scene);
    draw_top();
    draw_low();
    p = find_rule(r, NONE, V_ENTRAR, NONE);
    if (p) { run_rule(p); draw_low(); }
}

/* ---------------------------------------------------------------- ações da interface */
static void choose_verb(void) {
    uint8_t c = verb_code[vsel];
    lsel = 0;
    if (c == 12) { show_caderno(); redraw_all(); return; }
    if (c == 11) { draw_map(); list_map(); }
    else if (c == 10) list_items(S_H_TEM);
    else if (c == V_USAR) list_items(S_H_USAR);
    else if (c == V_IR) list_hots(1, S_H_ONDE);
    else list_hots(0, S_H_AQUI);
    if (!ln) { reset_lists(); draw_low(); return; }
    focus = 1;
    draw_low();
}

static void go_back(void) {
    if (map_shown) restore_scene();
    reset_lists();
    draw_low();
}

static void pick(void) {
    uint8_t c = verb_code[vsel], v = lval[lsel];
    if (lkind == L_MAP) {
        uint8_t d = map_tab[v].dest;
        if (d == 0xFE) { end_screen(); return; }
        restore_scene();
        if (d == room) { reset_lists(); show_msg(S_AQUI); draw_low(); return; }
        if (d != NONE) enter_room(d);
        else go_back();
        return;
    }
    if (lkind == L_ITEMS) {
        if (c == V_USAR) {            /* passo 2: em quê? */
            use_item = v;
            list_hots(0, S_H_EM);
            lsel = 0;
            draw_list();
            return;
        }
        act(ROOM_INV, v, V_EXAMINAR, NONE);
        return;
    }
    /* objeto do cenário */
    if (use_item != NONE) act(room, v, V_USAR, use_item);
    else act(room, v, c, NONE);
}

/* ---------------------------------------------------------------- abertura */
/* ---------------------------------------------------------------- salvar no disco */
static uint8_t save_game(void) {
    uint8_t *b = DBUF, i, ok;
    b[0] = 'F'; b[1] = 'T'; b[2] = N_FLAGS; b[3] = N_NOTES; b += 4;
    for (i = 0; i < N_FLAGS; i++) *b++ = flags[i];
    *b++ = n_notes;
    for (i = 0; i < N_NOTES; i++) *b++ = notes[i];
    *b = room;
    fcb_init(fcb_v, "SALVO   DAT");
    bd_c = 0x16; bd_de = (uint16_t)fcb_v; bdos_call();
    if (bd_a) return 0;
    fcb_v[14] = 1; fcb_v[15] = 0; f_seek(fcb_v, 0, 0);
    f_dma(DBUF);
    bd_c = 0x26; bd_de = (uint16_t)fcb_v; bd_hl = SAVE_SIZE; bdos_call();
    ok = (bd_a == 0);
    bd_c = 0x10; bd_de = (uint16_t)fcb_v; bdos_call();
    return ok && bd_a == 0;
}

/* 1 carregado, 0 não há jogo salvo, 2 jogo salvo de outra versão */
static uint8_t load_game(void) {
    uint8_t *b = DBUF, i;
    fcb_init(fcb_v, "SALVO   DAT");
    if (!f_open(fcb_v)) return 0;
    if (f_read(fcb_v, DBUF, SAVE_SIZE) != SAVE_SIZE) return 2;
    if (b[0] != 'F' || b[1] != 'T' || b[2] != N_FLAGS || b[3] != N_NOTES) return 2;
    b += 4;
    for (i = 0; i < N_FLAGS; i++) flags[i] = *b++;
    n_notes = *b++;
    for (i = 0; i < N_NOTES; i++) notes[i] = *b++;
    room = *b;
    return room < N_ROOMS ? 1 : 2;
}

/* Menu do jogo: ESC ou botão B na lista de verbos. */
static void sys_opts(uint8_t sel) {
    text_colors(sel == 0 ? 14 : 5, C_BOX); text_center(S_MENU_S, LOW_Y + 26);
    text_colors(sel == 1 ? 14 : 5, C_BOX); text_center(S_MENU_V, LOW_Y + 36);
}
static void sys_menu(void) {
    uint8_t sel = 0, ev;
    marker(0, NONE);
    box(0, LOW_Y, 256, LOW_H, 4);
    text_colors(15, C_BOX); text_center(S_MENU_T, LOW_Y + 8);
    text_colors(3, C_BOX); text_center(S_MENU_H, LOW_Y + 62);
    for (;;) {
        sys_opts(sel);
        waiting = 3;
        do ev = poll(); while (!ev);
        waiting = 0;
        if (ev & (K_UP | K_DOWN)) { sel ^= 1; sfx(SFX_MOVE); continue; }
        if (ev & K_BACK) { sfx(SFX_BACK); break; }
        if (ev & (K_FIRE | K_RIGHT)) {
            sfx(SFX_SEL);
            if (sel == 0) show_msg(save_game() ? S_SAVE_OK : S_SAVE_ERR);
            break;
        }
    }
    draw_low();
}

static void title_menu(uint8_t sel) {
    text_colors(sel == 0 ? 14 : 5, C_BOX); text_center(S_NOVO, LOW_Y + 58);
    text_colors(sel == 1 ? 14 : 5, C_BOX); text_center(S_CONT, LOW_Y + 68);
}

static const uint16_t cred_sid[] = { S_CRED_T, S_CRED_CONTOS };
static void title_cred(uint8_t n) {
    vfill(4, LOW_Y + 45, 248, 9, C_BOX);
    text_colors(n ? 10 : 3, C_BOX); text_center(cred_sid[n], LOW_Y + 46);
}

/* Devolve 0 para jogo novo, 1 para jogo carregado do disco. */
/* Abertura: em vez de música, o sinal de uma telefoto em loop, no canal C do PSG.
 * Lê a própria imagem do título (página 1) linha por linha: portadora de 1800 Hz em
 * AM, um instante de silêncio por volta do tambor e, entre uma foto e outra, o tom
 * contínuo de fase. */
static uint16_t tt_f;
static uint8_t tt_vol;
static void tone_c(uint8_t per, uint8_t vol) {
    DI; PSGA = 7; PSGW = 0xB8; PSGA = 4; PSGW = per; PSGA = 5; PSGW = 0; PSGA = 10; PSGW = vol; EI;
}
static void vhs_sound(uint8_t hiss, uint8_t hum);
static void vhs_mute(void);
static uint8_t rnd8(void);
/* Abertura: uma fita tocando no videocassete. Chiado que oscila, o motor ao
 * fundo, e de vez em quando o "soluço" do tracking (chiado alto e um corte). */
static uint8_t tt_burst;
static void title_tele(void) {
    uint8_t h;
    tt_f++;
    if (tt_burst) { tt_burst--; vhs_sound(13 + (rnd8() & 1), tt_burst & 2 ? 0 : 6); return; }
    if ((rnd8() & 0x7F) == 0) tt_burst = 6 + (rnd8() & 7);
    h = 9 + ((tt_f >> 4) & 1) + (rnd8() & 1);       /* chiado que respira */
    vhs_sound(h, (tt_f & 63) < 2 ? 4 : 7);
}

static uint8_t title_screen(void) {
    uint8_t i, sel = 0, ev, r, cred, cred_t;
    top_ok = 0;
    vfill(0, 0, 256, 212, C_BG);
    load_scene(SCENE_TITLE);
    for (;;) {
        tt_f = 0;
        box(0, LOW_Y, 256, LOW_H, 4);
        for (i = 0; i < N_TITLE; i++) {
            text_colors(i < 2 ? 15 : 5, C_BOX);
            text_center(title_sid[i], LOW_Y + 4 + i * 8);
        }
        cred = 0; cred_t = 0;
        title_cred(0);
        title_menu(sel);
        for (;;) {
            waiting = 4; ev = poll(); waiting = ev ? 0 : 4;   /* 4 = título (testes) */
            title_tele();
            if (++cred_t == 200) {           /* os créditos se revezam (~4 s) */
                cred_t = 0;
                if (++cred == sizeof(cred_sid) / sizeof(cred_sid[0])) cred = 0;
                title_cred(cred);
            }
            if (ev & (K_UP | K_DOWN)) { sel ^= 1; sfx(SFX_MOVE); title_menu(sel); }
            if (ev & (K_FIRE | K_RIGHT)) break;
        }
        waiting = 0; sfx(SFX_SEL);
        if (sel == 0) {
            vhs_mute();
            for (i = 0; i < N_PROLOGUE; i++) show_msg(prologue_sid[i]);
            return 0;
        }
        vhs_mute();
        r = load_game();
        if (r == 1) return 1;
        for (i = 0; i < N_FLAGS; i++) flags[i] = 0;
        n_notes = 0;
        show_msg(r ? S_LOAD_ERR : S_LOAD_NONE);
    }
}

static void init_video(void) {
    uint8_t i;
    vreg(1, 0x22);
    vreg(0, 0x06);          /* G4 = SCREEN 5 */
    vreg(2, 0x1F);
    vreg(5, 0xEF); vreg(11, 0x00);   /* atributos de sprite em 0x7600 */
    vreg(6, 0x0F);          /* padrões de sprite em 0x7800 */
    vreg(7, 0x00);
    vreg(8, 0x08);
    vreg(9, 0x80);          /* 212 linhas */
    vreg(23, 0);
    vreg(16, 0);
    DI; for (i = 0; i < 32; i++) VDP2 = palette[i]; EI;
    vfill(0, 0, 256, 212, 0);
    vfill(0, 256, 256, 212, 0);
    DI;
    vaddr(0x7800);
    for (i = 0; i < 64; i++) VDP0 = cursor_pat[i];
    vaddr(0x7400);
    for (i = 0; i < 16; i++) VDP0 = 15;
    for (i = 0; i < 16; i++) VDP0 = 1;
    EI;
    marker(0, NONE);
    vreg(1, 0x62);
    install_disk_stubs();
    install_hook();
}

/* Carrega TEXTOS.DAT na VRAM (0x10000 em diante), com barra de progresso. */
static void fatal(void) { vfill(0, 100, 256, 12, 7); for (;;) HALT; }
static const char load_msg[] = "CARREGANDO...";
static void load_texts(void) {
    uint16_t n, i, w, a = 0xC000;
    uint32_t pos = 0;
    uint8_t bank = 0;
    uint8_t k;
    fcb_init(fcb_v, "TEXTOS  DAT");
    if (!f_open(fcb_v)) fatal();
    vfill(0, 0, 256, 212, C_BG);
    colors(15, C_BG);
    for (k = 0; load_msg[k]; k++) glyph(128 - 39 + k * 6, 88, load_msg[k]);
    box(44, 100, 168, 12, 4);
    for (;;) {
        n = f_read(fcb_v, DBUF, 1024);
        if (!n) break;
        DI;
        vaddr17(bank, a, 1);
        for (i = 0; i < n; i++) VDP0 = DBUF[i];
        EI;
        if ((uint16_t)(a + n) < a) bank++;
        a += n; pos += n;
        w = (uint16_t)(pos * 160 / N_TXT);
        if (w > 160) w = 160;
        if (w) vfill(48, 104, w, 4, 14);
        if (n < 1024) break;
    }
    fcb_init(fcb_s, "CENAS   DAT");
    if (!f_open(fcb_s)) fatal();
}

/* ================================================================ TANGO: protótipo da fita VHS
 * Não é vídeo: quadros parados com truques do VDP. A imagem entra rolando (registrador 23),
 * faixas de "tracking" sobem pela tela, a imagem treme (registrador 18) e a luz fluorescente
 * pisca (paleta). No PSG: chiado (ruído, canal B) e o zumbido grave da lâmpada (canal C). */
#define TAPE_Y 40
static const uint8_t pal_vhs_rgb[48] = {
    0,0,0,  0,0,0,  1,1,0,  2,2,0,  3,3,1,  5,5,2,  6,6,3,  7,7,7,
    4,4,1,  0,0,0,  0,0,0,  0,0,0,  1,1,6,  0,0,0,  0,0,0,  7,7,5 };
static uint8_t pal_v[32], pal_vd[32];
static uint8_t rng = 0x5A;
static uint8_t rnd8(void) { rng ^= rng << 7; rng ^= rng >> 5; rng ^= rng << 3; return rng; }
static uint8_t band_y, band_on, flick, jit, secs, sec_f;
static uint8_t hiss_lvl;

static void glyph16(uint8_t x, uint16_t y, uint8_t code) {
    const uint8_t *p = font + (uint16_t)(code - 0x20) * 8;
    uint16_t a = (y << 7) + (x >> 1);
    uint8_t r, v;
    DI;
    for (r = 0; r < 8; r++) {
        vaddr(a); v = *p++;
        VDP0 = pairs[v >> 4]; VDP0 = pairs[(v >> 2) & 3]; VDP0 = pairs[v & 3];
        a += 128;
    }
    EI;
}
static void puts16(uint8_t x, uint16_t y, const char *t) { while (*t) { glyph16(x, y, *t++); x += 6; } }

static void vhs_sound(uint8_t hiss, uint8_t hum) {
    DI;
    PSGA = 7; PSGW = 0xAA;              /* tom A e C, ruído B */
    PSGA = 6; PSGW = 1;
    PSGA = 9; PSGW = hiss;
    PSGA = 4; PSGW = 0xA4; PSGA = 5; PSGW = 0x03;   /* ~120 Hz: o reator da lâmpada */
    PSGA = 10; PSGW = hum;
    EI;
}
static void vhs_mute(void) { DI; PSGA = 9; PSGW = 0; PSGA = 10; PSGW = 0; PSGA = 7; PSGW = 0xBE; EI; }

static void osd_counter(void) {
    char b[8];
    b[0] = '0'; b[1] = ':'; b[2] = '0'; b[3] = '0' + secs / 60; b[4] = ':';
    b[5] = '0' + (secs % 60) / 10; b[6] = '0' + secs % 10; b[7] = 0;
    colors(7, 0); puts16(206, 12, b);
}

/* um quadro de vídeo: efeitos e relógio */
static void vhs_tick(void) {
    uint8_t i, k;
    HALT;
    if (band_on) {                               /* apaga a faixa anterior */
        vcopy(256 + band_y, TAPE_Y + band_y, 6);
        if (band_y < 4) band_on = 0; else band_y -= 4;
    }
    if (band_on) {
        for (k = 0; k < 6; k++) {
            DI; vaddr((uint16_t)(TAPE_Y + band_y + k) << 7);
            for (i = 0; i < 128; i++) { uint8_t r = rnd8(); VDP0 = (r & 0x80) ? 0xFF : (r & 0x40 ? 0x66 : r & 0x33); }
            EI;
        }
    }
    if (jit) { vreg(18, (jit & 1) ? 0x0F : 0x01); if (!--jit) vreg(18, 0); }
    else if ((rnd8() & 0x7F) == 0) jit = 3;
    if (flick) { if (--flick == 0) set_palette(pal_v); }
    else if ((rnd8() & 0x7F) < 2) { set_palette(pal_vd); flick = 2 + (rnd8() & 3); }
    vhs_sound(hiss_lvl + (rnd8() & 1), 11);
    if ((uint8_t)(vframes / 60) != secs) { secs = (uint8_t)(vframes / 60); osd_counter(); }
}
/* espera n quadros de tempo real (a 60 Hz), com os efeitos rodando */
static void vhs_hold(uint16_t n) {
    uint16_t end = vframes + n;
    while ((int16_t)(vframes - end) < 0) { vhs_tick(); if (!band_on && (rnd8() & 0x1F) == 0) { band_on = 1; band_y = 112; } }
}

static void tape_caption(uint16_t sid) {
    vfill(0, 172, 256, 30, 0);
    if (!sid) return;
    text_colors(15, 0); text_open(sid); draw_page(10, 176, 3);
}

/* mostra o quadro s: carrega na página 1, carimba a data, entra rolando */
static const char *tape_stamp;
static void tape_frame(uint8_t s, uint8_t roll) {
    int8_t v; uint8_t i;
    load_only = 1; load_scene(s); load_only = 0;
    colors(7, 0); puts16(146, 256 + 106, tape_stamp);
    band_on = 0;
    vreg(23, roll);
    vcopy(256, TAPE_Y, SCENE_H);
    v = roll;
    for (i = 0; v > 0 || i < 4; i++) {           /* desacelera, passa um pouco e volta */
        v -= (v > 40) ? 14 : (v > 12 ? 6 : 3);
        if (v < 0) v = 0;
        vreg(23, (uint8_t)v);
        hiss_lvl = 12; vhs_tick();
        if (i > 30) break;
    }
    vreg(23, 0); hiss_lvl = 9;
    band_on = 1; band_y = 112;
}

static void blue(const char *t) {
    vreg(23, 0); vreg(18, 0);
    vfill(0, 0, 256, 212, 12);
    colors(7, 12); puts16(12, 12, t);
}

/* Toca a fita t: os passos vêm das tabelas geradas a partir de TAPES, no roteiro. */
static void play_tape(uint8_t t) {
    uint8_t i, k;
    for (i = 0; i < 32; i++) {                   /* paletas da fita: normal e "piscada" */
        uint8_t r = pal_vhs_rgb[(i >> 1) * 3], g = pal_vhs_rgb[(i >> 1) * 3 + 1], b = pal_vhs_rgb[(i >> 1) * 3 + 2];
        if (i & 1) { pal_v[i] = g; pal_vd[i] = g ? g - 1 : 0; }
        else { pal_v[i] = (r << 4) | b; pal_vd[i] = ((r ? r - 1 : 0) << 4) | (b ? b - 1 : 0); }
    }
    marker(0, NONE);
    sstv_on = 1;                                  /* desliga os efeitos sonoros da interface */
    set_palette(pal_v); pal_alt = 1;
    tape_stamp = tape_date[t];
    band_on = 0; flick = 0; jit = 0;
    blue("PLAY >");
    colors(7, 12); puts16(12, 196, tape_label[t]);
    for (i = 0; i < 90; i++) { HALT; vhs_sound(9 + (rnd8() & 1), 0); }
    vfill(0, 0, 256, 212, 0);
    DI; vframes = 0; EI; secs = 0;
    osd_counter();
    colors(7, 0); puts16(12, 12, "PLAY >");
    for (k = tape_first[t]; k < tape_first[t] + tape_len[t]; k++) {
        if (step_fx[k] == 1) {                    /* a luz vai embora; a fita se perde */
            uint16_t n = step_hold[k];
            for (i = 0; n; n--, i++) {
                if (!band_on) { band_on = 1; band_y = 112 - (rnd8() & 63); }
                if ((i & 7) == 0) { set_palette(pal_vd); flick = 6; }
                hiss_lvl = 9 + ((i >> 5) & 3);
                vhs_tick();
            }
            continue;
        }
        if (step_scene[k] != NONE) tape_frame(step_scene[k], step_roll[k]);
        tape_caption(step_cap[k]);
        vhs_hold(step_hold[k]);
    }
    vhs_mute();
    blue("STOP");
    colors(7, 12); puts16(12, 196, tape_label[t]);
    for (i = 0; i < 60; i++) HALT;
    sstv_on = 0;
    vfill(0, 0, 256, 212, C_BG);
    set_palette(palette); pal_alt = 0;
}

void main(void) {
    uint8_t i, ev;
    init_video();
    load_texts();
    for (;;) {
        for (i = 0; i < N_FLAGS; i++) flags[i] = 0;
        n_notes = 0; restart = 0; notify = 0; vsel = 0; room = START_ROOM; map_shown = 0;
        i = title_screen();
        vfill(0, 0, 256, 212, C_BG);
        if (i) enter_room(room);
        else enter_room(START_ROOM);
        while (!restart) {
            waiting = 2; ev = poll(); if (ev) waiting = 0;
            if (!ev) continue;
            if (!focus) {
                if (ev & K_UP) { vsel = vsel ? vsel - 1 : N_VERBS - 1; sfx(SFX_MOVE); draw_verbs(); }
                if (ev & K_DOWN) { vsel = vsel + 1 < N_VERBS ? vsel + 1 : 0; sfx(SFX_MOVE); draw_verbs(); }
                if (ev & (K_RIGHT | K_FIRE)) { sfx(SFX_SEL); choose_verb(); }
                else if (ev & K_BACK) { sfx(SFX_SEL); sys_menu(); }
            } else {
                if (ev & K_UP) { lsel = lsel ? lsel - 1 : ln - 1; sfx(SFX_MOVE); draw_list(); }
                if (ev & K_DOWN) { lsel = lsel + 1 < ln ? lsel + 1 : 0; sfx(SFX_MOVE); draw_list(); }
                if (ev & (K_LEFT | K_BACK)) { sfx(SFX_BACK); go_back(); }
                else if (ev & (K_RIGHT | K_FIRE)) { sfx(SFX_SEL); pick(); }
            }
        }
    }
}
