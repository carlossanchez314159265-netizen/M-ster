# Sesión 6 · Propagación II: difracción y reflexión · 1,75 h

[← Sesión 5](<5 - Geotecnia II - Mohr y polo.md>) · [Volver al plan](README.md) · Siguiente: [Sesión 7 · Corrientes y nivel del mar →](<7 - Corrientes y nivel del mar (teoria).md>)

Los ejercicios 6 y 7 de clase llevan el oleaje hasta el morro de un dique y después lo meten detrás con las **tablas de difracción**. El 7 junta todo: indefinidas, refracción hasta el morro, difracción hasta un punto abrigado y longitud de dique necesaria.

**Objetivo de cierre:** el ejercicio 7 hecho sin mirar hasta el apartado 3, y saber leer e interpolar las tablas.

## Pasos

1. **Repaso de la sesión 2 (10 min).** Sin mirar, escribe la [receta de refracción](<2 - Propagacion I - refraccion.md#receta>).
2. **Receta de difracción (10 min).** Lee la [receta](#receta) de abajo y mira el dibujo de la primera página de las [tablas de difracción](<../07-propagacion/Tablas de difraccion.pdf>): ahí se ven θ, α, R y L.
3. **Ejercicio 6 (20 min).** [Enunciado y solución](<../07-propagacion/Ejercicio 6 - Propagacion de oleaje (difraccion).pdf>). Tapa la página 2. Busca en las tablas los K_D de θ = 130° y 140° con α = 0°.
4. **Ejercicio 7 (40 min).** [Enunciado y solución](<../07-propagacion/Ejercicio 7 - Propagacion de oleaje (refraccion y difraccion).pdf>). Hazlo sin mirar los apartados 1 a 3; el apartado 4 (tanteo de b) léelo resuelto. Al corregir, mira los [comentarios](#comentarios-al-ejercicio-7).
5. **Teoría de transformación (20 min).** En las [diapositivas](<../07-propagacion/Oceanografia - Bloque 2 - Transformacion del oleaje.pdf>), págs. 41–57 (difracción), 59–66 (refracción-difracción) y 68–71 (reflexión). Luego escribe las [preguntas TO6 a TO9](#preguntas-de-transformación-del-oleaje).
6. **Rehaz lo fallado (10 min).**

## Receta

1. **Oleaje en el morro (M):** como en la sesión 2 (indefinidas → dispersión en h → Snell → Ks, Kr → H_M).
2. **Geometría de la difracción** (dibujo de las tablas): el dique va de su arranque al morro.
   - **θ:** ángulo entre el dique y la dirección de avance del oleaje, medido desde el dique. Si el oleaje llega con θ_M respecto a la normal del dique, **θ = 90° + θ_M** (o 90° − θ_M, según de qué lado venga: haz el dibujo).
   - **R:** distancia del **morro** al punto P. **α:** ángulo en el morro entre el dique y la recta morro–P.
   - **R/L**, con la L del oleaje en esa profundidad (no L₀).
3. **Tablas:** una tabla por cada θ (de 10° en 10°), con filas de R/L y columnas de α. Lee los cuatro valores que rodean tu caso e **interpola dos veces** (primero en α o R/L, luego en θ).
4. **Altura en P:** **H_P = K_D · H_M**.
5. **Al revés** (cuánto alargar el dique, o a qué distancia atracar): K_D necesario = H_admisible/H_M; tantea la geometría hasta que K_D de las tablas baje a ese valor.

**Trampas:** usar L₀ en R/L · medir α o θ desde la normal en vez de desde el dique · olvidar que, al alargar el dique, cambian a la vez R y α.

## Comentarios al ejercicio 7

He repetido las cuentas del profesor y cuadran:

- **1.** NW con la costa mirando al norte: **θ₀ = 45°**. L₀ = **306,0 m**, C₀ = **21,86 m/s**, Cg₀ = **10,93 m/s**.
- **2.** En h = 10 m: L = **133,9 m**, C = **9,56 m/s**, Cg = **8,93 m/s**, θ_M = **18,0°**, Ks = 1,106, Kr = 0,862 → **H_M = 2,39 m**.
- **3.** θ = 90° + 18,0° = **108,0°**; P está a 270 m en horizontal y 300 m en vertical del morro → **R = 403,6 m** (R/L ≈ 3) y **α = 48,0°**. Con las tablas, K_D ≈ 0,139 → **H_P = 0,33 m > 0,2 m: no cumple**.
- **4.** Hace falta K_D ≤ 0,2/2,385 = 0,084. Con b = 500 m, K_D = 0,082; con **b = 480 m, K_D = 0,0837**, que ya cumple: **b ≈ 480 m**.

Lo que debes llevar automático: el dibujo con θ, α y R, y la doble interpolación en las tablas.

## Preguntas de transformación del oleaje

Escribe cada una en 3 a 5 líneas. Las TO1 a TO5 están en la [sesión 2](<2 - Propagacion I - refraccion.md#preguntas-de-transformación-del-oleaje>).

**TO6. ¿Qué es la difracción, cuándo importa y con qué hipótesis se resuelve?**

<details><summary>Respuesta modelo</summary>

Es la **cesión lateral de energía**, perpendicular a la dirección de propagación, cuando la amplitud tiene una **discontinuidad o grandes variaciones a lo largo de la cresta**: detrás de un dique o donde la refracción produce singularidades. Cambian H y la dirección. Importa sobre todo en el **diseño de puertos** (agitación en el abrigo). La teoría supone **teoría lineal y fondo horizontal**; queda la **ecuación de Helmholtz**, con solución de **Sommerfeld** para un dique semiinfinito (Penney y Price para incidencia oblicua), que es la base de las **tablas de K_D**.

</details>

**TO7. ¿Qué es la refracción-difracción y la ecuación de la pendiente suave (mild slope)?**

<details><summary>Respuesta modelo</summary>

En **fondo irregular** la refracción produce grandes variaciones de altura y aparece difracción: hay que resolver las dos a la vez. La **ecuación de la pendiente suave (Berkhoff, 1972)** supone que **la profundidad varía poco en una longitud de onda** (pendiente máxima ≈ 1:3) y teoría lineal; incluye asomeramiento, refracción, difracción y refracción-difracción. Versión **elíptica** para **puertos** y zonas semiencerradas (MSP); versión **parabólica** para **zonas abiertas y playas** (OLUCA, REF/DIF).

</details>

**TO8. Reflexión: ¿cómo se mide y qué valores tiene en distintas estructuras?**

<details><summary>Respuesta modelo</summary>

El oleaje choca con un obstáculo y vuelve: **R = Hr/Hi**. Con **R = 1** (pared vertical) se forma una **onda estacionaria**; con R < 1, cuasiestacionaria. Valores (Goda): **dique vertical no rebasable 0,7–1**, rebasable 0,5–0,7, **talud de escollera 0,3–0,6**, bloques de hormigón 0,3–0,5, vertical disipador 0,3–0,8 y **playa natural 0,05–0,2**. En taludes depende del **número de Iribarren** (Battjes, Seelig).

</details>

**TO9. ¿Qué tipos de rotura hay y cómo se predicen con el número de Iribarren?**

<details><summary>Respuesta modelo</summary>

**Ir₀ = tan α/√(H₀/L₀)** compara la pendiente con el peralte de la ola. **Descrestamiento** (Ir₀ < 0,5): playa tendida, rotura progresiva, **playa disipativa**, R < 0,1. **Voluta** (0,5–2,5): la cresta se enrolla, R 0,1–0,3. **Colapso** (2,5–3,0): el pie de la ola se desploma, R 0,3–0,6. **Oscilación** (> 3,0): talud empinado, casi no rompe y **refleja mucho**, R > 0,6. **A más Iribarren, menos disipación y más reflexión.**

</details>

---

[← Sesión 5](<5 - Geotecnia II - Mohr y polo.md>) · [Volver al plan](README.md) · Siguiente: [Sesión 7 · Corrientes y nivel del mar →](<7 - Corrientes y nivel del mar (teoria).md>)
