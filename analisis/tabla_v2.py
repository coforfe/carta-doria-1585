"""Tabla v2 (30-12-2026): la v1 y lo que se vio después, al leer las imágenes 2 y 3. No cuenta como prueba.
35 = y (también con vocal: 35| ya); 14 sola = t; T grande = s; la e detrás de una palabra en código y las demás marcas dan su terminación (va|^ = much-as).
36, me, re y ne son aquí palabras en código, no fu, le, que, me: lo pide el sentido (36 = acá, dos veces)."""
from tabla_v1 import *
CONS = CONS | {"35": "y"}
import tabla_v1 as _T
CODIGO = {"36", "me", "re", "ne"}
def valor(g): return None if g in CODIGO else _T.valor(g, CONS)
