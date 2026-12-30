"""Pone las palabras de codigos_v2.tsv en lectura_v2.txt y cuenta.   python3 -I analisis/lectura_final.py .   Escribe resultados/lectura_v2.txt."""
import re, sys
from collections import Counter
from pathlib import Path
R = Path(sys.argv[1]).resolve()
C = {f[0]: f[1:] for f in (l.split("\t") for l in (R / "transcripcion/codigos_v2.tsv").read_text(encoding="utf-8").splitlines() if l and l[0] != "#" and not l.startswith("código"))}
SOLO = {"va": "mucho", "fal": "otro"}
L = [l for l in (R / "transcripcion/lectura_v2.txt").read_text(encoding="utf-8").splitlines() if re.match(r"\d\.\d\d ", l)]
usos = Counter()
def pon(m):
    c, fin = m[1], m[2]; pal, raiz, grado, _ = C[c]; usos[c] += 1
    w = raiz + fin if fin else SOLO.get(c, raiz)
    if grado == "sin leer": return f"⟨{c}: sin leer⟩"
    return f"[{w}?]" if grado == "probable" else w
sal = [l[:5] + re.sub(r"\{(.+?)\}(\w*)", pon, l[5:]) for l in L]
t = " ".join(l[5:] for l in sal); t = re.sub(r"(\w|\))- ", r"\1", t); t = re.sub(r"\(\w+?\)", "", t); t = re.sub(r"\[([no])\]", r"\1", t)
W = [w for w in re.sub(r"⟨.*?⟩", "XX", t).split()]
n, no, pr = len(W), sum("XX" in w for w in W), sum("?]" in w for w in W)
g = Counter(v[2] for v in C.values()); a = Counter(v[3] for v in C.values())
s = "\n".join(sal) + f"\n\npalabras en cifra: {n}; seguras: {n-no-pr} ({(n-no-pr)/n:.1%}); probables: {pr} ({pr/n:.1%}); sin leer: {no} ({no/n:.1%})\n" + f"códigos distintos: {len(C)}; {dict(g)}; origen {dict(a)}; veces que salen: {sum(usos.values())}\n\n" + t + "\n"
(R / "resultados/lectura_v2.txt").write_text(s, encoding="utf-8"); print(s)
