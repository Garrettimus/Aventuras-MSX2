"""Junta o código (banco 0, 0x4000-0x7FFF) e os bancos de dados numa ROM ASCII16 de 128 KB."""
import sys
ihx, banks, out = sys.argv[1:4]
mem = bytearray(b"\xff" * 0x10000); hi = 0
for line in open(ihx):
    if not line.startswith(":"): continue
    n = int(line[1:3], 16); a = int(line[3:7], 16); t = int(line[7:9], 16)
    if t != 0: continue
    data = bytes.fromhex(line[9:9 + 2 * n])
    if a < 0x4000 or a + n > 0x8000:
        raise SystemExit("código fora do banco 0: %04x" % a)
    mem[a:a + n] = data; hi = max(hi, a + n)
code = mem[0x4000:0x8000]
rom = code + open(banks, "rb").read()
size = 0x20000
while size < len(rom): size *= 2          # ASCII16 aceita até 2 MB
if size > 0x200000: raise SystemExit("ROM grande demais")
rom += b"\xff" * (size - len(rom))
open(out, "wb").write(rom)
print("código: %d bytes (%.0f%% do banco 0) | ROM: %d KB" % (hi - 0x4000, (hi - 0x4000) * 100 / 0x4000, len(rom) // 1024))
