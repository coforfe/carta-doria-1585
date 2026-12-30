"""Prueba 1 (Doria a Felipe II, 21-12-1585): ¿la clave publicada (tabla v1) da castellano en las imágenes 2 y 3, copiadas a ciegas?

Uso:  python3 -I analisis/prueba1_paginas23.py . calibrar | comprobar <lector>     (lee transcripcion/p23_lector_<lector>.txt)

Reserva: la cifra de las imágenes 2 y 3. No se ha leído ni copiado antes de sellar la predicción.
Medida: castellano por letra (logaritmo medio de cada letra según las tres anteriores; modelo de letras del Quijote, 1.ª parte).
Las palabras en código, lo que está en claro y los signos sin valor cortan el texto y no puntúan: solo cuentan las sílabas. Los signos anulados se saltan.
Controles negativos: C = 1000 tablas con las consonantes barajadas entre las bases; V = las otras 119 maneras de repartir las cinco vocales entre las marcas.
Control positivo: 1000 veces, trozos del Quijote (2.ª parte) con las longitudes de los trozos y un 5 % de letras cambiadas.
Calibración: lo mismo con la imagen 1 (copiada con la clave delante), para saber si la medida distingue.
"""
import json, math, random, re, sys, unicodedata
from collections import Counter
from functools import lru_cache
from itertools import permutations
from pathlib import Path

ROOT = Path(sys.argv[1]).resolve(); FASE = sys.argv[2]
sys.path.insert(0, str(ROOT / "analisis")); sys.dont_write_bytecode = True
import tabla_v1 as T
SEED, N, RES, PRE = 20430001, 1000, ROOT / "resultados", "prueba1_paginas23"
ABC = "abcdefghilmnñopqrstuxz"


def plano(s):
    s = unicodedata.normalize("NFD", s.replace("ç", "z")).replace("n\u0303", "ñ").replace("N\u0303", "ñ")
    s = "".join(c for c in s if unicodedata.category(c) != "Mn").lower()
    s = s.replace("v", "u").replace("y", "i").replace("j", "i").replace("k", "c").replace("w", "u")
    return "".join(c for c in s if c in ABC)


TXT = (ROOT / "datos/referencia/pg2000_es_quijote.txt").read_text(encoding="utf-8")
i0, i1 = TXT.find("En un lugar de la Mancha"), TXT.rfind("Segunda parte del ingenioso caballero"); assert 0 < i0 < i1
MOD, OTRA = plano(TXT[i0:i1]), plano(TXT[i1:i1 + 900000])
N4, N3 = Counter(MOD[i:i + 4] for i in range(len(MOD) - 3)), Counter(MOD[i:i + 3] for i in range(len(MOD) - 2))
N2, N1 = Counter(MOD[i:i + 2] for i in range(len(MOD) - 1)), Counter(MOD)


@lru_cache(None)
def lp(c, x):
    p = (N1[x] + 1) / (len(MOD) + len(ABC))
    if c: p = (N2[c[-1:] + x] + 20 * p) / (N1[c[-1:]] + 20)
    if len(c) > 1: p = (N3[c[-2:] + x] + 20 * p) / (N2[c[-2:]] + 20)
    if len(c) > 2: p = (N4[c[-3:] + x] + 20 * p) / (N3[c[-3:]] + 20)
    return math.log(p)


def nota(tr):
    s = [lp(t[max(0, i - 3):i], x) for t in tr for i, x in enumerate(t)]
    return sum(s) / max(1, len(s))


def signos(f):
    """Lista de signos; None donde el texto se corta (código, texto en claro o signo sin valor)."""
    o = []
    for l in f.read_text(encoding="utf-8").splitlines():
        if not re.match(r"\d\.\d\d ", l): continue
        o += [None if T.valor(g) is None else g for g in re.sub(r"\{.+?\}", "|", l[5:]).split()]   # sin corte al final del renglón: las palabras siguen
    return o


def leer(gs, cons=T.CONS, let=T.LET, voc=T.VOC, suelto=T.SUELTO):
    o, cur = [], ""
    for g in gs:
        v = T.valor(g, cons, let, voc, suelto) if g else None
        if v is None: o.append(cur); cur = ""
        else: cur += v
    return [plano(x) for x in o + [cur] if plano(x)]


def controles(gs, r):
    C, V = [], []
    ck, lk = sorted(k for k in T.CONS), sorted(k for k in T.LET if T.LET[k] not in "aeio"); vk = sorted(T.VOC)
    for _ in range(N):
        cv = [T.CONS[k] for k in ck]; lv = [T.LET[k] for k in lk]; r.shuffle(cv); r.shuffle(lv); c, l = dict(zip(ck, cv)), {**T.LET, **dict(zip(lk, lv))}
        # las formas pegadas (31 = 3|, 41 = 4|…) y las consonantes sueltas siguen a su base
        su = {k: v for k, v in T.SUELTO.items() if v in ("a", "e", "i", "o", "u", "y")}
        su |= {k: c[k] for k in T.SUELTO if k in c and k not in su} | {k: c[k[0]] + T.VOC[{"1": "|", "4": "+", "6": "@"}[k[1]]] for k in ("31", "36", "41", "46", "56", "61", "66", "91", "96", "24")}
        C.append(nota(leer(gs, c, l, T.VOC, su)))
    for vv in permutations([T.VOC[k] for k in vk]):
        v = dict(zip(vk, vv))
        if v == T.VOC: continue
        su = dict(T.SUELTO) | {k: T.CONS[k[0]] + v[{"1": "|", "4": "+", "6": "@"}[k[1]]] for k in ("31", "36", "41", "46", "56", "61", "66", "91", "96", "24")}
        V.append(nota(leer(gs, T.CONS, T.LET, v, su)))
    return sorted(C), sorted(V)


def positivo(gs, r):
    largos, o = [len(t) for t in leer(gs)], []
    for _ in range(N):
        tr = []
        for n in largos:
            a = r.randrange(len(OTRA) - n); tr.append("".join(r.choice(ABC) if r.random() < .05 else c for c in OTRA[a:a + n]))
        o.append(nota(tr))
    return sorted(o)


def resumen(gs, r):
    x, (C, V), P = nota(leer(gs)), controles(gs, r), positivo(gs, r); m = lambda v: sum(v) / len(v)
    return dict(signos=len(gs), silabas_que_puntuan=sum(g is not None for g in gs), nota=round(x, 3), C=dict(media=round(m(C), 3), maximo=round(C[-1], 3)), V=dict(media=round(m(V), 3), maximo=round(V[-1], 3)),
                positivo=dict(p05=round(P[N // 20], 3), media=round(m(P), 3)), umbral=round(max(C[-1], V[-1], (m(C) + m(P)) / 2), 3), nota_sin_la_regla_de_la_letra=round(nota(leer(gs, T.CONS, {})), 3))


r = random.Random(SEED)
if FASE == "calibrar":
    c1 = signos(ROOT / "transcripcion/copia_p1_v1.txt")
    info = dict(prueba=1, semilla=SEED, reserva="cifra de las imágenes 2 y 3, copiada por dos lectores (A y B) que no ven la clave ni la otra copia",
                calibracion_imagen1=resumen(c1, r), calibracion_un_tercio=resumen(c1[:100], r),
                prediccion="En las dos copias ciegas, por separado, la nota de la tabla v1 supera el umbral: la mejor de 1000 tablas con las consonantes barajadas, la mejor de las otras 119 maneras de repartir las vocales y el punto medio entre los controles C y positivo. Además tienen valor al menos el 85 % de los signos.",
                la_refuta="Que en una de las dos copias la nota sea igual o menor que su umbral, o que tenga valor menos del 85 % de los signos.")
    (RES / f"{PRE}_prediccion.json").write_text(json.dumps(info, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    (RES / f"{PRE}_al_registrar.py.txt").write_text(Path(__file__).read_text(encoding="utf-8") + "\n# ---- tabla_v1.py ----\n" + (ROOT / "analisis/tabla_v1.py").read_text(encoding="utf-8"), encoding="utf-8")
    print(json.dumps(info, ensure_ascii=False, indent=1))
else:
    L = sys.argv[3]; gs = signos(ROOT / f"transcripcion/p23_lector_{L}.txt"); d = resumen(gs, r); f = d["silabas_que_puntuan"] / d["signos"]
    t = json.dumps(d, ensure_ascii=False, indent=1) + f"\nsignos con valor: {f:.1%}\nresultado: {'SÍ' if d['nota'] > d['umbral'] and f >= .85 else 'NO'}\n\ntrozos leídos:\n" + "\n".join(leer(gs)) + "\n"
    (RES / f"{PRE}_lector_{L}_resultado.txt").write_text(t, encoding="utf-8"); print(t)
