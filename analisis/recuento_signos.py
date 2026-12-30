"""Cuenta los signos de la carta según de dónde sale su valor.   python3 -I analisis/recuento_signos.py .   Escribe resultados/recuento_signos.txt."""
import re, sys
from collections import Counter
from pathlib import Path
R = Path(sys.argv[1]).resolve(); sys.path.insert(0, str(R / "analisis")); sys.dont_write_bytecode = True; import tabla_v2 as T
C = {f[0]: (f[3], f[4]) for f in (l.split("\t") for l in (R / "transcripcion/codigos_v2.tsv").read_text(encoding="utf-8").splitlines() if l and l[0] != "#" and not l.startswith("código"))}
n = Counter()
for l in (R / "transcripcion/consenso_v2.txt").read_text(encoding="utf-8").splitlines():
    if not re.match(r"\d\.\d\d ", l): continue
    for g in l[5:].split():
        g = g.rstrip("?")
        if "°" in g: n["anulado"] += 1; continue
        if T.valor(g) is None:
            m = re.match(r"\d+=?|[A-Za-z]+", g)[0].lower(); gr, a = C[m]
            n["código sin leer" if gr == "sin leer" else "código probable, de aquí" if gr == "probable" else {"C": "código de la clave publicada", "D": "código de Dudout, carta con dos despachos", "S": "código propuesto por otros por el sentido", "G": "código de CraigVG", "N": "código nuevo, seguro"}[a]] += 1; continue
        b = re.match(r"\d+|[A-Za-zΔ]", g)[0]
        n["sílaba: 25 (cl)" if b == "25" else "sílaba: letra siguiente" if b.isalpha() and b not in "fDΔ" else "sílaba: clave publicada"] += 1
t = sum(n.values()); s = "\n".join(f"{v:4} {v/t:6.1%}  {k}" for k, v in n.most_common()) + f"\n{t:4}         total\n"
(R / "resultados/recuento_signos.txt").write_text(s, encoding="utf-8"); print(s)
