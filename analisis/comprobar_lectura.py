"""Comprueba que cada renglón de transcripcion/lectura_v1.txt son exactamente las letras que da la tabla v2 para los signos de consenso_v1.txt.   python3 -I analisis/comprobar_lectura.py ."""
import re, sys, unicodedata
from pathlib import Path
R = Path(sys.argv[1]).resolve(); sys.path.insert(0, str(R / "analisis")); import tabla_v2 as T
FIN = {"|": "a", "+": "i", ".": "o", "@": "u", "^": "s", ",": "r"}
def plano(s):
    s = s.lower().replace("ç", "c"); s = "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn")
    return re.sub("[^a-z{}0-9=:]", "", s).replace("v", "u").replace("j", "i").replace("y", "i")
def cod(s): return re.sub(r"\{(.+?)\}", lambda m: "{" + m[1].lower().rstrip(":") + "}", s)
def filas(f): return {l[:4]: l[5:] for l in (R / "transcripcion" / f).read_text(encoding="utf-8").splitlines() if re.match(r"\d\.\d\d ", l)}
C, L = filas("consenso_v1.txt"), filas("lectura_v1.txt"); mal = n = 0
for k in C:
    o = ""
    for g in C[k].split():
        v = T.valor(g); n += 1
        if v is None:
            m = re.fullmatch(r"(\d+=?|[A-Za-z]+?)([|+.@^,:]*)\??", g); o += "{" + m[1].lower() + "}" + "".join(FIN.get(x, "") for x in m[2])
        else: o += v
    a, b = plano(o), plano(cod(re.sub(r"\[.*?\]", "", L[k])))
    if a != b: mal += 1; print(k, "\n  signos ", a, "\n  lectura", b)
print(f"{len(C)} renglones, {n} signos, {mal} renglones que no cuadran")
