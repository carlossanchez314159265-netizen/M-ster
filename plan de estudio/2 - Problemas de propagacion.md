# Sesión 2 · Problemas de propagación · 2 h

[← Sesión 1](<1 - Viento (teoria).md>) · [Volver al plan](README.md) · Siguiente: [Sesión 3 · Mareas →](<3 - Mareas y marea meteorologica (teoria).md>)

El problema largo del 2º parcial del curso pasado fue llevar un oleaje de indefinidas a un punto de la costa: **dispersión, asomeramiento y refracción**. Esta sesión es para que lo hagas de memoria.

**Objetivo de cierre:** el problema del examen y los problemas A y B hechos sin mirar, con H, θ, L, C y Cg bien en los tres.

## Pasos

1. **Receta (15 min).** Lee la [receta](#receta) de abajo y cópiala a mano en un papel. Ese papel lo usas en toda la sesión.
2. **Calentamiento (opcional, 20 min).** Ejercicio 1 de teoría de ondas (profundidad a partir de dos longitudes de onda), sin mirar: [enunciado](<../ejercicios-teoria-de-ondas/Ejercicio_1 - Teoria de ondas.pdf>) · solución en la Parte A de los [ejercicios resueltos](<../parcial 1/10 - Ejercicios resueltos (todos).pdf>). Si no te sale la dispersión con la calculadora, para aquí y repásala.
3. **El examen del curso pasado (30 min).** [Examen del 2º parcial 13-01-2026](<../examenes/Examen 2o Parcial 13-01-2026 - parte del 1er parcial (resuelto).pdf>), ejercicio 1, apartados a), b) y c) **completos, con refracción**. Tapa la solución. Al corregir, la refracción está en el recuadro «2º parcial» al final del apartado c): θm = 22,1°, Kr = 0,873, Hm = 6,25 m. Fíjate en las erratas del profesor que vienen al final.
4. **Descanso (10 min).**
5. **[Problema A](#problema-a) (25 min).** Directo: de indefinidas a dos profundidades.
6. **[Problema B](#problema-b) (20 min).** Al revés: te dan el oleaje medido en la costa y piden el de indefinidas.
7. **Rehacer fallos (20 min).** Lo que hayas fallado, otra vez desde cero sin mirar.
8. **Para la próxima vez.** Apunta en tu papel de fallos el paso concreto donde te has equivocado.

## Receta

1. **Indefinidas:** L₀ = gT²/2π · C₀ = L₀/T · Cg₀ = C₀/2. **T no cambia nunca.**
2. **Ángulo θ₀:** entre la dirección del oleaje y la **normal a las isobatas** (no con las isobatas). Si las isobatas van E–W, la normal es N–S.
3. **Dispersión en el punto:** ω² = g·k·tanh(kh), con ω = 2π/T. Resuélvela con la calculadora (SOLVE o Newton desde k₀ = ω²/g). Después: L = 2π/k, C = L/T.
4. **Régimen:** h/L < 1/20 reducidas · entre 1/20 y 1/2 intermedias · > 1/2 indefinidas. Si te dicen «suponga reducidas», hazlo, pero comprueba h/L y dilo.
5. **Grupo:** n = ½·[1 + 2kh/sinh(2kh)] · Cg = n·C (n = ½ en indefinidas, 1 en reducidas).
6. **Snell:** sen θ₀ / C₀ = sen θ / C → θ = arcsen(sen θ₀ · C/C₀). El oleaje gira hacia la normal: θ < θ₀.
7. **Coeficientes:** Ks = √(Cg₀/Cg) · Kr = √(cos θ₀ / cos θ).
8. **Altura:** H = H₀ · Ks · Kr.
9. **Comprueba:** θ disminuye hacia la costa; Kr < 1 siempre que haya giro; Ks puede salir algo menor que 1 en intermedias y crece hacia reducidas.

**Trampas:** recalcular T (no cambia) · medir θ con las isobatas en vez de con su normal · cambiar Ks por Kr (el profesor lo hizo en su solución) · usar la aproximación de reducidas sin comprobar h/L.

## Problema A

Un oleaje en profundidades indefinidas tiene **H₀ = 3 m, T = 10 s** y llega formando **θ₀ = 30°** con la normal a las isobatas, que son rectas y paralelas. Calcula L, C, Cg, θ, Ks, Kr y H en los puntos de **h = 10 m** y **h = 5 m**. Comenta cómo cambia Ks.

<details><summary>Solución</summary>

**Indefinidas:** L₀ = 9,81·10²/2π = **156,13 m** · C₀ = **15,61 m/s** · Cg₀ = **7,81 m/s**. ω = 0,6283 rad/s.

| | h = 10 m | h = 5 m |
|---|---|---|
| k (rad/m) | 0,06802 | 0,09284 |
| kh | 0,680 | 0,464 |
| L (m) | 92,37 | 67,68 |
| h/L | 0,108 → intermedias | 0,074 → intermedias |
| C (m/s) | 9,24 | 6,77 |
| n | 0,874 | 0,935 |
| Cg (m/s) | 8,07 | 6,33 |
| θ | 17,2° | 12,5° |
| Ks | 0,984 | 1,111 |
| Kr | 0,952 | 0,942 |
| **H (m)** | **2,81** | **3,14** |

Snell en h = 10 m: sen θ = sen 30°·9,24/15,61 = 0,296 → θ = 17,2°. Kr = √(cos 30°/cos 17,2°) = √(0,866/0,955) = 0,952.

**Comentario:** en h = 10 m, Cg (8,07) es **mayor** que Cg₀ (7,81), así que Ks < 1 y la ola baja un poco. Al seguir hacia la costa Cg disminuye y Ks pasa de 1: en h = 5 m la ola ya es más alta que en indefinidas. La refracción siempre la reduce (Kr < 1).

</details>

## Problema B

Una boya fondeada en **h = 15 m** mide un oleaje de **H = 2 m, T = 8 s** que llega formando **θ = 10°** con la normal a las isobatas (rectas y paralelas). Calcula la altura y la dirección de ese oleaje en indefinidas.

<details><summary>Solución</summary>

**Indefinidas:** L₀ = 9,81·8²/2π = **99,92 m** · C₀ = **12,49 m/s** · Cg₀ = **6,25 m/s**.

**En la boya:** ω = 0,7854 rad/s → k = 0,07682 rad/m (kh = 1,152) · L = **81,79 m** · h/L = 0,18 → intermedias · C = **10,22 m/s** · n = 0,732 · Cg = **7,49 m/s**.

**Snell hacia fuera:** sen θ₀ = sen 10°·C₀/C = 0,1736·12,49/10,22 = 0,212 → **θ₀ = 12,3°**. Lejos de la costa el oleaje está más girado.

**Coeficientes:** Ks = √(6,25/7,49) = 0,913 · Kr = √(cos 12,3°/cos 10°) = 0,996.

**Altura en indefinidas:** H₀ = H/(Ks·Kr) = 2/(0,913·0,996) = **2,20 m**.

Ojo: aquí se **divide** por Ks·Kr, porque vas de la costa hacia fuera.

</details>

---

[← Sesión 1](<1 - Viento (teoria).md>) · [Volver al plan](README.md) · Siguiente: [Sesión 3 · Mareas →](<3 - Mareas y marea meteorologica (teoria).md>)
