"""Compara o estado capturado no openMSX (state.txt) com o previsto pelo simulador (expect.json)."""
import json, sys, re
out = sys.argv[1]
ex = json.load(open(out + "/expect.json"))
got = {}
for line in open(out + "/state.txt"):
    n = line.split()[0]
    got[n] = (int(re.search(r"room=(\d+)", line).group(1)), int(re.search(r"notas=(\d+)", line).group(1)))
bad = 0
for n, (room, notes) in ex.items():
    if n not in got: print("FALTOU", n); bad += 1; continue
    g = got[n]
    if g[0] != room or (notes is not None and g[1] != notes):
        print("DIFERENTE", n, "previsto", (room, notes), "obtido", g); bad += 1
print("capturas comparadas:", len(ex), "| divergências:", bad)
sys.exit(1 if bad else 0)
