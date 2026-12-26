"""Monta os arquivos e a imagem de disquete (720 KB) da versão em disco.

  AUTOEXEC.BAS  10 BLOAD"BOOT.BIN",R
  BOOT.BIN      carregador (0xC800), formato BLOAD
  GAME.BIN      código (0x4000-0x7FFF), copiado pelo carregador para a RAM da página 1
  TABLES.BIN    tabelas do roteiro (0x8000-0xAFFF)
  TEXTOS.DAT    textos, carregados na VRAM
  CENAS.DAT     cenários, lidos do disco ao entrar em cada local
"""
import os, subprocess, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
B = os.path.join(ROOT, "build"); D = os.path.join(B, "disk")
os.makedirs(D, exist_ok=True)

def ihx(path):
    mem = {}
    for line in open(path):
        if not line.startswith(":"): continue
        n = int(line[1:3], 16); a = int(line[3:7], 16); t = int(line[7:9], 16)
        if t != 0: continue
        for i, b in enumerate(bytes.fromhex(line[9:9 + 2 * n])): mem[a + i] = b
    return mem

def span(mem, lo, hi):
    ks = [a for a in mem if lo <= a < hi]
    if not ks: return b""
    top = max(ks) + 1
    return bytes(mem.get(a, 0) for a in range(lo, top))

g = ihx(os.path.join(B, "obj", "game.ihx"))
bad = [a for a in g if not (0x4000 <= a < 0xB000)]
if bad: raise SystemExit("dados fora de 0x4000-0xAFFF: %04x" % min(bad))
code = span(g, 0x4000, 0x8000); tab = span(g, 0x8000, 0xB000)
open(os.path.join(D, "GAME.BIN"), "wb").write(code)
open(os.path.join(D, "TABLES.BIN"), "wb").write(tab)

bt = ihx(os.path.join(B, "obj", "boot.ihx"))
body = span(bt, 0xC800, 0xD000); end = 0xC800 + len(body) - 1
if end >= 0xCC00: raise SystemExit("BOOT.BIN grande demais")
open(os.path.join(D, "BOOT.BIN"), "wb").write(bytes([0xFE, 0x00, 0xC8, end & 0xFF, end >> 8, 0x00, 0xC8]) + body)
open(os.path.join(D, "AUTOEXEC.BAS"), "wb").write(b'10 BLOAD"BOOT.BIN",R\r\n\x1a')
for f in ("TEXTOS.DAT", "CENAS.DAT"):
    open(os.path.join(D, f), "wb").write(open(os.path.join(B, f), "rb").read())

# imagem de 720 KB; setor de boot com RET em 0x1E: o Disk BASIC inicia e roda o AUTOEXEC.BAS
dsk = os.path.join(B, "zona_do_silencio.dsk")
if os.path.exists(dsk): os.remove(dsk)
subprocess.check_call(["mformat", "-i", dsk, "-C", "-f", "720", "-v", "ZONASILEN", "::"])
with open(dsk, "r+b") as fh:
    fh.seek(0x1E); fh.write(b"\xC9")
for f in ("AUTOEXEC.BAS", "BOOT.BIN", "GAME.BIN", "TABLES.BIN", "TEXTOS.DAT", "CENAS.DAT"):
    subprocess.check_call(["mcopy", "-i", dsk, os.path.join(D, f), "::" + f])
used = sum(os.path.getsize(os.path.join(D, f)) for f in os.listdir(D))
print("código: %d bytes (%.0f%% da página 1) | tabelas: %d bytes (até 0xAFFF: %d livres) | disco: %d KB usados"
      % (len(code), len(code) * 100 / 0x4000, len(tab), 0x3000 - len(tab), used // 1024))
