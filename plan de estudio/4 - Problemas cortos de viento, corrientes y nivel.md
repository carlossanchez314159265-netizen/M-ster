# Sesión 4 · Problemas cortos de viento, corrientes y nivel · 1,5 h

[← Sesión 3](<3 - Mareas y marea meteorologica (teoria).md>) · [Volver al plan](README.md) · Siguiente: [Sesión 5 · Corrientes y nivel del mar →](<5 - Corrientes y nivel del mar (teoria).md>)

Las diapositivas de los Bloques 3 y 4 traen ejemplos numéricos con fórmulas de una línea. No sé si caerán como problema, pero pueden aparecer dentro de una pregunta de teoría («estima cuánto sube el nivel…»), y además te sirven para entender de qué depende cada cosa. Son problemas nuevos, no de exámenes.

**Objetivo de cierre:** los 12 problemas obligatorios hechos en unos 5 minutos cada uno y corregidos. Los «opcional» solo si te sobra tiempo.

## Pasos

1. **Fórmulas (10 min).** Copia en un papel las de la [tabla](#fórmulas). Intenta recordar de qué depende cada una antes de mirar.
2. **Problemas 1 a 8 (40 min).** Viento. [Ir a los problemas](#problemas-de-viento).
3. **Problemas 9 a 16 (35 min).** Nivel del mar y corrientes. [Ir a los problemas](#problemas-de-nivel-y-corrientes).
4. **Fallos (5 min).** Anota los fallos en tu papel.

## Fórmulas

| Qué | Fórmula | Diapositiva (pág. del PDF) |
|---|---|---|
| Densidad del aire | ρ = p/(Rd·T), Rd = 287 J/(kg·K) | B3, pág. 9 |
| Coriolis | f = 2Ω sen φ, Ω = 7,29·10⁻⁵ rad/s | B3, pág. 11 |
| Viento geostrófico | Vg = Δp/(ρ·f·d) | B3, pág. 11 |
| Perfil logarítmico | U(z) = (u*/κ)·ln(z/z₀), u* = U₁₀·√C₁₀, κ = 0,4 | B3, pág. 17 |
| Ley potencial | U(z) = U₁₀·(z/10)^0,12 | B3, pág. 18 |
| Promedios (a 10 m, U₀ = 20 m/s) | racha 3 s ×1,32 · 1 min ×1,19 · 10 min ×1,08 respecto a 1 h | B3, pág. 24 |
| Potencia eólica | P = ½·ρ·A·U³ · Betz 16/27 | B3, pág. 47 |
| Probabilidad en la vida útil | P = 1 − (1 − 1/T)^N | B3, pág. 50 |
| Barómetro invertido | Δη ≈ −Δp/(ρg) ≈ −1 cm/hPa | B4, pág. 24 |
| Sobreelevación por viento | Δη ≈ τ·L/(ρ·g·h), τ = ρa·CD·U₁₀² | B4, pág. 25 |
| Seiche (modo 1) | cerrada T = 2L/√(gh) · abierta T = 4L/√(gh) | B4, pág. 26 |
| Transporte de Ekman | M = τ/(ρ·f) [m²/s] | B4, pág. 31 |
| Corriente geostrófica | f·U = g·Δη/Δx | B4, pág. 33 |
| Corriente frente a viento | U_viento ≈ 29·U_corriente (misma fuerza) | B4, pág. 35 |
| Factor de forma | F = (K1 + O1)/(M2 + S2) | B4, pág. 18 |

Diapositivas: [Bloque 3](<../04-viento/Oceanografia - Bloque 3 - Viento y variables atmosfericas.pdf>) · [Bloque 4](<../05-corrientes-y-nivel-del-mar/Oceanografia - Bloque 4 - Corrientes y nivel del mar.pdf>). Usa ρagua = 1025 kg/m³, ρaire = 1,225 kg/m³ y g = 9,81 m/s² salvo que se diga otra cosa.

## Problemas de viento

**1 (opcional). Densidad del aire.** Un día de invierno el aire está a 0 °C y 1030 hPa. ¿Cuál es su densidad? ¿Cuánto mayor es la carga de viento respecto al valor de proyecto (1,225 kg/m³) con la misma velocidad?

<details><summary>Solución</summary>

ρ = 103 000/(287·273,15) = **1,314 kg/m³**. La carga va con ρ·U², así que es 1,314/1,225 = **1,073 → un 7 % mayor**.

</details>

**2. Viento geostrófico.** En una carta, a 40° N, las isobaras están separadas 4 hPa cada 200 km. Calcula el viento geostrófico (ρ = 1,225 kg/m³) y estima el viento a 10 m sobre el mar.

<details><summary>Solución</summary>

f = 2·7,29·10⁻⁵·sen 40° = **9,37·10⁻⁵ s⁻¹**. Vg = 400/(1,225·9,37·10⁻⁵·200 000) = **17,4 m/s**. A 10 m sobre el mar: 0,7–0,8·Vg = **12–14 m/s**, girado 10–20° hacia la baja.

</details>

**3. Perfil logarítmico.** Sobre el mar U₁₀ = 15 m/s, C₁₀ = 1,5·10⁻³ y z₀ = 0,2 mm. Calcula u* y el viento a 40 m (altura de la estiba de contenedores) con el perfil logarítmico y con la ley potencial.

<details><summary>Solución</summary>

u* = 15·√0,0015 = **0,58 m/s**. Logarítmico: U₄₀ = U₁₀·ln(40/0,0002)/ln(10/0,0002) = 15·12,21/10,82 = **16,9 m/s (+13 %)**. Potencial: U₄₀ = 15·4^0,12 = **17,7 m/s (+18 %)**. No hace falta u* para el cociente: se cancela.

</details>

**4. Llevar un anemómetro a 10 m.** Un anemómetro a 30 m marca 18 m/s. ¿Cuánto es U₁₀ con el perfil logarítmico (z₀ = 0,2 mm) y con la ley potencial?

<details><summary>Solución</summary>

Logarítmico: U₁₀ = 18·ln(10/0,0002)/ln(30/0,0002) = 18·10,82/11,92 = **16,3 m/s**. Potencial: U₁₀ = 18·(10/30)^0,12 = **15,8 m/s**. Unos 3 % de diferencia, unos 6 % en carga.

</details>

**5. Cambiar de promedio.** La media horaria a 10 m de un temporal es 20 m/s. ¿Cuánto vale la media de 10 min y la racha de 3 s? ¿Cuánto mayor es la carga calculada con la racha que con la media horaria?

<details><summary>Solución</summary>

10 min: 20·1,08 = **21,6 m/s**. Racha de 3 s: 20·1,32 = **26,4 m/s**. Carga ∝ U²: 1,32² = **1,74 → un 74 % más**.

</details>

**6 (opcional). Potencia eólica.** Un aerogenerador de 200 m de diámetro recibe 10 m/s con ρ = 1,225 kg/m³. ¿Qué potencia tiene el viento que atraviesa el rotor y cuánto se podría extraer como máximo? ¿Cuánto cambia si el viento real es un 5 % mayor?

<details><summary>Solución</summary>

A = π·200²/4 = 31 416 m². P = ½·1,225·31 416·10³ = **19,2 MW**. Betz: 19,2·16/27 = **11,4 MW** como máximo. Con un 5 % más de viento: 1,05³ = 1,158 → **un 16 % más de potencia**.

</details>

**7. Periodo de retorno.** Una plataforma tiene 50 años de vida útil. ¿Qué probabilidad hay de que vea el viento de 100 años? ¿Y qué periodo de retorno hay que usar para que esa probabilidad sea solo del 10 %?

<details><summary>Solución</summary>

P = 1 − (1 − 1/100)⁵⁰ = **0,395 → 39,5 %**. Para P = 10 %: (1 − 1/T)⁵⁰ = 0,9 → 1 − 1/T = 0,9^(1/50) = 0,99789 → **T ≈ 475 años**.

</details>

**8. Teoría con números.** ¿Por qué el resultado del problema 7 dice que «el viento de 100 años no es raro» para una estructura de 50 años de vida? Contéstalo en dos líneas.

<details><summary>Solución</summary>

Porque el periodo de retorno es el tiempo medio entre excedencias, no el tiempo que hay que esperar: con 50 años de vida hay casi un 40 % de probabilidad de verlo. Por eso el diseño fija la probabilidad admisible y de ahí saca el T.

</details>

## Problemas de nivel y corrientes

**9. Barómetro invertido.** Pasa una borrasca de 975 hPa. ¿Cuánto sube el nivel? ¿Y cuánto baja con un anticiclón de 1030 hPa?

<details><summary>Solución</summary>

Δη = −Δp/(ρg). Borrasca: Δp = 975 − 1013 = −38 hPa → Δη = 3800/(1025·9,81) = **+0,38 m**. Anticiclón: Δp = +17 hPa → **−0,17 m** (resta calado).

</details>

**10. Sobreelevación por viento.** Sopla un viento de 20 m/s hacia la costa sobre una plataforma de 150 km de anchura y 50 m de profundidad (CD = 1,5·10⁻³). Estima la sobreelevación.

<details><summary>Solución</summary>

τ = 1,225·1,5·10⁻³·20² = **0,735 Pa**. Δη = 0,735·150 000/(1025·9,81·50) = **0,22 m**. Si la plataforma fuera la mitad de profunda, el doble.

</details>

**11. Seiche.** Una dársena tiene 600 m de largo y 12 m de profundidad. Calcula el periodo del primer modo si está cerrada y si está abierta al mar por un extremo. ¿Por qué preocupa?

<details><summary>Solución</summary>

√(gh) = √(9,81·12) = **10,85 m/s**. Cerrada: T = 2·600/10,85 = **111 s**. Abierta: T = 4·600/10,85 = **221 s**. Los dos caen en la banda infragravitatoria (25 s – 5 min), donde están los modos de avance y deriva del buque amarrado: la mar de fondo puede excitarla.

</details>

**12 (opcional). Corriente frente a viento.** Un buque fondeado recibe una corriente de 1,5 nudos. ¿Qué viento le haría la misma fuerza sobre la misma área y con el mismo coeficiente?

<details><summary>Solución</summary>

Iguala ½·ρ·C·A·U² en agua y aire: U_aire = U_agua·√(1025/1,225) = 1,5·28,9 ≈ **43 nudos**.

</details>

**13. Transporte de Ekman.** En la costa occidental de Galicia (43° N) sopla viento del norte de 12 m/s (CD = 1,3·10⁻³). Calcula el transporte de Ekman por metro y por kilómetro de costa, y di hacia dónde va y qué pasa en la costa.

<details><summary>Solución</summary>

τ = 1,225·1,3·10⁻³·12² = **0,229 Pa**. f = 2·7,29·10⁻⁵·sen 43° = **9,94·10⁻⁵ s⁻¹**. M = 0,229/(1025·9,94·10⁻⁵) = **2,25 m²/s ≈ 2250 m³/s por km de costa**. Va 90° a la derecha del viento (que va hacia el sur): **hacia el oeste**, mar adentro. El agua superficial se aleja y **aflora agua profunda, fría y rica en nutrientes**.

</details>

**14. Corriente geostrófica.** Un altímetro mide un desnivel de 0,5 m en 100 km a 40° N. ¿Qué velocidad tiene la corriente geostrófica y hacia dónde va?

<details><summary>Solución</summary>

U = g·Δη/(f·Δx) = 9,81·0,5/(9,37·10⁻⁵·100 000) = **0,52 m/s**. Va **a lo largo de las líneas de igual nivel, con el lado alto a su derecha** (HN), no del alto al bajo.

</details>

**15. Tipo de marea y ventana.** (a) Un puerto tiene M2 = 1,30 m, S2 = 0,45 m, K1 = 0,07 m y O1 = 0,06 m. Clasifica la marea por su forma y estima la carrera de vivas. (b) Un canal está a −13,0 m y el buque necesita 16,2 m de agua. ¿Qué marea mínima necesita? ¿Y si hay un anticiclón de 1030 hPa?

<details><summary>Solución</summary>

(a) F = (0,07 + 0,06)/(1,30 + 0,45) = **0,074 → semidiurna**. Carrera de vivas ≈ 2·(M2 + S2) = **3,5 m → mesomareal**.
(b) Marea ≥ 16,2 − 13,0 = **3,2 m**. Con 1030 hPa el mar baja ~0,17 m, así que la marea astronómica tiene que llegar a **3,37 m**: la ventana se acorta y en muertas puede desaparecer.

</details>

**16 (opcional). Cota de cubierta.** Para una plataforma, HSWL₁₀₀ = 2,1 m, la ola máxima de 100 años es de 12 m y se pide 1,5 m de resguardo. Calcula la cota de cubierta. ¿Cuánto te equivocarías tomando la cresta como H/2?

<details><summary>Solución</summary>

Cresta no lineal ≈ 0,65·H = 7,8 m. Cota ≥ 2,1 + 7,8 + 1,5 = **11,4 m**. Con H/2 = 6 m saldría 9,6 m: **1,8 m por debajo, del lado inseguro**.

</details>

---

[← Sesión 3](<3 - Mareas y marea meteorologica (teoria).md>) · [Volver al plan](README.md) · Siguiente: [Sesión 5 · Corrientes y nivel del mar →](<5 - Corrientes y nivel del mar (teoria).md>)
