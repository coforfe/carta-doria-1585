"""Prueba 2: ¿van por orden alfabético las palabras en código de la cifra general de 1582 (Cg.12)?   Uso: python3 -I analisis/prueba2_orden_alfabetico.py .
La idea viene de la tabla de Génova de 1577 (carta-sfondrato-1581) y se vio aquí al leer la imagen 1 (no está sellada). Se mide con listas ajenas, que no la usaron, copiadas enteras:
(a) valores firmes: los de la clave publicada (sfondrati1583/key.tsv, tttzqw) y los que Brice Dudout sacó de una carta con dos despachos (genova1418/no15/TWIN-VALUES.tsv);
(b) los que propusieron por el sentido los dos lectores de Dudout en las cartas de Mendoza de 1585 (genova1418/NOTES.md, 25-12-2026; sin «yu», en la que no coinciden);
(c) los que propusieron por el sentido otros dos lectores suyos en las cartas de Sfondrato de 1582 (sfondrato1582/NOTES.md, 24-12-2026).
Series: A números solos; N números subrayados; S sílabas; L sílaba + l; M sílaba + m. Dentro de cada sílaba, orden de consonante y luego de vocal.
Medida: pares de la misma serie que siguen el alfabeto / pares totales. Control: 100000 repartos al azar de las palabras dentro de su serie.
Además, el orden de las series entre sí: pares de series distintas en el orden A < N < S < L < M.
Las palabras van como las escriben ellos, con una excepción: «caballos» como «cauallos», que es como se escribía."""
import random, re, sys, unicodedata
from pathlib import Path
R = Path(sys.argv[1]).resolve(); SEED, N, Y = 20430002, 100000, False
A1 = "79 carta|23= cosa|quol qual|xe manera|78 cargo|gel parte|po liga|53 Argel|24= cossarios|dum soldados".split("|")
B1 = """58= Duque|ful para|rum V.Md|95 como|sa mas|nul principe|77 cardenal|fol Papa|xel Reyna|xal Rey|xil reyno|com seruicio|pum hereges|99= Francia|Co gente|Ma instancia|55 armas|dul orden|quie lugares|sole razones
vil resolucion|hem Su Santidad|yel Roma|78= estado|48= dinero|71= escudo|84 catolico|21= correo|va mucho|xa muy|57 assi|51 aqui|85 cauallos""".replace("\n", "|").split("|")
C1 = "58= Duque|rum V.Md|xal Rey|xel Reyna|yu negocio|74= España|78= estado|92= Flandes|ful para|lol porque|hil pero|xa muy|95 como".split("|")
CONS = ["", "b", "c", "d", "f", "g", "h", "j", "l", "m", "n", "p", "qu", "r", "s", "t", "v", "x", "y", "z"]
def plano(s):
    s = {"V.Md": "vuestra magestad"}.get(s, s).lower().replace("ç", "z")
    s = "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn")
    return (s if Y else s.replace("y", "i")).replace("v", "u").replace("j", "i").replace(" ", "")
def clase(g):
    if re.fullmatch(r"\d+", g): return "A", (int(g),)
    if re.fullmatch(r"\d+=", g): return "N", (int(g[:-1]),)
    m = re.fullmatch(r"(qu(?=[aeiou])|[a-z])([aeiou])([lm]?)e?", g.lower()); return {"l": "L", "m": "M"}.get(m[3], "S"), (CONS.index(m[1]), "aeiou".index(m[2]))
def series(pares):
    D = {}
    for g, w in pares: k, l = clase(g); D.setdefault(k, []).append((l, g, w))
    return {k: sorted(v) for k, v in sorted(D.items()) if len(v) > 1}
def cuenta(v): return sum(v[i] < v[j] for i in range(len(v)) for j in range(i + 1, len(v))), sum(v[i] != v[j] for i in range(len(v)) for j in range(i + 1, len(v)))
def prueba(nombre, pares, r):
    D = series(pares); P = [[plano(w) for _, _, w in v] for v in D.values()]; a, t = (sum(x) for x in zip(*map(cuenta, P))); peor = 0
    for _ in range(N):
        c = 0
        for v in P: w = v[:]; r.shuffle(w); c += cuenta(w)[0]
        peor += c >= a
    o = [f"{nombre}: {sum(map(len, P))} palabras; pares en orden alfabético: {a} de {t} ({a/t:.1%}); al azar se espera la mitad; p = {(peor + 1) / (N + 1):.6f}"]
    for k, v in D.items(): x, y = cuenta([plano(w) for _, _, w in v]); o.append(f"  {k} {x}/{y}: " + ", ".join(f"{g} {w}" for _, g, w in v))
    return o
def entre(pares):
    D = series(pares); K = [k for k in "ANSLM" if k in D]; a = t = 0
    for i, x in enumerate(K):
        for y in K[i + 1:]: a += sum(plano(u[2]) < plano(w[2]) for u in D[x] for w in D[y]); t += len(D[x]) * len(D[y])
    return f"  entre series: {a} de {t} ({a/t:.0%})"
r = random.Random(SEED); T = lambda L: [x.split(" ", 1) for x in L]
s = "\n".join(prueba("(a) valores firmes", T(A1), r) + [entre(T(A1)), ""] + prueba("(b) lectores de genova1418", T(B1), r) + [entre(T(B1)), ""] + prueba("(c) lectores de sfondrato1582", T(C1), r) + [entre(T(C1))]) + "\n"
Y = True; r = random.Random(SEED)
s += "\nLo mismo con la y como letra propia, la última antes de la z (rey, reyna y reyno van entonces detrás de resolucion):\n" + "\n".join(prueba(n, T(L), r)[0] for n, L in (("(a)", A1), ("(b)", B1), ("(c)", C1))) + "\n"
(R / "resultados/prueba2_orden_alfabetico.txt").write_text(s, encoding="utf-8"); print(s)
