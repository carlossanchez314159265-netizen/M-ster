# Sesión 3 · Geotecnia I: perfiles de tensiones · 1,5 h

[← Sesión 2](<2 - Propagacion I - refraccion.md>) · [Volver al plan](README.md) · Siguiente: [Sesión 4 · Mareas →](<4 - Mareas y marea meteorologica (teoria).md>)

La geotecnia es lo más importante del examen. En el final ordinario del 13-01-2025, el ejercicio 2 era **un perfil de tensiones de 2,5 puntos** más 0,5 puntos del estado tensional en un punto. Esta sesión es para dejar ese tipo de ejercicio automático.

**Objetivo de cierre:** el ejercicio del examen de 2025 hecho sin mirar, con la tabla y los cinco perfiles dibujados, y bien la trampa del peso sumergido.

## Pasos

1. **Receta (15 min).** Mira la [foto 1 de tus apuntes, tensiones totales y efectivas](<../06-geotecnia/apuntes/apuntes_01_tensiones_y_autoevaluacion.jpg>). Lee la [receta](#receta) de abajo y cópiala a mano.
2. **[Problema G1](#g1-calentamiento) de calentamiento (20 min).** Dos estratos, números redondos.
3. **Examen del 13-01-2025, ejercicio 2/2 (35 min).** Abre el [PDF de ejercicios del profesor](<../examenes/2o parcial - Ejercicios del profesor (13-01-2026 y 13-01-2025).pdf>), página 5. Hazlo sin mirar: apartado a), con la tabla y los perfiles sobre el croquis, y apartado b), los tres cuadraditos. El profesor no da la solución: la tienes [abajo](#examen-13-01-2025-ejercicio-22).
4. **Corrige (10 min)** y apunta en qué te has equivocado.
5. **Rehaz lo fallado (10 min)** desde cero, sin mirar.

## Receta

1. **Dibuja el croquis** con las cotas: lámina de agua, estratos y profundidad desde la superficie del agua.
2. **Puntos a calcular:** el fondo (seabed), cada contacto **dos veces** (justo encima y justo debajo) y la base.
3. **σv total** = γw·(agua) + Σ γsat,i·bi. **Si te dan γsum (sumergido), γsat = γsum + γw.** Es la trampa del examen.
4. **u** = γw · (profundidad del punto bajo la superficie del agua).
5. **σ'v = σv − u** = Σ γsum,i·bi. Compruébalo por los dos caminos. En el fondo σ'v = 0: **la lámina de agua no cambia las efectivas**.
6. **σ'h = K₀·σ'v**, con el K₀ del estrato en que estás. **En cada contacto σ'h salta** porque cambia K₀.
7. **σh = σ'h + u**, así que también salta.
8. **Perfiles:** σv, u y σ'v son líneas rectas por tramos, sin saltos. σ'h y σh tienen un escalón en cada contacto.
9. **Estado en un punto:** tres cuadraditos. **σ**: σv arriba y abajo, σh a los lados. **σ'**: σ'v y σ'h. **u**: el mismo valor en las cuatro caras, porque el agua empuja igual en todas direcciones.

Usa el γw que dé el enunciado (en los exámenes, 10,25 kN/m³).

## G1. Calentamiento

Lámina de agua de 30 m (γw = 10 kN/m³). Bajo el fondo hay 4 m de arena (γsat = 19 kN/m³, K₀ = 0,5) y debajo 6 m de arcilla (γsat = 17 kN/m³, K₀ = 0,7). Calcula σv, u, σ'v, σ'h y σh en el fondo, en el contacto arena-arcilla y en la base de la arcilla, y dibuja los perfiles.

<details><summary>Solución</summary>

| Punto | σv (kPa) | u (kPa) | σ'v (kPa) | σ'h (kPa) | σh (kPa) |
|---|---|---|---|---|---|
| Fondo (z = 0) | 30·10 = 300 | 300 | 0 | 0 | 300 |
| Contacto, en la arena | 300 + 4·19 = 376 | 340 | 4·(19 − 10) = **36** | 0,5·36 = **18** | 358 |
| Contacto, en la arcilla | 376 | 340 | 36 | 0,7·36 = **25,2** | 365,2 |
| Base de la arcilla (z = 10 m) | 376 + 6·17 = 478 | 400 | 36 + 6·7 = **78** | 0,7·78 = **54,6** | 454,6 |

σ'h salta de 18 a 25,2 kPa en el contacto porque cambia K₀. Los 30 m de agua suman 300 kPa a σv y a u y se cancelan en σ'.

</details>

## Examen 13-01-2025, ejercicio 2/2

Enunciado en la [página 5 del PDF](<../examenes/2o parcial - Ejercicios del profesor (13-01-2026 y 13-01-2025).pdf>): 100 m de agua (γw = 10,25 kN/m³). Nivel 1: 10 m, γsat = 18,25 kN/m³, K₀ = 0,55. Nivel 2: 5 m, **γsum = 9,0 kN/m³**, K₀ = 0,65. Nivel 3: 15 m, γsat = 20,25 kN/m³, K₀ = 0,75.

<details><summary>Solución (mía: el profesor no la da)</summary>

**La trampa:** el nivel 2 da el peso **sumergido**. Para σv total hace falta el saturado: **γsat = 9,0 + 10,25 = 19,25 kN/m³**. Para σ'v se usa directamente γsum = 9,0. En los niveles 1 y 3, γsum = γsat − γw = 8,0 y 10,0 kN/m³.

**a) Perfiles** (z medida desde el fondo, en kPa):

| Punto | σv | u | σ'v | σ'h | σh |
|---|---|---|---|---|---|
| Fondo (z = 0) | 100·10,25 = **1025** | **1025** | **0** | **0** | **1025** |
| z = 10, nivel 1 | 1025 + 10·18,25 = **1207,5** | 110·10,25 = **1127,5** | 10·8 = **80** | 0,55·80 = **44** | **1171,5** |
| z = 10, nivel 2 | 1207,5 | 1127,5 | 80 | 0,65·80 = **52** | **1179,5** |
| z = 15, nivel 2 | 1207,5 + 5·19,25 = **1303,75** | 115·10,25 = **1178,75** | 80 + 5·9 = **125** | 0,65·125 = **81,25** | **1260** |
| z = 15, nivel 3 | 1303,75 | 1178,75 | 125 | 0,75·125 = **93,75** | **1272,5** |
| z = 30, base | 1303,75 + 15·20,25 = **1607,5** | 130·10,25 = **1332,5** | 125 + 15·10 = **275** | 0,75·275 = **206,25** | **1538,75** |

Comprobación: σv − u = σ'v en cada punto (p. ej., 1607,5 − 1332,5 = 275 ✓).

Sobre el croquis: σv, u y σ'v son rectas que cambian de pendiente en los contactos; σ'h y σh tienen un **escalón** en z = 10 m (44 → 52) y en z = 15 m (81,25 → 93,75).

**b) Centro del nivel 3** (z = 22,5 m bajo el fondo, 122,5 m bajo la superficie):

- σv = 1303,75 + 7,5·20,25 = **1455,6 kPa** · u = 122,5·10,25 = **1255,6 kPa**
- σ'v = 125 + 7,5·10 = **200 kPa** · σ'h = 0,75·200 = **150 kPa** · σh = 150 + 1255,6 = **1405,6 kPa**

Cuadraditos: **σ** con 1455,6 en vertical y 1405,6 en horizontal · **σ'** con 200 en vertical y 150 en horizontal · **u** con 1255,6 en las cuatro caras.

</details>

---

[← Sesión 2](<2 - Propagacion I - refraccion.md>) · [Volver al plan](README.md) · Siguiente: [Sesión 4 · Mareas →](<4 - Mareas y marea meteorologica (teoria).md>)
