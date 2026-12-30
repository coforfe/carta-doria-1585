"""Prueba 3 (Doria, 21-12-1585): las palabras que un lector proponga solo por el sentido para los códigos de esta carta, ¿caen en orden alfabético?

Uso:  python3 -I analisis/prueba3_codigos.py . sellar | comprobar
El lector recibe el texto de las tres páginas con los códigos como huecos numerados al azar, sin su forma (no ve «xal» ni «58=»): no puede deducir el orden ni usar listas publicadas.
Lee transcripcion/lector_sentido.tsv (código, palabra, seguridad: alta, media o baja). Cuentan las propuestas de seguridad alta o media.
Orden de los códigos: A números solos < N números subrayados < S sílabas < L sílaba + l < M sílaba + m; dentro, por número o por consonante y vocal.
Medida: pares de códigos distintos con palabras distintas que siguen el alfabeto / pares totales, en una sola lista. La y cuenta como i (criterio estricto) .
Control: 100000 repartos al azar de las palabras entre los códigos."""
import json, random, re, sys, unicodedata
from pathlib import Path
R = Path(sys.argv[1]).resolve(); SEED, N, PRE = 20430003, 100000, R / "resultados/prueba3_codigos"
CONS = ["", "b", "c", "d", "f", "g", "h", "j", "l", "m", "n", "p", "qu", "r", "s", "t", "v", "x", "y", "z"]
def plano(s):
    s = s.lower().replace("ç", "z"); s = "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn")
    return re.sub("[^a-z]", "", s.replace("y", "i").replace("v", "u").replace("j", "i").replace("h", "h"))
def lugar(g):
    m = re.match(r"(\d+)(=?)", g)
    if m: return (1 if m[2] else 0, int(m[1]), 0)
    m = re.match(r"(qu(?=[aeiou])|[a-z])([aeiou])([lm]?)", g.lower()); return ({"": 2, "l": 3, "m": 4}[m[3]], CONS.index(m[1]), "aeiou".index(m[2]))
if sys.argv[2] == "sellar":
    d = dict(prueba=3, semilla=SEED, prediccion="Al menos el 80 % de los pares van en orden alfabético y p < 0,001.", la_refuta="Menos del 80 % de los pares, o p igual o mayor que 0,001.",
             nota="Escrita con la imagen 1 leída y sin abrir la cifra de las imágenes 2 y 3. El lector no sabrá de la hipótesis ni verá la forma de los códigos.")
    Path(f"{PRE}_prediccion.json").write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    Path(f"{PRE}_al_registrar.py.txt").write_text(Path(__file__).read_text(encoding="utf-8"), encoding="utf-8"); sys.exit()
F = [l.split("\t") for l in (R / "transcripcion/lector_sentido.tsv").read_text(encoding="utf-8").splitlines() if l and l[0] != "#"]
V = sorted((lugar(g), g, w) for g, w, s, *_ in F if s.strip() in ("alta", "media")); W = [plano(w) for _, _, w in V]
par = [(i, j) for i in range(len(V)) for j in range(i + 1, len(V)) if V[i][0] != V[j][0] and W[i] != W[j]]
c = lambda w: sum(w[i] < w[j] for i, j in par)
a, r, peor = c(W), random.Random(SEED), 0
for _ in range(N): w = W[:]; r.shuffle(w); peor += c(w) >= a
p = (peor + 1) / (N + 1); s = f"códigos con propuesta alta o media: {len(V)} de {len(F)}\npares en orden alfabético: {a} de {len(par)} ({a/len(par):.1%}); p = {p:.6f}\nresultado: {'SÍ' if a / len(par) >= .8 and p < .001 else 'NO'}\n" + "\n".join(f"{g}\t{w}" for _, g, w in V) + "\n"
Path(f"{PRE}_resultado.txt").write_text(s, encoding="utf-8"); print(s)
