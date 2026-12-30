"""Prueba 4: la lista de CraigVG (Cyphersolver, aviso 5493, 30-12-2026), copiada entera, ¿va también en orden alfabético?   python3 -I analisis/prueba4_lista_5493.py .
No está sellada. La lista se hizo por el sentido en doce cartas de 1583 y no usa la idea del orden. Medida y control, los de la prueba 3 (una sola lista, y = i)."""
import random, re, sys
from pathlib import Path
R = Path(sys.argv[1]).resolve(); src = (R / "analisis/prueba3_codigos.py").read_text(encoding="utf-8"); exec(src[src.index("CONS = "):src.index('if sys.argv[2]')], (G := {"re": re, "unicodedata": __import__("unicodedata")}))
T = [x.split(" ", 1) for x in "sim Vuestra Señoria|sa mas|hom Su Alteza|ful para|95 como|58= Duque|him Su Majestad|hol persona|Co gente|gel parte|51 aqui|cem Señor|vul respuesta|38= despacho|40 agora|gal para que|com seruicio|yul Saboya|vil resolucion|xa muy|21= correo|40= despues|71= escudos|dul orden|57 assi|cel ocasion".split("|")]
V = sorted((G["lugar"](g), g, w) for g, w in T); W = [G["plano"](w) for _, _, w in V]; par = [(i, j) for i in range(len(V)) for j in range(i + 1, len(V))]
c = lambda w: sum(w[i] < w[j] for i, j in par); a, r, k = c(W), random.Random(20430005), 0
for _ in range(100000): w = W[:]; r.shuffle(w); k += c(w) >= a
s = f"{len(V)} palabras; pares en orden alfabético: {a} de {len(par)} ({a/len(par):.1%}); p = {(k+1)/100001:.6f}\n" + ", ".join(f"{g} {w}" for _, g, w in V) + "\n"
(R / "resultados/prueba4_lista_5493.txt").write_text(s, encoding="utf-8"); print(s)
