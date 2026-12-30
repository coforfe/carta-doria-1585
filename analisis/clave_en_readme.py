"""Escribe en los dos README la lista de palabras en código de esta carta, desde transcripcion/codigos_v2.tsv, entre las marcas <!-- codigos -->.   python3 -I analisis/clave_en_readme.py ."""
import re, sys
from pathlib import Path
R = Path(sys.argv[1]).resolve()
CONS = ["", "b", "c", "d", "f", "g", "h", "j", "l", "m", "n", "p", "qu", "r", "s", "t", "v", "x", "y", "z"]
F = [l.split("\t") for l in (R / "transcripcion/codigos_v2.tsv").read_text(encoding="utf-8").splitlines() if l and l[0] != "#" and not l.startswith("código")]
def lugar(g):
    m = re.match(r"(\d+)(=?)", g)
    if m: return ("N" if m[2] else "A", int(m[1]), 0)
    m = re.match(r"(qu(?=[aeiou])|[a-z])([aeiou])([lm]?)", g); return ({"": "S", "l": "L", "m": "M"}[m[3]], CONS.index(m[1]), "aeiou".index(m[2]))
def marca(gr, a): return "" if gr == "sin leer" or a in "CD" else "\u00a0?" if gr == "probable" else "\u00a0·" if a == "N" else "\u00a0°"
N = {"A": ("Números solos", "Plain numbers"), "N": ("Números subrayados", "Underlined numbers"), "S": ("Sílabas", "Syllables"), "L": ("Sílaba + l", "Syllable + l"), "M": ("Sílaba + m", "Syllable + m")}
for f, i in (("README.es.md", 0), ("README.md", 1)):
    o = [("| Serie | Palabras, en el orden de la tabla |", "| Series | Words, in the order of the table |")[i], "|:---:|:---|"]
    for k in "ANSLM":
        o.append(f"| {N[k][i]} | " + ", ".join(f"{g.rstrip('=')} **{pal if gr != 'sin leer' else ('sin leer', 'not read')[i]}**{marca(gr, a)}" for g, pal, _, gr, a in sorted(F, key=lambda x: lugar(x[0])) if lugar(g)[0] == k) + " |")
    p = R / f; s = p.read_text(encoding="utf-8"); s = re.sub(r"(<!-- codigos -->\n).*?(<!-- /codigos -->)", lambda m: m[1] + "\n".join(o) + "\n" + m[2], s, flags=re.S); p.write_text(s, encoding="utf-8"); print("\n".join(o))
