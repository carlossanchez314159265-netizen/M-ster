# Sesión 8 · Simulacro de examen · 2 h

[← Sesión 7](<7 - Corrientes y nivel del mar (teoria).md>) · [Volver al plan](README.md) · Siguiente: [Sesión 9 · Repaso final →](<9 - Repaso final (miercoles).md>)

Un examen inventado con la forma de los del profesor: un problema de propagación, un problema de geotecnia como el de 2025 (perfiles, estado en un punto, Mohr con polo y rotura) y preguntas de teoría de 3 a 5 líneas. Al final hay cuestiones numéricas cortas opcionales. Es original; no sale de exámenes anteriores. No sé cómo reparte el profesor los puntos este año: el reparto de abajo es orientativo.

**Objetivo de cierre:** el simulacro hecho en 90 minutos sin mirar nada salvo el formulario, corregido, y tus fallos repetidos.

## Pasos

1. **Prepara (5 min).** Folios, calculadora, el [formulario del profesor](<../parcial 1/14 - Formulario del profesor (hoja del examen).pdf>) y un cronómetro de 90 min. Nada más abierto.
2. **Haz el simulacro (90 min).** [Teoría](#parte-1--teoría-25-min) 25 min · [Problema 1](#parte-2--problema-1-30-min) 30 min · [Problema 2, geotecnia](#parte-3--problema-2-geotecnia-35-min) 35 min. El [problema 3](#parte-4--problema-3-opcional-15-min) es opcional. Si te atascas en algo, sigue y vuelve al final.
3. **Corrige (25 min).** Despliega las soluciones. En teoría, cuenta las ideas en negrita que te faltan. En problemas, apunta el paso donde fallaste.
4. **Repite los fallos (10 min).** Rehaz sin mirar lo que hayas fallado, y repasa las ✗ que llevas de las sesiones 1, 4, 5 y 7.

## Parte 1 · Teoría (25 min)

Contesta cada pregunta en 3 a 5 líneas.

**T1.** El anemómetro de un buque en puerto, a 35 m sobre el agua, marca 25 m/s. Quieres usar ese dato para comprobar las amarras con el criterio OCIMF. ¿Qué tienes que saber del dato y qué correcciones harías?

<details><summary>Respuesta modelo</summary>

Hay que saber **la altura, el promedio y la fuente**. Si el buque se mueve, el anemómetro da viento **aparente**: hay que pasarlo a **verdadero**. Luego **bajarlo a 10 m** con el perfil (logarítmico, o potencial con α ≈ 0,12) y **llevarlo al promedio de OCIMF, 30 s**, con los factores de conversión entre promedios. Conviene comprobar que la medida no está perturbada por la superestructura del propio buque.

</details>

**T2.** Un puerto mediterráneo tiene a veces oscilaciones del agua de varios minutos de periodo que mueven mucho a los buques amarrados, aunque la marea es pequeña y no hay temporal. ¿Qué puede estar pasando?

<details><summary>Respuesta modelo</summary>

Un **seiche**: una oscilación estacionaria de la dársena con su **periodo propio** (T = 4L/√(gh) si está abierta por un extremo). Lo pueden excitar **ondas infragravitatorias** de la mar de fondo (que los diques no frenan) o **saltos de presión atmosférica** (meteotsunami, como la rissaga, con cielo despejado). Si el periodo de la excitación se parece al de la dársena hay **resonancia**. El nivel sube poco, pero **en los nodos la corriente es máxima** y los buques se mueven en avance y deriva.

</details>

**T3.** ¿Qué diferencias hay entre el perfil de viento con atmósfera estable y con atmósfera inestable? ¿Qué caso se usa para diseñar?

<details><summary>Respuesta modelo</summary>

**Estable** (aire cálido sobre mar frío): la mezcla vertical se frena, hay **mucha cizalla** y el viento crece rápido con la altura. **Inestable** (aire frío sobre mar cálido): la mezcla es fuerte, el perfil es **más uniforme** y las **rachas son más fuertes**. El **caso neutro** (viento fuerte, cielo cubierto), con el **perfil logarítmico**, es el de diseño habitual, porque con viento fuerte domina la turbulencia mecánica.

</details>

**T4.** En verano sopla viento del norte en la costa occidental de Galicia. ¿Qué le pasa al agua cerca de la costa y por qué?

<details><summary>Respuesta modelo</summary>

El **transporte de Ekman** va **90° a la derecha del viento** (HN): con viento del norte, **hacia el oeste**, mar adentro. El agua superficial se aleja de la costa, el nivel baja ligeramente junto a ella y **sube agua profunda, fría y rica en nutrientes**: es el **afloramiento**. Por eso el agua está fría en verano y las rías son tan productivas. En invierno, con viento del sur, hay hundimiento.

</details>

**T5.** ¿Por qué en Santander la carrera de marea supera los 4 m y en Valencia no llega a medio metro?

<details><summary>Respuesta modelo</summary>

La marea real no sigue a la Luna: es una **onda larga** que se propaga a √(gh) y **gira alrededor de puntos anfidrómicos**, donde la amplitud es nula. La amplitud local la fijan **la batimetría y la forma de la costa**. El Cantábrico recibe la onda del Atlántico, lejos de los anfidrómicos y con amplificación en la plataforma: **macromareal**. El Mediterráneo es una cuenca casi cerrada, conectada por el estrecho de Gibraltar, y la onda atlántica apenas entra: **micromareal**, con carreras comparables a la marea meteorológica.

</details>

**T6.** Para fijar la cota de coronación de un muelle, ¿qué componentes del nivel del mar tienes en cuenta? ¿Por qué no basta con la HAT?

<details><summary>Respuesta modelo</summary>

El nivel es una suma: **SWL = nivel medio + marea astronómica + marea meteorológica**, y en la obra hay que añadir el oleaje (**set-up y run-up**, o la cresta) y la **subida del nivel del mar en la vida útil**. La **HAT solo es astronómica**: no incluye la meteorológica (borrasca y viento hacia la costa), que puede sumar decímetros o metros. Todo **referido a un cero** concreto. Y no hay que sumar los extremos sin más: mejor un análisis extremal del nivel total.

</details>

## Parte 2 · Problema 1 (30 min)

Se proyecta un pantalán en una costa con **isobatas rectas y paralelas orientadas N–S**; la profundidad aumenta hacia el oeste. El extremo del pantalán está en **h = 15 m**. El oleaje de cálculo en indefinidas viene **del N50°W**, con **H₀ = 4 m** y **T = 12 s**.

a) ¿Qué régimen de oleaje usarías para dimensionar el pantalán? ¿Y para saber cuántos días al año se puede atracar?
b) Calcula L₀, C₀, Cg₀ y θ₀.
c) Calcula en el extremo del pantalán L, C, Cg, θ, Ks, Kr y H. Comprueba el régimen de profundidad.
d) ¿Por qué Ks sale menor que 1?
e) Dibuja la dirección de la carga del oleaje sobre el extremo del pantalán.

<details><summary>Solución</summary>

**a)** Dimensionar (que no rompa ni vuelque, estado límite último): **régimen extremal**. Atracar (operatividad, días al año): **régimen medio**.

**b)** L₀ = 9,81·12²/2π = **224,83 m** · C₀ = **18,74 m/s** · Cg₀ = **9,37 m/s**. La normal a las isobatas es la dirección E–W; el oleaje viene del N50°W, que forma **θ₀ = 40°** con el oeste.

**c)** ω = 0,5236 rad/s → k = **0,04642 rad/m** (kh = 0,696) · L = **135,35 m** · h/L = 0,111 → **intermedias** · C = **11,28 m/s** · n = 0,869 · Cg = **9,80 m/s**.
Snell: sen θ = sen 40°·11,28/18,74 = 0,387 → **θ = 22,8°**.
Ks = √(9,37/9,80) = **0,978** · Kr = √(cos 40°/cos 22,8°) = **0,912** · H = 4·0,978·0,912 = **3,57 m**.

**d)** Porque en intermedias, con kh ≈ 0,7, Cg (9,80 m/s) es algo **mayor** que en indefinidas (9,37): n crece más deprisa de lo que baja C. Para conservar el flujo de energía E·Cg, la ola baja un poco. Más cerca de la costa Cg disminuye y Ks pasa de 1.

**e)** En el pantalán el oleaje avanza girado θ = 22,8° respecto a la normal (E–W): viene del **N67°W** (270° + 22,8° = 292,8°), así que la carga empuja hacia el **S67°E**, en el sentido de avance.

</details>

## Parte 3 · Problema 2: geotecnia (35 min)

Se van a instalar los pilotes de anclaje de una plataforma flotante bajo **60 m de agua** (γw = 10,25 kN/m³). El fondo tiene dos niveles:

- **Nivel 1:** 8 m, **γsat = 19,0 kN/m³**, K₀ = 0,50.
- **Nivel 2:** 6 m, **γsum = 8,5 kN/m³**, K₀ = 0,60.

a) Determina los perfiles de σv, σh, u, σ'v y σ'h en el fondo marino, en kPa. Dibújalos.
b) Completa los estados tensionales (σ, σ' y u) del punto C, en el centro del nivel 2, y dibuja su círculo de Mohr en efectivas con su polo.
c) Con ese círculo, calcula la tensión normal y la tangencial sobre un plano que pasa por C y está inclinado 30° sobre la horizontal.
d) Si el suelo de un punto D tiene φ' = 35° y c' = 0, y su tensión principal mayor efectiva es 150 kPa, ¿cuál es la menor tensión principal menor efectiva que resiste sin romper?

<details><summary>Solución</summary>

**Trampa:** el nivel 2 da el peso sumergido, así que γsat = 8,5 + 10,25 = **18,75 kN/m³** para σv total. En el nivel 1, γsum = 19,0 − 10,25 = 8,75 kN/m³.

**a)** (z desde el fondo, en kPa)

| Punto | σv | u | σ'v | σ'h | σh |
|---|---|---|---|---|---|
| Fondo (z = 0) | 60·10,25 = **615** | **615** | **0** | **0** | **615** |
| z = 8, nivel 1 | 615 + 8·19 = **767** | 68·10,25 = **697** | 8·8,75 = **70** | 0,5·70 = **35** | **732** |
| z = 8, nivel 2 | 767 | 697 | 70 | 0,6·70 = **42** | **739** |
| z = 14, base | 767 + 6·18,75 = **879,5** | 74·10,25 = **758,5** | 70 + 6·8,5 = **121** | 0,6·121 = **72,6** | **831,1** |

σ'h y σh tienen un escalón en z = 8 m (35 → 42 kPa).

**b) Punto C** (z = 11 m, 71 m bajo la superficie): σv = 767 + 3·18,75 = **823,25** · u = 71·10,25 = **727,75** · σ'v = 70 + 3·8,5 = **95,5** · σ'h = 0,6·95,5 = **57,3** · σh = **785,05** kPa. Cuadraditos: σ (823,25 vertical, 785,05 horizontal), σ' (95,5 y 57,3) y u (727,75 en las cuatro caras).
Mohr en efectivas: σ'1 = 95,5 (sobre el plano horizontal) y σ'3 = 57,3 (sobre el vertical) → **c = 76,4 kPa, R = 19,1 kPa**. **Polo en (57,3; 0)**: la horizontal por σ'1 vuelve a cortar al círculo en σ'3.

**c)** Desde el polo, recta a 30°; con fórmulas (2β = 60°): **σn = 76,4 + 19,1·cos 60° = 86,0 kPa** · **τ = 19,1·sen 60° = 16,5 kPa**.

**d)** σ'3 = 150·tan²(45° − 17,5°) = 150·0,271 = **40,6 kPa**.

</details>

## Parte 4 · Problema 3 (opcional, 15 min)

a) Una borrasca de 990 hPa llega a la costa coincidiendo con la pleamar. Estima la sobreelevación por presión. ¿Qué haría falta para que fuera especialmente peligrosa?
b) Una dársena de 400 m de largo y 8 m de profundidad está abierta al mar por un extremo. Calcula el periodo de sus dos primeros modos de oscilación.
c) A 42° N sopla viento del norte de 15 m/s paralelo a una costa que queda al este (CD = 1,3·10⁻³). Calcula el transporte de Ekman por metro de costa y di si el nivel sube o baja junto a la costa.

<details><summary>Solución</summary>

**a)** Δp = 990 − 1013 = −23 hPa → Δη = 2300/(1025·9,81) = **+0,23 m**. Es peligrosa si coincide con **pleamar de vivas** (mejor aún equinoccial) y con **viento hacia la costa** sobre una plataforma ancha y somera.

**b)** √(gh) = √(9,81·8) = 8,86 m/s. Abierta: Tn = 4L/((2n − 1)·√(gh)). **T₁ = 1600/8,86 = 181 s** · **T₂ = 1600/(3·8,86) = 60 s**. Los dos en la banda infragravitatoria.

**c)** τ = 1,225·1,3·10⁻³·15² = 0,358 Pa · f = 2·7,29·10⁻⁵·sen 42° = 9,76·10⁻⁵ s⁻¹ · M = 0,358/(1025·9,76·10⁻⁵) = **3,6 m²/s**. El viento va hacia el sur; el transporte va 90° a la derecha, **hacia el oeste**, alejándose de la costa (que está al este): **el nivel baja junto a la costa** y hay afloramiento.

</details>

---

[← Sesión 7](<7 - Corrientes y nivel del mar (teoria).md>) · [Volver al plan](README.md) · Siguiente: [Sesión 9 · Repaso final →](<9 - Repaso final (miercoles).md>)
