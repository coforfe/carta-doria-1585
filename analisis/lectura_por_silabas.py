"""Cada renglón cifrado y, debajo, lo que da cada signo con la tabla v2 y codigos_v2.tsv.   python3 -I analisis/lectura_por_silabas.py .   Escribe resultados/lectura_v2_por_silabas.txt.
· signo anulado · palabra? probable · xx sin leer. La z de la tabla vale también por ç."""
import re, sys
from pathlib import Path
R = Path(sys.argv[1]).resolve(); sys.path.insert(0, str(R / "analisis")); sys.dont_write_bytecode = True; import tabla_v2 as T
C = {f[0]: f for f in (l.split("\t") for l in (R / "transcripcion/codigos_v2.tsv").read_text(encoding="utf-8").splitlines() if l and l[0] != "#" and not l.startswith("código"))}
SOLO = {"va": "mucho", "fal": "otro"}; o = []
def lee(g):
    g = g.rstrip("?")
    if "°" in g: return "·"
    v = T.valor(g)
    if v is not None: return v
    m = re.match(r"(\d+=?|[A-Za-z]+)(.*)", g); c, r = m[1], m[2]
    if c.lower() not in C: c, r = g[:1], g[1:]
    _, pal, raiz, gr, _ = C[c.lower()]
    if gr == "sin leer": return "xx"
    fin = "".join(T.VOC.get(x) or T.CODA.get(x, "") for x in r); w = raiz + fin if fin else SOLO.get(c.lower(), raiz)
    return w.replace(" ", "_") + ("?" if gr == "probable" else "")
for l in (R / "transcripcion/consenso_v2.txt").read_text(encoding="utf-8").splitlines():
    if not re.match(r"\d\.\d\d ", l): continue
    s = l[5:].split(); v = [lee(g) for g in s]; o += [l[:5] + " ".join(s), "     " + " ".join(v)]
t = "\n".join(o) + "\n"; (R / "resultados/lectura_v2_por_silabas.txt").write_text(t, encoding="utf-8"); print(t)
