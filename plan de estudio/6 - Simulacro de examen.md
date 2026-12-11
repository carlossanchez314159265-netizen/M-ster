# Sesión 6 · Simulacro de examen · 2 h

[← Sesión 5](<5 - Corrientes y nivel del mar (teoria).md>) · [Volver al plan](README.md) · Siguiente: [Sesión 7 · Repaso final →](<7 - Repaso final (miercoles).md>)

Un examen inventado con la forma del 2º parcial del curso pasado: un problema largo de propagación, cuestiones numéricas cortas y preguntas de teoría de 3 a 5 líneas. Es original; no sale de exámenes anteriores. No sé cómo reparte el profesor los puntos este año: el reparto de abajo es orientativo.

**Objetivo de cierre:** el simulacro hecho en 80 minutos sin mirar nada salvo el formulario, corregido, y tus fallos repetidos.

## Pasos

1. **Prepara (5 min).** Folios, calculadora, el [formulario del profesor](<../parcial 1/14 - Formulario del profesor (hoja del examen).pdf>) y un cronómetro de 80 min. Nada más abierto.
2. **Haz el simulacro (80 min).** [Teoría](#parte-1--teoría-30-min) 30 min · [Problema 1](#parte-2--problema-1-35-min) 35 min · [Problema 2](#parte-3--problema-2-15-min) 15 min. Si te atascas en algo, sigue y vuelve al final.
3. **Corrige (25 min).** Despliega las soluciones. En teoría, cuenta las ideas en negrita que te faltan. En problemas, apunta el paso donde fallaste.
4. **Repite los fallos (10 min).** Rehaz sin mirar lo que hayas fallado, y repasa las ✗ que llevas de las sesiones 1, 3 y 5.

## Parte 1 · Teoría (30 min)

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

## Parte 2 · Problema 1 (35 min)

Se proyecta un pantalán en una costa con **isobatas rectas y paralelas orientadas N–S**; la profundidad aumenta hacia el oeste. El extremo del pantalán está en **h = 15 m**. El oleaje de cálculo en indefinidas viene **del N50°W**, con **H₀ = 4 m** y **T = 12 s**.

a) ¿Qué régimen de oleaje usarías para dimensionar el pantalán? ¿Y para saber cuántos días al año se puede atracar?
b) Calcula L₀, C₀, Cg₀ y θ₀.
c) Calcula en el extremo del pantalán L, C, Cg, θ, Ks, Kr y H. Comprueba el régimen de profundidad.
d) ¿Por qué Ks sale menor que 1?

<details><summary>Solución</summary>

**a)** Dimensionar (que no rompa ni vuelque, estado límite último): **régimen extremal**. Atracar (operatividad, días al año): **régimen medio**.

**b)** L₀ = 9,81·12²/2π = **224,83 m** · C₀ = **18,74 m/s** · Cg₀ = **9,37 m/s**. La normal a las isobatas es la dirección E–W; el oleaje viene del N50°W, que forma **θ₀ = 40°** con el oeste.

**c)** ω = 0,5236 rad/s → k = **0,04642 rad/m** (kh = 0,696) · L = **135,35 m** · h/L = 0,111 → **intermedias** · C = **11,28 m/s** · n = 0,869 · Cg = **9,80 m/s**.
Snell: sen θ = sen 40°·11,28/18,74 = 0,387 → **θ = 22,8°**.
Ks = √(9,37/9,80) = **0,978** · Kr = √(cos 40°/cos 22,8°) = **0,912** · H = 4·0,978·0,912 = **3,57 m**.

**d)** Porque en intermedias, con kh ≈ 0,7, Cg (9,80 m/s) es algo **mayor** que en indefinidas (9,37): n crece más deprisa de lo que baja C. Para conservar el flujo de energía E·Cg, la ola baja un poco. Más cerca de la costa Cg disminuye y Ks pasa de 1.

</details>

## Parte 3 · Problema 2 (15 min)

a) Una borrasca de 990 hPa llega a la costa coincidiendo con la pleamar. Estima la sobreelevación por presión. ¿Qué haría falta para que fuera especialmente peligrosa?
b) Una dársena de 400 m de largo y 8 m de profundidad está abierta al mar por un extremo. Calcula el periodo de sus dos primeros modos de oscilación.
c) A 42° N sopla viento del norte de 15 m/s paralelo a una costa que queda al este (CD = 1,3·10⁻³). Calcula el transporte de Ekman por metro de costa y di si el nivel sube o baja junto a la costa.

<details><summary>Solución</summary>

**a)** Δp = 990 − 1013 = −23 hPa → Δη = 2300/(1025·9,81) = **+0,23 m**. Es peligrosa si coincide con **pleamar de vivas** (mejor aún equinoccial) y con **viento hacia la costa** sobre una plataforma ancha y somera.

**b)** √(gh) = √(9,81·8) = 8,86 m/s. Abierta: Tn = 4L/((2n − 1)·√(gh)). **T₁ = 1600/8,86 = 181 s** · **T₂ = 1600/(3·8,86) = 60 s**. Los dos en la banda infragravitatoria.

**c)** τ = 1,225·1,3·10⁻³·15² = 0,358 Pa · f = 2·7,29·10⁻⁵·sen 42° = 9,76·10⁻⁵ s⁻¹ · M = 0,358/(1025·9,76·10⁻⁵) = **3,6 m²/s**. El viento va hacia el sur; el transporte va 90° a la derecha, **hacia el oeste**, alejándose de la costa (que está al este): **el nivel baja junto a la costa** y hay afloramiento.

</details>

---

[← Sesión 5](<5 - Corrientes y nivel del mar (teoria).md>) · [Volver al plan](README.md) · Siguiente: [Sesión 7 · Repaso final →](<7 - Repaso final (miercoles).md>)
