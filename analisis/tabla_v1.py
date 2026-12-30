"""Tabla v1 (30-12-2026), cerrada antes de abrir las imágenes 2 y 3. No se corrige: los cambios van en una tabla nueva.

De dónde sale cada parte:
  PUB  cifra general de Felipe II de 1582 (Cg.12): clave de tttzqw con Gemini 4 Carbon (Cyphersolver, targets/sfondrati1583/key.tsv) y añadidos de Brice Dudout
       (key_addendum_2026-12-01.tsv). La cifra la describió antes Satoshi Tomokiyo.
  LET  regla de la letra siguiente (una letra suelta vale por la anterior del abecedario): Tomokiyo; probada por Dudout en targets/genova1418 (KEY-K1.md).
  P1   visto en la imagen 1 de esta carta: 25 = cl (también en los lectores de genova1418); la T grande, como la t.
Las palabras en código no tienen valor aquí: cortan el texto y no puntúan."""
import re

CONS = {"1": "b", "2": "d", "3": "f", "4": "h", "5": "j", "6": "g", "9": "c", "10": "l", "11": "n", "12": "p", "13": "r", "14": "t", "15": "x", "16": "z", "17": "y",
        "18": "u", "19": "s", "20": "qu", "22": "m", "23": "bl", "24": "br", "26": "cr", "27": "dr", "29": "fr", "31": "gr", "32": "pl", "33": "pr", "34": "tr", "60": "auis",
        "D": "ch", "N": "m", "ℓ": "d", "25": "cl", "{": "y"}
LET = dict(zip("abcdefghilmnopqrstvxyz", "z a b c d e f g h i l m n o p qu r s t u x y".split())) | {"T": "s"}
VOC = {"|": "a", "e": "e", "+": "i", ".": "o", "@": "u"}
CODA = {"'": "n", "^": "s", ",": "r", ":": "l", ";": "m", "*": ""}
SUELTO = {"7": "e", "f": "e", "8": "a", "Δ": "a", "5": "i", "21": "o", "18": "u", "17": "y", "{": "y", "3": "f", "2": "d", "9": "c", "14": "t", "19": "s", "16": "z", "15": "x", "10": "l",
          "11": "n", "13": "r", "31": "fa", "36": "fu", "41": "ha", "46": "hu", "56": "ju", "61": "ga", "66": "gu", "91": "ca", "96": "cu", "24": "di", "N": "me", "ℓ": "d", "p": "o", "b": "a"}


def valor(g, cons=CONS, let=LET, voc=VOC, suelto=SUELTO):
    """Letras de un signo; None si es palabra en código o no tiene valor; "" si está anulado."""
    g = g.rstrip("?")
    if "°" in g: return ""
    if "=" in g or "~" in g or "[" in g: return None
    m = re.fullmatch(r"(\d+|[A-Za-zΔℓ{])([|e+.@]*)([',;:^*]*)", g)
    if not m: return None
    b, v, c = m[1], m[2], m[3]
    fin = "".join(CODA[x] for x in c)
    if not v or (b in "78fΔ" and v == "."):                       # vocal o consonante sola; 7. y 8. = em, am
        if b not in suelto and b not in let: return None
        s = suelto.get(b) or let[b]
        s += "m" if v else ""
    else:
        k = cons.get(b) or (let.get(b) if b.isalpha() else None)
        if k is None or k in "aeio": return None
        s = "".join((k if i == 0 else "") + voc[x] for i, x in enumerate(v))
    if "*" in c and s[0] in "lrsf": s = s[0] + s
    return s + fin
