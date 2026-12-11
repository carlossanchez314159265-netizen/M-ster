# Sesión 4 · Geotecnia · 2 h

[← Sesión 3](<3 - Mareas y marea meteorologica (teoria).md>) · [Volver al plan](README.md) · Siguiente: [Sesión 5 · Corrientes y nivel del mar →](<5 - Corrientes y nivel del mar (teoria).md>)

En el 2º parcial del curso pasado el ejercicio 2 fue de geotecnia: tensiones en el lecho marino y círculo de Mohr. El material son las fotos de tus apuntes de clase, que están en [`06-geotecnia/`](<../06-geotecnia/README.md>). Los problemas G1–G4 y las preguntas GT son originales; las preguntas GT siguen las de autoevaluación de tus apuntes, y sus respuestas son mías. Compruébalas con lo que dijo el profesor en clase.

**Objetivo de cierre:** G1, G2 y G3 sin mirar, con la gráfica de σ'v y σ'h de G1 dibujada, y al menos 7 de las 10 preguntas bien.

Datos: γw = 10 kN/m³.

## Pasos

1. **Lectura de tensiones y Mohr (20 min).** [Foto 1, tensiones y autoevaluación](<../06-geotecnia/apuntes/apuntes_01_tensiones_y_autoevaluacion.jpg>) y [foto 2, plasticidad, Mohr y resistencia](<../06-geotecnia/apuntes/apuntes_02_plasticidad_y_ensayos.jpg>). Después lee la [receta](#receta) y cópiala a mano.
2. **[Problema G1](#g1-tensiones-en-el-lecho-marino) (30 min).** Tensiones totales y efectivas por estratos.
3. **[Problemas G2 y G3](#g2-círculo-de-mohr) (30 min).** Círculo de Mohr y rotura.
4. **Lectura de reconocimiento y cimentaciones (10 min).** [Foto 3, reconocimiento del fondo marino](<../06-geotecnia/apuntes/apuntes_03_reconocimiento_fondo_marino.jpg>) y [foto 4, CPT y cimentaciones](<../06-geotecnia/apuntes/apuntes_04_ensayo_penetracion_y_cimentaciones.jpg>).
5. **[Preguntas GT1 a GT10](#preguntas) (30 min).** Escribe en 3 a 5 líneas y corrige.

## Receta

- **Vertical total:** σv = peso de todo lo que hay encima = γw·(lámina de agua) + Σ γsat,i·bi.
- **Presión intersticial:** u = γw · (profundidad bajo la superficie del agua).
- **Vertical efectiva:** **σ'v = σv − u = Σ bi·(γsat,i − γw)**, el peso sumergido. **La lámina de agua del mar no cambia σ'.** σ'v es continua entre estratos.
- **Horizontal:** **σ'h = K₀·σ'v** con el K₀ de cada estrato, así que **salta en el contacto**. σh = σ'h + u.
- **Mohr:** centro c = (σx + σy)/2, radio R = √[((σx − σy)/2)² + τxy²]. σ1 = c + R, σ3 = c − R, τmax = R. Los ángulos en el círculo son el doble que en el elemento: tan 2θ = τxy/((σx − σy)/2).
- **Rotura con c' = 0:** σ'1 = σ'3·tan²(45° + φ'/2).
- **Sin drenaje (arcilla, carga rápida):** envolvente horizontal τ = su. En compresión simple **su = qu/2**.

## G1. Tensiones en el lecho marino

Lámina de agua de 30 m. Bajo el fondo hay 4 m de arena (γsat = 19 kN/m³, K₀ = 0,5) y debajo 6 m de arcilla (γsat = 17 kN/m³, K₀ = 0,7). Calcula σv, u, σ'v, σ'h y σh en el fondo, en el contacto arena-arcilla y en la base de la arcilla, y dibuja σ'v y σ'h con la profundidad.

<details><summary>Solución</summary>

| Punto | σv (kPa) | u (kPa) | σ'v (kPa) | σ'h (kPa) | σh (kPa) |
|---|---|---|---|---|---|
| Fondo (z = 0) | 30·10 = 300 | 300 | 0 | 0 | 300 |
| Contacto, en la arena | 300 + 4·19 = 376 | 340 | 4·(19 − 10) = **36** | 0,5·36 = **18** | 358 |
| Contacto, en la arcilla | 376 | 340 | 36 | 0,7·36 = **25,2** | 365,2 |
| Base de la arcilla (z = 10 m) | 376 + 6·17 = 478 | 400 | 36 + 6·7 = **78** | 0,7·78 = **54,6** | 454,6 |

- σ'v crece en línea recta en cada estrato con el peso sumergido (9 kN/m³ en la arena, 7 en la arcilla) y es continua.
- σ'h salta en el contacto de 18 a 25,2 kPa porque cambia K₀.
- Los 30 m de agua suman 300 kPa a σv y a u y se cancelan en σ'.

</details>

## G2. Círculo de Mohr

En un elemento de suelo actúan σx = 300 kPa, σy = 100 kPa y τxy = 80 kPa. Calcula con el círculo de Mohr las tensiones principales, la tensión tangencial máxima y el ángulo entre el plano de σx y el plano principal mayor.

<details><summary>Solución</summary>

Centro: c = (300 + 100)/2 = **200 kPa** · Radio: R = √(100² + 80²) = **128,1 kPa**.
**σ1 = 328,1 kPa** · **σ3 = 71,9 kPa** · **τmax = R = 128,1 kPa** (en planos a 45° de los principales).
Ángulo: tan 2θ = 80/100 → 2θ = 38,7° en el círculo → **θ = 19,3°** en el elemento.

</details>

## G3. Rotura drenada y sin drenaje

a) Una arcilla da en el ensayo de compresión simple qu = 90 kPa. ¿Cuál es su resistencia sin drenaje su?
b) Una arena (c' = 0, φ' = 30°) está con σ'3 = 100 kPa. ¿Qué σ'1 provoca la rotura?
c) Una arena con φ' = 25° rompe con σ'1 = 200 kPa. ¿Cuánto valía σ'3?

<details><summary>Solución</summary>

a) En compresión simple σ3 = 0 y el círculo de rotura toca la envolvente horizontal τ = su: **su = qu/2 = 45 kPa**.

b) σ'1 = 100·tan²(60°) = 100·3 = **300 kPa**.

c) tan²(57,5°) = 2,464 → σ'3 = 200/2,464 = **81,2 kPa**. Comprobación: centro 140,6 y radio 59,4 kPa; sen φ' = 59,4/140,6 = 0,423 → φ' = 25°.

</details>

## G4 (opcional). Ancla en arcilla

Un ancla de succión se instala en un fondo de arcilla homogénea bajo 50 m de agua (γsat = 16 kN/m³, K₀ = 0,6).
a) Calcula σ'v y σ'h a 8 m bajo el fondo.
b) Un ensayo de compresión simple de esa arcilla da qu = 60 kPa. Dibuja el círculo de Mohr de rotura y da su.
c) El ancla recibe un tirón brusco en un temporal. ¿Cómo responde la arcilla en ese instante y qué parámetro de resistencia usarías?

<details><summary>Solución</summary>

a) σ'v = 8·(16 − 10) = **48 kPa** (la lámina de 50 m no influye) · σ'h = 0,6·48 = **28,8 kPa**.

b) Círculo con σ3 = 0 y σ1 = 60 kPa: centro 30, radio 30. Envolvente horizontal y tangente: **su = 30 kPa**.

c) El tirón es rápido y la arcilla es muy poco permeable: el agua no sale, la carga la toma la presión intersticial y la tensión efectiva casi no cambia. Trabaja **sin drenaje**: se comprueba con **su**. A largo plazo, con carga mantenida, consolidaría y habría que usar c' y φ'.

</details>

## Preguntas

**GT1. ¿Qué son las tensiones efectivas y por qué la profundidad del mar no las cambia?**

<details><summary>Respuesta modelo</summary>

Son la parte de la tensión total que soporta el **esqueleto de partículas**: **σ' = σ − u**, y son las que gobiernan la resistencia y la deformación del suelo. Al añadir metros de agua sobre el fondo, **la tensión total y la presión intersticial aumentan lo mismo** (γw por esa altura) y se anulan, así que σ' solo depende del **peso sumergido** del suelo, Σ bi·(γsat − γw).

</details>

**GT2. ¿Por qué la tensión horizontal efectiva salta en el contacto entre dos estratos y la vertical no?**

<details><summary>Respuesta modelo</summary>

La vertical efectiva es la **suma de pesos sumergidos** y es continua: en el contacto vale lo mismo arriba y abajo. La horizontal efectiva es **K₀·σ'v**, y **cada suelo tiene su coeficiente de empuje al reposo**: al cambiar de estrato cambia K₀ y σ'h salta. Como u también es continua, la horizontal total salta lo mismo.

</details>

**GT3. ¿Qué ensayo de laboratorio usas para saber si un suelo es granular o cohesivo?**

<details><summary>Respuesta modelo</summary>

La **granulometría por tamizado**: se pasa la muestra por una serie de tamices y se mira qué porcentaje pasa por el tamiz de finos (≈ 0,075–0,08 mm). Si predominan los gruesos (arenas y gravas) es **granular**; si predominan los finos (limos y arcillas), **cohesivo**. Se completa con los **límites de Atterberg**, que dicen si los finos son plásticos (arcilla) o no (limo).

</details>

**GT4. ¿Cómo se comporta un suelo granular y cómo uno cohesivo?**

<details><summary>Respuesta modelo</summary>

El **granular** (arena) es muy permeable: el agua sale enseguida al cargarlo, trabaja **drenado** y su resistencia es por **rozamiento** (c' ≈ 0, φ'), que depende de la tensión efectiva. El **cohesivo** (arcilla) es muy poco permeable: ante cargas rápidas el agua no sale y trabaja **sin drenaje**, con resistencia **su** (envolvente horizontal en Mohr). A largo plazo la arcilla consolida y pasa a comportarse drenada.

</details>

**GT5. Aplicas una carga rápida con un ancla en una arena y en una arcilla. ¿Cómo evolucionan las tensiones efectivas?**

<details><summary>Respuesta modelo</summary>

En la **arena** el agua drena casi al instante: la sobrepresión intersticial se disipa enseguida y **la carga pasa directamente a tensión efectiva**. En la **arcilla** el agua no tiene tiempo de salir: al principio **casi toda la carga la toma la presión intersticial** y la tensión efectiva apenas cambia; con el tiempo la sobrepresión se disipa (**consolidación**) y la tensión efectiva va creciendo.

</details>

**GT6. ¿Qué ensayos hay para la granulometría de la fracción fina y cuál es el más indicado?**

<details><summary>Respuesta modelo</summary>

El tamizado no sirve por debajo de ~0,075 mm, así que para los finos se usa la **sedimentación**: se dispersa la muestra en agua y se mide cómo sedimentan las partículas (**ley de Stokes**), con el **densímetro (hidrómetro)** o la pipeta. También hay difracción láser. El estándar es la **sedimentación con densímetro**.

</details>

**GT7. ¿Qué ensayos sencillos de laboratorio miden la plasticidad del suelo?**

<details><summary>Respuesta modelo</summary>

Los **límites de Atterberg**: el **límite líquido** (cuchara de Casagrande o cono de penetración) y el **límite plástico** (humedad a la que un rollito de 3 mm se agrieta). Su diferencia es el **índice de plasticidad**, que con la **carta de Casagrande** clasifica los finos como arcillas o limos de alta o baja plasticidad.

</details>

**GT8. ¿Cuáles son las fases del reconocimiento del fondo para un proyecto offshore?**

<details><summary>Respuesta modelo</summary>

1) **Gabinete:** la más barata; recopilar los datos existentes y definir qué falta. 2) **Geofísica:** batimetría y **sísmica de reflexión** (ondas P; las S no viajan por fluidos); **más frecuencia da más resolución pero menos penetración**. 3) **Geotecnia**, apoyada en la geofísica: buque de reconocimiento con **ensayos in situ (CPT) y muestras**. Cada fase cuesta más que la anterior (meses y de uno a varios millones).

</details>

**GT9. ¿Qué mide el CPT y cómo distingue arcilla de arena?**

<details><summary>Respuesta modelo</summary>

Se hinca una varilla con punta cónica a **velocidad constante** y se registran de forma continua la **resistencia por punta**, el **rozamiento en el fuste (manguito)** y la **presión intersticial**. **Punta alta indica arena; baja, arcilla.** La relación **fuste/punta alta indica arcilla** y baja, arena. Se hace desde el fondo (seabed) o desde el buque dentro de un sondeo (downhole).

</details>

**GT10. ¿Qué tipos de cimentaciones y estructuras offshore hay según la profundidad?**

<details><summary>Respuesta modelo</summary>

**Apoyadas en el fondo** (aguas someras y medias): **gravedad, monopilote y jacket con pilotes**. **Flotantes** (aguas profundas): **TLP**, fondeada con tendones en tensión; **spar**, un cilindro largo lastrado; y **semisumergible**, con pontonas y columnas y fondeo en catenaria. Al aumentar la profundidad las apoyadas dejan de ser rentables y se pasa a flotantes.

</details>

---

[← Sesión 3](<3 - Mareas y marea meteorologica (teoria).md>) · [Volver al plan](README.md) · Siguiente: [Sesión 5 · Corrientes y nivel del mar →](<5 - Corrientes y nivel del mar (teoria).md>)
