# Sesión 5 · Geotecnia II: Mohr, polo y rotura · 1,75 h

[← Sesión 4](<4 - Mareas y marea meteorologica (teoria).md>) · [Volver al plan](README.md) · Siguiente: [Sesión 6 · Propagación II →](<6 - Propagacion II - difraccion.md>)

El otro ejercicio de geotecnia que tienes del profesor (página 6 del PDF) pide las tensiones en un punto, **el círculo de Mohr con su polo**, las tensiones sobre un plano inclinado y la tensión de rotura. Son 3 puntos.

**Objetivo de cierre:** el ejercicio del profesor hecho sin mirar, con el polo bien situado, y G2 y G3 sin mirar.

## Pasos

1. **Repaso de la sesión 3 (10 min).** Sin mirar, rehaz la tabla del [examen de 2025](<3 - Geotecnia I - perfiles de tensiones.md#examen-13-01-2025-ejercicio-22>) solo hasta z = 15 m.
2. **Receta de Mohr (10 min).** Mira la [foto 2 de tus apuntes, plasticidad, Mohr y resistencia](<../06-geotecnia/apuntes/apuntes_02_plasticidad_y_ensayos.jpg>) y copia la [receta](#receta).
3. **Ejercicio del profesor, punto A (35 min).** [PDF de ejercicios del profesor](<../examenes/2o parcial - Ejercicios del profesor (13-01-2026 y 13-01-2025).pdf>), página 6, apartados a) a d). Dibuja el círculo **a escala** en papel cuadriculado. La solución, mía, está [abajo](#ejercicio-del-profesor-punto-a).
4. **[G2](#g2-círculo-de-mohr-con-τ) y [G3](#g3-rotura-drenada-y-sin-drenaje) (20 min).** Todos los ejercicios de Mohr y rotura, con los círculos dibujados, están también en un [PDF](<../06-geotecnia/Ejercicios de Mohr y rotura (con solucion).pdf>) (incluye uno nuevo: ¿rompe el punto A?).
5. **[Preguntas de teoría GT1 a GT12](#preguntas) (25 min).** Escribe en 3 a 5 líneas. Antes, mira las [fotos 3 y 4](<../06-geotecnia/apuntes/apuntes_03_reconocimiento_fondo_marino.jpg>) ([foto 4](<../06-geotecnia/apuntes/apuntes_04_ensayo_penetracion_y_cimentaciones.jpg>)). Si te sobra tiempo, hojea el [capítulo 5 de reconocimiento del fondo](<../06-geotecnia/Capitulo 5 - Reconocimiento del fondo marino.pdf>): págs. 14–15 (fases), 20 y 30–32 (geofísica), 42–51 (CPT y SPT) y 53 (seabed frente a downhole).

## Receta

- **Círculo:** centro c = (σ'1 + σ'3)/2 y radio R = (σ'1 − σ'3)/2. Si hay τ: c = (σx + σy)/2, R = √[((σx − σy)/2)² + τxy²].
- **En el terreno en reposo** (geostático) no hay τ en planos horizontales ni verticales: **σ'1 = σ'v**, que actúa sobre el **plano horizontal**, y **σ'3 = σ'h** (si K₀ < 1), que actúa sobre el **plano vertical**.
- **Polo (origen de planos):** desde el punto del círculo de un plano conocido, traza una recta **paralela a ese plano**; donde vuelve a cortar al círculo está el polo. Con σ'v sobre el plano horizontal, la horizontal por (σ'1, 0) corta en (σ'3, 0): **el polo es el punto (σ'3, 0)**.
- **Tensiones sobre un plano cualquiera:** desde el polo, traza una recta paralela al plano; el corte con el círculo da (σn, τ). Comprueba con las fórmulas, siendo β el ángulo del plano con el horizontal (el del plano de σ'1): **σn = c + R·cos 2β · τ = R·sen 2β**.
- **Rotura con c' = 0:** σ'1 = σ'3·tan²(45° + φ'/2) y **σ'3 = σ'1·tan²(45° − φ'/2)**. Con φ' = 30°, tan²(60°) = 3.
- **Sin drenaje:** envolvente horizontal τ = su; en compresión simple **su = qu/2**.

## Ejercicio del profesor, punto A

Punto A a 20 m bajo el fondo, con 150 m de agua (γw = 10,25 kN/m³), γsat = 19,75 kN/m³ y K₀ = 0,45. Enunciado completo en la página 6 del [PDF](<../examenes/2o parcial - Ejercicios del profesor (13-01-2026 y 13-01-2025).pdf>).

<details><summary>Solución (mía: el profesor no la da)</summary>

**a) Tensiones en A**

- σv = 150·10,25 + 20·19,75 = 1537,5 + 395 = **1932,5 kPa**
- u = 170·10,25 = **1742,5 kPa**
- σ'v = σv − u = **190 kPa** (comprobación: 20·(19,75 − 10,25) = 20·9,5 = 190 ✓)
- σ'h = 0,45·190 = **85,5 kPa**
- σh = 85,5 + 1742,5 = **1828 kPa**

**b) Círculo en efectivas:** σ'1 = σ'v = 190 kPa (sobre el plano horizontal) y σ'3 = σ'h = 85,5 kPa (sobre el plano vertical). Centro **c = 137,75 kPa**, radio **R = 52,25 kPa**. **Polo:** la horizontal que pasa por (190, 0), paralela al plano horizontal sobre el que actúa σ'1, vuelve a cortar al círculo en **(85,5; 0)**. El polo coincide con el punto de σ'3. Comprobación: la vertical por (85,5; 0), paralela al plano vertical donde actúa σ'3, solo toca el círculo en ese mismo punto.

**c) Plano a 20° con la horizontal:** desde el polo (85,5; 0) se traza una recta a 20°; corta al círculo en el punto buscado. Con fórmulas (2β = 40°):

- **σn = 137,75 + 52,25·cos 40° = 177,8 kPa**
- **τ = 52,25·sen 40° = 33,6 kPa** (el signo, según el convenio de clase)

Comprobación con el dibujo: la cuerda desde el polo mide 2R·cos 20° = 98,2 kPa; 85,5 + 98,2·cos 20° = 177,8 y 98,2·sen 20° = 33,6 ✓.

**d) Punto B:** con c' = 0 y φ' = 30°, la menor σ'3 que aguanta sin romper es σ'3 = σ'1·tan²(45° − 15°) = 200/3 = **66,7 kPa**. Si σ'3 bajara de ahí, el círculo tocaría la envolvente y el suelo rompería.

De dónde sale la fórmula: el círculo de rotura es tangente a la envolvente; en el triángulo origen–centro–T hay un ángulo recto en T, así que **sen φ' = R/c = (σ'1 − σ'3)/(σ'1 + σ'3)**. Con φ' = 30°: 200 − σ'3 = 0,5·(200 + σ'3) → σ'3 = 66,7.

![Apartado d: círculo de rotura tangente a la envolvente](<img/mohr_rotura_apartado_d.png>)

</details>

## G2. Círculo de Mohr con τ

En un elemento de suelo actúan σx = 300 kPa, σy = 100 kPa y τxy = 80 kPa. Calcula las tensiones principales, la tensión tangencial máxima y el ángulo entre el plano de σx y el plano principal mayor.

<details><summary>Solución</summary>

c = (300 + 100)/2 = **200 kPa** · R = √(100² + 80²) = **128,1 kPa**.
**σ1 = 328,1 kPa** · **σ3 = 71,9 kPa** · **τmax = R = 128,1 kPa**.
tan 2θ = 80/100 → 2θ = 38,7° en el círculo → **θ = 19,3°** en el elemento.

</details>

## G3. Rotura drenada y sin drenaje

a) Una arcilla da en el ensayo de compresión simple qu = 90 kPa. ¿Cuál es su resistencia sin drenaje su?
b) Una arena (c' = 0, φ' = 30°) está con σ'3 = 100 kPa. ¿Qué σ'1 provoca la rotura?
c) Una arena con φ' = 25° rompe con σ'1 = 200 kPa. ¿Cuánto valía σ'3?

<details><summary>Solución</summary>

a) **su = qu/2 = 45 kPa** (círculo con σ3 = 0 tangente a la envolvente horizontal).
b) σ'1 = 100·tan²(60°) = **300 kPa**.
c) σ'3 = 200·tan²(32,5°) = 200/2,464 = **81,2 kPa**.

</details>

## Preguntas

Las GT1 a GT10 siguen las preguntas de autoevaluación de tus apuntes; las GT11 y GT12 salen del capítulo 5. Las respuestas son mías: compruébalas con lo que dijo el profesor en clase. Si vas justo, quita las GT6, GT7, GT11 y GT12.

**GT1. ¿Qué son las tensiones efectivas y por qué la profundidad del mar no las cambia?**

<details><summary>Respuesta modelo</summary>

La parte de la tensión que soporta el **esqueleto de granos**: **σ' = σ − u**; gobierna la resistencia y la deformación. Al añadir agua encima, **σ y u suben lo mismo** (γw·altura) y se cancelan: σ' solo depende del **peso sumergido**, Σ γsum·b.

</details>

**GT2. ¿Por qué la tensión horizontal efectiva salta en el contacto entre dos estratos y la vertical no?**

<details><summary>Respuesta modelo</summary>

**σ'v es la suma de pesos sumergidos**: continua en el contacto. **σ'h = K₀·σ'v** y **cada estrato tiene su K₀**: al cambiar de capa, σ'h salta. Como u es continua, la horizontal total salta lo mismo.

</details>

**GT3. ¿Qué ensayo de laboratorio usas para saber si un suelo es granular o cohesivo?**

<details><summary>Respuesta modelo</summary>

La **granulometría por tamizado**: el porcentaje que pasa por el **tamiz de 0,075 mm**. Si dominan los gruesos (arenas, gravas), **granular**; si dominan los finos, **cohesivo**. Con los **límites de Atterberg** se distingue arcilla (plástica) de limo.

</details>

**GT4. ¿Cómo se comporta un suelo granular y cómo uno cohesivo?**

<details><summary>Respuesta modelo</summary>

**Granular** (arena): muy permeable, trabaja **drenado**, resistencia por **rozamiento** (c' ≈ 0, φ'). **Cohesivo** (arcilla): poco permeable; ante cargas rápidas trabaja **sin drenaje**, con resistencia **su**. A largo plazo la arcilla consolida y trabaja drenada.

</details>

**GT5. Aplicas una carga rápida con un ancla en una arena y en una arcilla. ¿Cómo evolucionan las tensiones efectivas?**

<details><summary>Respuesta modelo</summary>

**Arena**: el agua sale al instante y **la carga pasa enseguida a tensión efectiva**. **Arcilla**: al principio **la carga la toma el agua** (sube u) y σ' casi no cambia; con el tiempo el agua sale (**consolidación**) y σ' crece.

</details>

**GT6. ¿Qué ensayos hay para la granulometría de la fracción fina y cuál es el más indicado?**

<details><summary>Respuesta modelo</summary>

Por debajo de 0,075 mm el tamiz no sirve: se usa la **sedimentación** en agua (**ley de Stokes**), con **densímetro** o pipeta; también hay difracción láser. Lo habitual es la **sedimentación con densímetro**.

</details>

**GT7. ¿Qué ensayos sencillos de laboratorio miden la plasticidad del suelo?**

<details><summary>Respuesta modelo</summary>

Los **límites de Atterberg**: **límite líquido** (cuchara de Casagrande o cono) y **límite plástico** (humedad a la que un rollito de 3 mm se agrieta). Su diferencia es el **índice de plasticidad**, y con la **carta de Casagrande** se clasifican los finos.

</details>

**GT8. ¿Cuáles son las fases del reconocimiento del fondo para un proyecto offshore?**

<details><summary>Respuesta modelo</summary>

1) **Gabinete**: barata; recopila lo que hay y **define qué falta**. 2) **Geofísica**: cara; batimetría y perfil del subsuelo **por interpretación**, sirve para **optimizar la geotecnia**. 3) **Geotecnia**: carísima; ensayos in situ, muestras y laboratorio.

</details>

**GT9. ¿Qué mide el CPT y cómo distingue arcilla de arena?**

<details><summary>Respuesta modelo</summary>

Se hinca un cono a **velocidad constante** y se mide en continuo la **resistencia por punta qc**, el **rozamiento en el fuste fs** y la **presión intersticial**. **qc alta: arena; baja: arcilla.** La **relación de fricción fs/qc alta indica arcilla.**

</details>

**GT10. ¿Qué tipos de cimentaciones y estructuras offshore hay según la profundidad?**

<details><summary>Respuesta modelo</summary>

**Apoyadas** (aguas someras y medias): **gravedad, monopilote y jacket con pilotes**. **Flotantes** (aguas profundas): **TLP** (tendones tensos), **spar** (cilindro largo lastrado) y **semisumergible** (catenaria). Con más profundidad, las apoyadas dejan de ser rentables.

</details>

**GT11. Compara la investigación geotécnica desde el fondo (seabed) y desde el buque (downhole).**

<details><summary>Respuesta modelo</summary>

**Seabed**: equipo apoyado en el fondo; **más rendimiento y mejor control**, pero **menos penetración**. Lo habitual en **suelos**. **Downhole**: desde el buque, dentro del sondeo; **llega más hondo** pero con **menos precisión y muestras más alteradas**. Lo habitual en **petróleo y gas**.

</details>

**GT12. ¿Qué métodos geofísicos se usan para reconocer el fondo y qué compromiso hay entre frecuencia y penetración?**

<details><summary>Respuesta modelo</summary>

**Ecosonda y multihaz** (batimetría), **sonar de barrido lateral** (morfología), **perfilador** (capas someras) y **sísmica de reflexión** (estratigrafía); a veces refracción y magnetometría. **A más frecuencia, más resolución pero menos penetración.**

</details>

---

[← Sesión 4](<4 - Mareas y marea meteorologica (teoria).md>) · [Volver al plan](README.md) · Siguiente: [Sesión 6 · Propagación II →](<6 - Propagacion II - difraccion.md>)
