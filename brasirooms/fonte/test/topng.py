"""Converte dumps de VRAM (SCREEN 5, página 0) + paleta em PNG 512x424."""
import sys, glob, os
from PIL import Image
for f in sorted(glob.glob(os.path.join(sys.argv[1], "*.bin"))):
    b = open(f, "rb").read(); vram, pal = b[:32768], b[32768:32800]
    rgb = []
    for i in range(16):
        lo, hi = pal[2 * i], pal[2 * i + 1]
        r, bl, g = (lo >> 4) & 7, lo & 7, hi & 7
        rgb += [r * 255 // 7, g * 255 // 7, bl * 255 // 7]
    im = Image.new("P", (256, 212)); im.putpalette(rgb + [0] * (768 - len(rgb)))
    px = []
    for y in range(212):
        row = vram[y * 128:(y + 1) * 128]
        for v in row: px += [v >> 4, v & 15]
    im.putdata(px)
    im.convert("RGB").resize((512, 424), Image.NEAREST).save(f[:-4] + ".png")
