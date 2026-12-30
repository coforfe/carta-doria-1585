"""Dibujo esquemático de cinco signos de la carta, en español y en inglés.   python3 -I analisis/figura_signos.py ."""
import sys
from pathlib import Path
R = Path(sys.argv[1]).resolve() / "docs/img"; R.mkdir(parents=True, exist_ok=True)
A, N, K = "#1f3a5f", "#b3541e", "#111"
S = [("11", "+", "", "ni", ("11 = n", "cruz = i"), ("11 = n", "cross = i")),
     ("14", "e", "^", "tes", ("14 = t · gancho = e", "ángulo encima = s"), ("14 = t · hook = e", "angle above = s")),
     ("m", "+", "", "li", ("letra: la anterior, l", "cruz = i"), ("letter: the one before, l", "cross = i")),
     ("54", "", "", "armada", ("número sin marca", "= palabra entera"), ("number without a mark", "= a whole word")),
     ("bel", "", "", "nuncio", ("sílaba + l", "= palabra entera"), ("syllable + l", "= a whole word"))]
for k, f in ((0, "signos.svg"), (1, "signs.svg")):
    o = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 260" width="900" height="260" font-family="Georgia, \'Times New Roman\', serif" role="img" aria-label="11+ ni, 14e^ tes, m+ li, 54 armada, bel nuncio">', '<rect width="900" height="260" rx="10" fill="#fbf7ee"/>', '<g text-anchor="middle">']
    for i, (b, m, e, v, es, en) in enumerate(S):
        x = 95 + i * 178; t = es if k == 0 else en; w = 14 * len(b) + (12 if b == 'm' else 0); c = f'stroke="{N}" stroke-width="4" stroke-linecap="round" fill="none"'
        o.append(f'<text x="{x}" y="112" font-size="54" fill="{A}">{b}</text>')
        if m == "+": o.append(f'<path d="M{x+w+4} 98 h24 M{x+w+17} 86 v26" {c}/>')
        if m == "e": o.append(f'<path d="M{x+w+2} 100 h14 q12 -2 8 -12 q-8 -6 -11 6 l-4 18" {c}/>')
        if e == "^": o.append(f'<path d="M{x-10} 60 L{x} 46 L{x+10} 60" {c}/>')
        o += [f'<text x="{x}" y="160" font-size="15" fill="{A}">{t[0]}</text>', f'<text x="{x}" y="182" font-size="15" fill="{N}">{t[1]}</text>', f'<text x="{x}" y="230" font-size="30" fill="{K}">{v}</text>']
    (R / f).write_text("\n".join(o + ["</g></svg>"]) + "\n", encoding="utf-8")
