"""Verificações estáticas do roteiro: referências, glifos, alcance das regras."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__)))
from sim import cap
err = []
hot = {r: {h[0] for h in R["hotspots"]} for r, R in cap.ROOMS.items()}
items = {i[0] for i in cap.ITEMS}
for k in cap.RULES:
    r = k["room"]
    if r == "INV":
        if k.get("hot") and k["hot"] not in items: err.append(("item?", k))
    else:
        if r not in cap.ROOMS: err.append(("sala?", k)); continue
        if "hot" in k and k["hot"] not in hot[r]: err.append(("hot?", r, k["hot"]))
    if "item" in k and k["item"] not in items: err.append(("item?", k["item"]))
    for n in k.get("notes", []):
        if n not in cap.NOTES: err.append(("nota?", n))
    if "doc" in k and k["doc"] not in cap.DOCS: err.append(("doc?", k["doc"]))
    if "go" in k and k["go"] not in cap.ROOMS: err.append(("go?", k["go"]))
    if "image" in k and k["image"] not in cap.IMAGES: err.append(("img?", k["image"]))
    if len(k.get("req", [])) > 2 or len(k.get("forbid", [])) > 1 or len(k.get("set", [])) > 2 or len(k.get("notes", [])) > 6:
        err.append(("limite", k.get("room"), k.get("hot"), k.get("verb")))
# regras mortas: mesma chave, uma regra sem condições antes de outra
seen = {}
for i, k in enumerate(cap.RULES):
    key = (k["room"], k.get("hot"), k["verb"], k.get("item"))
    if key in seen:
        err.append(("regra inalcançável", key, i))
    if not k.get("req") and not k.get("forbid"):
        seen.setdefault(key, i)
used_notes = {n for k in cap.RULES for n in k.get("notes", [])}
for n in cap.NOTES:
    if n not in used_notes: err.append(("nota sem uso", n))
for r, R in cap.ROOMS.items():
    if len(R["hotspots"]) > 8: err.append(("hotspots > 8", r))
    for h in R["hotspots"]:
        if len(h[1]) > 26: err.append(("nome longo", r, h[1]))
print("salas", len(cap.ROOMS), "regras", len(cap.RULES), "flags", len(cap.FLAGS),
      "notas", len(cap.NOTES), "fichas", len(cap.DOCS), "mapa", len(cap.MAP))
for e in err: print("ERRO", e)
sys.exit(1 if err else 0)
