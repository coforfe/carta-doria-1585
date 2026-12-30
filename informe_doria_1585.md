# Informe: la carta en cifra de Juan Andrea Doria a Felipe II (21 de diciembre de 1585)

Archivo General de Simancas, EST,LEG,1418,77; [PARES 3582510](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/3582510).
Estudio histórico, lingüístico y paleográfico. «Cifra», «clave» y «descifrar» se refieren solo a estos textos. Escrito el 2026-12-30.

## La idea general

La carta usa la cifra general de Felipe II de 1582, cuya clave ya estaba publicada en Cyphersolver. Se copió la primera página con esa clave, se cerró la tabla y se apartaron las
otras dos páginas. La tabla las lee. Las palabras en código que faltaban se buscaron por el sentido y por una regla que se vio aquí: van en orden alfabético.

## Qué es de quién

- **La clave de las sílabas y tres palabras** (carta, cosa, manera): tttzqw, con Gemini 4 Carbon (`sfondrati1583` en Cyphersolver), con añadidos de Brice Dudout.
- **La regla de la letra siguiente:** Satoshi Tomokiyo; la probó Dudout en `genova1418`.
- **«Parte»:** Dudout, con una carta que se conserva en dos despachos. **Catorce palabras más** las habían propuesto por el sentido los lectores de Dudout (`genova1418`, `sfondrato1582`) o
  estaban como posibles en `sfondrati1583`.
- **«Para que» y «después»:** las publicó CraigVG el mismo 30 de diciembre (aviso 5493), antes de esta lectura. Las sacamos aquí sin conocer su lista.
- **25 = cl:** la habían visto los lectores de `genova1418`; aquí se confirma.
- **De aquí:** 30 palabras en código (22 seguras por el sentido y 8 probables), el orden alfabético y la lectura.
- No hemos encontrado ninguna lectura anterior publicada (2026-12-30).

## La copia de los signos

- En el visor de PARES, sin descargar nada. Reglas: [`protocolo_transcripcion_v1.md`](analisis/protocolo_transcripcion_v1.md).
- **Página 1:** un lector, un modelo de Claude que conocía la clave. No es ciega.
- **Páginas 2 y 3:** dos lectores, también modelos de Claude, que no conocían la clave ni la otra copia. 613 signos cada uno; difieren en 5. Las copias no se han tocado. Las decisiones están en
  [`consenso_v2.txt`](transcripcion/consenso_v2.txt), que solo cambia un signo respecto a la v1 (1.15, «Jim» y no «Jum»).

## Pruebas

### Prueba 1 · ¿Da castellano la clave publicada en las páginas 2 y 3, apartadas antes? (2026-12-30)

- **Script:** `analisis/prueba1_paginas23.py` · **Semilla:** 20430001 · **Predicción sellada:** sí, commit `d9e9c59`.
- **Resultados:** `resultados/prueba1_paginas23_*`.

**Antes de mirar.** La medida es la nota media por letra en un modelo de letras del *Quijote*. Se predijo que, en las dos copias ciegas, la clave superaría a la mejor de 1.000 tablas con las
consonantes barajadas, a las otras 119 maneras de repartir las vocales y al punto medio entre los controles; y que tendrían valor al menos el 85 % de los signos. La refutaría que en una de las
dos fallase algo de eso.

**Resultado.** Se cumple en las dos.

| Copia | Clave | Mejor con consonantes barajadas | Mejor con vocales barajadas | Signos con valor |
|:---:|:---:|:---:|:---:|:---:|
| A | −2,030 | −2,788 | −2,314 | 89,7 % |
| B | −2,033 | −2,788 | −2,321 | 89,9 % |

**Límite.** Mide si parece castellano, no si cada palabra está bien. La página 3 se había visto antes en pequeño, para contar páginas, sin leerla.

### Prueba 2 · ¿Van en orden alfabético las palabras en código de listas ajenas? (2026-12-30)

- **Script:** `analisis/prueba2_orden_alfabetico.py` · **Semilla:** 20430002 · **Predicción sellada:** no.
- **Resultados:** `resultados/prueba2_orden_alfabetico.txt`.

**Antes de mirar.** Las cartas de Sfondrato de 1581, con otra tabla, tienen sus palabras en código por orden alfabético. Se quiso ver si aquí pasa lo mismo, en listas que no usaron la idea. Si no
fuera así, iría en orden la mitad de los pares.

**Resultado.**

| Lista | Palabras | Pares en orden | p |
|:---|:---:|:---:|:---:|
| (a) Valores firmes: clave publicada y carta con dos despachos | 9 | 6 de 6 (100 %) | 0,02 |
| (b) Lectores de `genova1418`, por el sentido | 33 | 97 de 102 (95 %) | 0,00001 |
| (c) Lectores de `sfondrato1582`, por el sentido | 11 | 17 de 17 (100 %) | 0,0002 |

Son los pares dentro de cada serie. Las series son cinco (números solos, números subrayados, sílabas, sílaba + l y sílaba + m) y además se siguen una a otra.

**Límite.** No está sellada. Las listas (b) y (c) son propuestas, no valores comprobados.

### Prueba 3 · ¿Cumple el orden un lector que no ve los códigos de esta carta? (2026-12-30)

- **Script:** `analisis/prueba3_codigos.py` · **Semilla:** 20430003 · **Predicción sellada:** sí, commit `0683138`.
- **Resultados:** `resultados/prueba3_codigos_*`.

**Antes de mirar.** Un lector recibe la carta en castellano con los códigos cambiados por huecos numerados al azar ([texto dado](transcripcion/huecos_para_lector.txt)). Propone una palabra para
cada hueco, sin saber la idea. Se predijo que al menos el 80 % de los pares iría en orden y que p sería menor que 0,001. La refutaría cualquiera de las dos cosas.

**Resultado.** Se cumple. El lector propuso con seguridad alta o media 47 de 51 palabras. Van en orden 1.014 de 1.078 pares (94,1 %); p = 0,00001.

**Límite.** Es también un modelo de Claude, y el texto de los huecos lo preparó quien ya tenía sus valores.

### Prueba 4 · ¿Cumple el orden la lista que publicó CraigVG? (2026-12-30)

- **Script:** `analisis/prueba4_lista_5493.py` · **Semilla:** 20430005 · **Predicción sellada:** no.
- **Resultados:** `resultados/prueba4_lista_5493.txt`.

**Antes de mirar.** El aviso 5493 da 26 palabras en código para seis cartas de 1583, sacadas por el sentido y sin mencionar ningún orden. Se copió la lista entera, sin quitar nada.

**Resultado.** Van en orden 324 de 325 pares (99,7 %); p = 0,00001.

**Límite.** No está sellada, y al leer la lista ya se había visto por encima que encajaba. La medida solo le pone número.

## La lectura y los códigos

- Los valores propios se escribieron ([`codigos_v1.tsv`](transcripcion/codigos_v1.tsv)) antes de ver las propuestas del lector. Después se cambiaron tres: «jom», tampoco (no también);
  «jim», también; «pam», Venecia (antes sin leer). La lista final es [`codigos_v2.tsv`](transcripcion/codigos_v2.tsv).
- **Donde el lector y nosotros diferimos:** «qui», Senado o lugar: lo decide una carta ajena («hacia esse lugar»); «hol», nuncio o persona: otras tres lecturas dan persona; «do», poderosa o grande;
  «29=», cargo o cuidado; «ne», príncipe o nada.
- **Seguridad:** 566 palabras cifradas; 557 seguras (98,4 %), 8 probables (1,4 %), 1 sin leer. [Palabra a palabra](resultados/lectura_v2.txt).
- **De dónde sale cada signo:** 812 de 924 (87,9 %) son sílabas de la clave publicada. [Signo a signo](resultados/recuento_signos.txt).

## Cotejo con cartas ajenas

Se probaron los valores nuevos en las transcripciones publicadas de las cartas de Sfondrati de 1583, solo leyéndolas. Encajan: «62», aunque («y aunque en esto como en todo»); «tu», mismo («con este
mismo correo»); «dem», siempre («haverle yo conoscido siempre»). No se ha hecho con ellos ninguna medida.

## Límites y lo que falta

- La página 1 no tiene copia ciega.
- Ocho palabras probables y una sin leer.
- El descifrado de la época puede existir. La ficha de PARES no lo menciona, y buscando por remitente y año no ha aparecido. NO VERIFICADO en el legajo.
- La lista original de la cifra general puede estar en Devos (1950) o Jensen (1964), que no hemos visto. NO VERIFICADO.
- Falta la revisión de una persona experta.
