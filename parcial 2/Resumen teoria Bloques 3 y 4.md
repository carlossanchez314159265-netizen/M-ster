---
title: "Oceanografía · Resumen de teoría"
subtitle: "Bloque 3: Viento y variables atmosféricas · Bloque 4: Corrientes y nivel del mar"
lang: es
---

# Cómo usar este resumen

Solo teoría, sacada de las diapositivas del profesor (Bloques 3 y 4). Las fórmulas aparecen para entender de qué depende cada cosa, no para hacer cuentas. Al final de cada bloque hay una lista de **ideas que caen fijo**.

# BLOQUE 3 · VIENTO Y VARIABLES ATMOSFÉRICAS

## 0. Por qué le importa el viento al ingeniero naval

- **Estabilidad:** momento escorante por la presión del viento sobre la obra muerta (Código IS 2008, criterio meteorológico).
- **Maniobra:** deriva y pérdida de gobierno a baja velocidad.
- **Amarre y fondeo:** cargas en estachas, defensas y fondeos (ROM 3.1).
- **Oleaje:** el viento lo genera (fetch, duración).
- **Operabilidad:** límites para grúas, prácticos, helicópteros, operaciones offshore.
- **Propulsión y consumo:** resistencia aerodinámica, derrota meteorológica, propulsión asistida por viento.

Objetivos del bloque: estimar el viento a partir de una carta de presión; llevar una medida a la referencia estándar (aparente → verdadero, a 10 m, cambiar el promedio); caracterizar el clima de viento; elegir el viento de cálculo.

## 1. Física del viento

### El aire

- Composición (aire seco, en volumen): 78 % N₂, 21 % O₂, 0,93 % argón, 0,04 % CO₂. Vapor de agua variable (≈ 1 % a nivel del mar).
- Capas de la atmósfera: troposfera, estratosfera, mesosfera, termosfera, exosfera.

### Densidad del aire

- Gas ideal: **ρ = p / (Rd · T)**, Rd = 287 J/(kg·K), T en kelvin.
- Baja al subir la temperatura: ≈ 1,34 kg/m³ a −10 °C; ≈ 1,16 kg/m³ a 30 °C. **Cambia ≈ 15 % entre invierno frío y verano cálido.**
- El vapor de agua es más ligero: el aire húmedo es **algo menos** denso (≈ 1 %).
- Con la altura baja ≈ 10 % por km: despreciable en las alturas de un buque.
- **Valor de proyecto: 1,225 kg/m³** (atmósfera estándar, 15 °C, 1013,25 hPa).
- Importa porque **la carga de viento va con ρ·U²**.

### Las tres fuerzas que mueven el aire

1. **Gradiente de presión:** empuja de altas a bajas presiones, perpendicular a las isobaras. Más fuerte cuanto más juntas están.
2. **Coriolis:** **no acelera, solo desvía** (a la derecha en el HN, a la izquierda en el HS). Crece con la velocidad y la latitud; **nula en el ecuador**. f = 2Ω sen φ.
3. **Rozamiento:** frena el aire en el primer kilómetro; menor sobre el mar que sobre tierra.

### Lejos de la superficie (≳ 1 km): sin rozamiento

- **Isobaras rectas → viento geostrófico:** presión = Coriolis. Sopla **paralelo a las isobaras**, más fuerte cuanto más juntas. Vg = Δp / (ρ·f·d).
- **Isobaras curvas → viento de gradiente.** En el HN gira antihorario en borrascas y horario en anticiclones.
- **Regla de Buys-Ballot (HN):** con el viento en la espalda, **las bajas quedan a la izquierda**.

### Borrasca frente a anticiclón (mismo gradiente)

- **Borrasca:** el gradiente apunta hacia dentro y Coriolis hacia fuera; la diferencia da la centrípeta → **subgeostrófico** (V < Vg).
- **Anticiclón:** Coriolis apunta hacia dentro y tiene que dar el gradiente y la centrípeta → **supergeostrófico** (V > Vg).
- **Pero en la realidad las borrascas tienen más viento:** en el anticiclón el gradiente admisible está limitado (Vg ≤ f·R/4) y se anula hacia el centro (R → 0): isobaras separadas y viento flojo. En las borrascas el gradiente puede ser muy intenso.

### Cerca de la superficie: capa límite (capa de Ekman, 0,1–1 km)

El rozamiento frena el viento y lo hace **cruzar las isobaras hacia la baja**. Viento a 10 m frente al geostrófico:

| | Sobre el mar | Sobre tierra |
|---|---|---|
| Velocidad | 0,7–0,8 · Vg | 0,4–0,6 · Vg |
| Giro hacia la baja | 10–20° | 30–45° |

El espesor de la capa límite **crece** con viento fuerte (mezcla mecánica) y con aire más frío que el mar (convección); **se reduce** con aire cálido sobre mar frío.

## 2. El viento en la superficie del mar

### Un dato de viento siempre lleva: altura, promedio y fuente

El mismo temporal: 20,0 m/s (1 min, 35 m) · 19,8 (racha 3 s, 10 m) · 17,9 (1 min) · 16,5 (10 min) · 15,4 (1 h). **Cuanto más corto el promedio, más alto el valor.** De 15,4 a 20,0: ×1,30 en velocidad, ×1,69 en carga.

| Referencia | Altura | Promedio | Uso |
|---|---|---|---|
| OMM | 10 m | 10 min (racha 3 s) | Observación meteorológica |
| ISO 19901-1 · DNV-RP-C205 | 10 m | **1 h** | Estructuras offshore |
| Eurocódigo EN 1991-1-4 | 10 m | 10 min | Estructuras en tierra y portuarias |
| OCIMF | 10 m | **30 s** | Buques amarrados |
| NHC (Saffir-Simpson) | 10 m | 1 min | Huracanes |
| Código IS 2008 (OMI) | — | P = 504 Pa | Criterio meteorológico |

### Por qué varía con la altura y con el tiempo

- **Altura:** la superficie frena el aire por su rugosidad y la turbulencia transmite ese déficit hacia arriba; cuanto más alto, menos déficit. Crece hasta ~1 km.
- **Tiempo:** el flujo es turbulento (segundos-minutos: ráfagas), más ciclo diario (brisas), borrascas (días), estaciones y NAO (meses-años).

### Perfil logarítmico (atmósfera neutra, capa superficial)

**U(z) = (u*/κ) · ln(z/z₀)**

- u*: velocidad de fricción, u* = √(τ/ρa). Sobre el mar u* = U₁₀·√C₁₀ (C₁₀ ≈ 1–2,5·10⁻³).
- κ = 0,4: constante de von Kármán.
- **z₀: longitud de rugosidad.** Mar ≈ 0,1–1 mm; campo abierto ≈ 3 cm.
- A 40 m el viento es ≈ 13 % mayor que a 10 m sobre el mar (24 % sobre tierra).

### Sobre el mar la rugosidad la pone el oleaje

- **Charnock:** z₀ = αCh · u*²/g, αCh ≈ 0,011–0,018 (mayor con mar joven). La rugosidad depende del propio viento → **se resuelve iterando**. Tiene base física; la usan los modelos meteorológicos y de oleaje.
- **Ley potencial:** U(z) = U₁₀·(z/10)^α, α ≈ 0,12 en mar abierto (DNV). Empírica, sin iteración, no distingue estado de mar ni estabilidad; aceptable en los primeros 100 m.
- Diferencia entre ambas: ≈ 4 % en velocidad, ≈ 8 % en carga.

### Estabilidad atmosférica: la burbuja que sube

Una burbuja que sube se enfría ≈ 9,8 °C/km (adiabática seca).

| | Estable (z/L > 0) | Neutra (z/L ≈ 0) | Inestable (z/L < 0) |
|---|---|---|---|
| La burbuja | Queda más fría: vuelve a bajar | Igual que el entorno | Queda más caliente: sigue subiendo |
| Cuándo | **Aire cálido sobre mar frío** (primavera en el Cantábrico) | **Viento fuerte y cielo cubierto** | **Aire frío sobre mar cálido** (invierno, tras frente frío) |
| Perfil | Mucha cizalla: el viento crece rápido con la altura | Logarítmico: **caso de diseño habitual** | Más uniforme; **rachas más fuertes** |

L: longitud de Monin-Obukhov.

### Turbulencia y ráfagas

- **Intensidad de turbulencia Iu = σu/U:** sobre el mar en temporal ≈ 0,06–0,10; sobre tierra, el doble.
- **Ráfaga:** máximo de la media de 3 s (en el ejemplo, un 21 % sobre la media de 10 min).
- **Espectro:** energía de segundos a minutos; **excita los movimientos lentos de buques amarrados y con posicionamiento dinámico** (pico de Kaimal en T ≈ 44 s; banda 30–300 s).
- Kaimal: plano a baja frecuencia y caída en f^(−5/3) a alta.

### Espectros de viento

| Espectro | Origen | Rasgo | Uso |
|---|---|---|---|
| von Kármán (1948) | Turbulencia isotrópica | Forma de referencia, f^(−5/3) | Aeronáutica, ingeniería de viento |
| Davenport (1961) | Medidas en tierra | No depende de la altura | Edificios y estructuras en tierra |
| Harris (1971) | Revisión de Davenport | Corrige la baja frecuencia | Primeras recomendaciones offshore |
| Kaimal (1972) | Terreno llano (Kansas) | Depende de la altura; pico en f ≈ U/(4L) | **Aerogeneradores (IEC 61400-1)** |
| **Frøya / NPD** | Temporales en la costa noruega | **Mucha energía en minutos** | **ISO 19901-1, DNV: plataformas, buques amarrados, DP** |
| Ochi-Shin (1988) | Medidas sobre el mar | Menos energía a baja frecuencia que Frøya | Alternativa offshore |

**Para buques y flotantes, la normativa offshore recomienda Frøya/NPD**: recoge la energía de baja frecuencia que excita los movimientos lentos.

### Convertir entre promedios

Fórmula de Frøya (ISO 19901-1, DNV): pasa de la media horaria a 10 m a cualquier altura y promedio. Factores a 10 m respecto a 1 h (con U₀ = 20 m/s): racha 3 s ×1,32; 1 min ×1,19; 10 min ×1,08. **Antes de usar un dato o un criterio, comprueba su promedio.**

## 3. Variabilidad y clima del viento

### Tiempo frente a clima

- **Tiempo:** estado de la atmósfera en un lugar y momento → para **operar** (derrota meteorológica, ventanas, maniobras).
- **Clima:** estadística de muchos años (medias, frecuencias, extremos) → para **diseñar** (viento de proyecto, regímenes medio y extremal, operabilidad anual).

### Circulación general

El ecuador recibe mucha más energía que los polos; atmósfera y océano redistribuyen el calor. Tres células por hemisferio (**Hadley, Ferrel, polar**):

- 0–5°: calmas ecuatoriales (*doldrums*), aire que asciende.
- 5–30°: **alisios** del NE (HN) y del SE (HS).
- ≈ 30°: altas subtropicales y calmas (latitudes de los caballos).
- **30–60°: vientos del oeste y trayectoria de las borrascas: aquí está la Península.**

Herencia naval: las rutas a América bajaban a buscar los alisios y volvían por los oestes.

### Brisas

- El agua tiene más capacidad calorífica y mezcla el calor: **de día la tierra se calienta más que el mar**, de noche se enfría más.
- **De día, brisa de mar (virazón):** el aire sube sobre tierra, deja una baja relativa y entra aire del mar (retorno en altura: célula de brisa). Arranca a media mañana, máxima a primera hora de la tarde.
- **De noche, brisa de tierra (terral):** al revés y **más débil** (menor contraste térmico).
- En el HN la brisa gira a la derecha a lo largo del día (Coriolis). En la línea de convergencia pueden formarse chubascos.

### Vientos locales de España

| Viento | Dónde | Cómo se forma | Rasgos |
|---|---|---|---|
| **Levante / poniente** (E / W) | Estrecho y Alborán | Anticiclón sobre Europa + baja relativa en el golfo de Cádiz; se canaliza y acelera | Frío y húmedo en la orilla E, cálido y seco en la W; ~165 días/año; fuerza 7–8 |
| **Tramontana** (N) | Ampurdán, golfo de León, N de Mallorca y Menorca | Anticiclón atlántico-cantábrico frente a borrasca en León/Génova; tras frentes fríos | Seco, frío, violento, persistente; invierno y equinoccios; olas de 3–4 m |
| **Cierzo / mestral** (NW) | Valle del Ebro; sale al mar como mestral | Anticiclón al NW + borrasca en el golfo de Génova; el valle canaliza | Fuerte, seco, frío; a menudo a la vez que la tramontana |
| **Galerna** (W–NW) | Cantábrico (Ontón–Biarritz) | Frente frío de una borrasca en el golfo de Vizcaya, o típica de verano sin borrasca | Salto brusco al NW, muy racheado, **caída de hasta 12 °C en 20 min**; 1878: 322 pescadores ahogados |

### Estacionalidad

- **Invierno:** máximos en Galicia y en el Ampurdán/golfo de León; estación de temporales. La corriente en chorro y las borrascas bajan de latitud.
- **Verano:** el anticiclón de las Azores sube y bloquea las borrascas; baja térmica peninsular; Mediterráneo casi en calma.
- **Estrecho:** fuerte todo el año (manda el viento local).
- **Canarias:** al revés, **máximo en verano** (alisio reforzado).
- Consecuencia: las operaciones sensibles se planifican en ventanas de verano y **la operabilidad se calcula mes a mes, no con la media anual**.

### Escenarios del IPCC y cambio climático

- Un escenario es una hipótesis coherente de emisiones, población, economía y tecnología. **No es una predicción: no tiene probabilidad asignada.**
- AR5 (2014): **RCP** (solo forzamiento radiativo, W/m²). AR6 (2021): **SSP** (añaden la narrativa socioeconómica). El número significa lo mismo: RCP4.5 ≈ SSP2-4.5; RCP8.5 ≈ SSP5-8.5.
- Calentamiento a 2081–2100: de 1,4 °C (SSP1-1.9) a 4,4 °C (SSP5-8.5). Nivel del mar en 2100: de 0,38 a 0,77 m.
- El ingeniero suele acotar con uno intermedio (SSP2-4.5) y uno alto (SSP5-8.5).
- **Viento:** el medio baja algo (hasta ~10 % en el Mediterráneo y la costa atlántica ibérica); en los extremos **los modelos no se ponen de acuerdo**. **Para el diseño naval pesa más la subida del nivel del mar.**

## 4. Fuentes de datos de viento

| | Medidas in situ | Satélite | Modelos |
|---|---|---|---|
| Qué es | Anemómetros en boyas, estaciones, mástiles, lidar flotante | **Escaterómetros**: viento a 10 m a partir de la rugosidad del mar | Reanálisis y retroanálisis |
| A favor | El dato real, con turbulencia y rachas | Todo el océano sin poner nada en el agua | Series largas, continuas, en cualquier punto |
| En contra | Un punto, series cortas, huecos | Solo cuando pasa el satélite; no llegan a la costa | **Suavizan: ERA5 subestima los vientos fuertes** |
| Ejemplos | REDEXT, FINO, lidar | ASCAT (Metop) | ERA5, SIMAR |

En ingeniería se combinan: **la serie larga la da el modelo; las medidas la validan y corrigen, sobre todo en los extremos.**

- **Medidas in situ:** mástil fijo (referencia, caro, aguas someras); mástil flotante (caro, hay que corregir el movimiento); **lidar flotante** (perfil hasta la altura de buje, mejor calidad/coste, hay que validarlo); **boya** (≈ 3 m, la más disponible; el movimiento y el abrigo de las olas falsean la medida; hay que llevarla a 10 m y al mismo promedio).
- **Escaterómetro:** radar de microondas inclinado; más viento → mar más rugoso → más señal; varias antenas dan la dirección. Celdas de 12,5 km. Sirve para validar modelos y ver la estructura de un temporal.
- **Modelos:** ERA5 (ECMWF/Copernicus, 1940–hoy, 0,25°, horario, 10 y 100 m); SIMAR (Puertos del Estado, 1958–hoy, nodos frente a la costa, 10 m).

**Cinco preguntas antes de usar un dato:** ¿medido o modelado? ¿a qué altura? ¿qué promedio? ¿cuántos años? ¿está validado (sobre todo en extremos)?

## 5. Del dato al diseño

- **Régimen medio** (¿cómo es normalmente?): rosa de vientos y Weibull → **operabilidad, fatiga, recurso energético**.
- **Régimen extremal** (¿el peor que espero?): máximos anuales (Gumbel, GEV) o picos sobre umbral (POT) → **cargas de diseño, amarres, estabilidad**.
- Son las mismas herramientas que en el oleaje; solo cambia la variable.

### Rosa de vientos

- **Convenio: el viento se da de dónde viene** (las corrientes, hacia dónde van).
- Sectores de 22,5° (16) o de 30° (12); % de tiempo en cada uno. Calmas (< 0,5 m/s) en el centro.
- **La dirección más frecuente no tiene por qué ser la de los vientos más fuertes.**
- Uso: orientar muelles y dársenas, maniobras de entrada, lado de atraque, reparto de amarras.

### Weibull

- c (escala) ≈ cerca de la media; **k (forma): cuanto mayor, más regular el viento**; en mar abierto k ≈ 2 (= Rayleigh).
- Ajuste por momentos, gráfico (papel de Weibull: recta) o máxima verosimilitud.
- Comprobar el ajuste en la cola; ajustar por estación y sector para operabilidad. **No sirve para extremos** (ajusta el cuerpo, no los temporales).

### Recurso energético

- **P = ½ · ρ · A · U³: la potencia va con el cubo.** Un 5 % de error en U es un 16 % en P.
- **Límite de Betz: 16/27 ≈ 59 %.**
- **La media del cubo no es el cubo de la media:** hace falta la distribución completa (Weibull).
- El aire frío pesa más: ~7 % más de potencia en invierno con el mismo viento. El perfil supuesto (log o potencial) cambia el resultado de 10 a 100 m un 28 %.
- Para evaluar recurso: medir a la altura de buje al menos un año, con temperatura y presión, y corregir con un reanálisis largo.

### Operabilidad y extremos

- Operabilidad = fracción del tiempo bajo el límite de la operación. Se calcula **mes a mes**. **No basta el porcentaje: hace falta persistencia** (una ventana seguida tan larga como la operación).
- Probabilidad de ver el valor de periodo de retorno T en N años: **P = 1 − (1 − 1/T)^N**. Con T = 50 y N = 25: ≈ 40 %. **El viento de 50 años no es raro para un buque.**
- Antes de ajustar extremos: corregir el sesgo del reanálisis y usar muchos años.

### Del viento a la fuerza

**F = ½ · ρa · C · A · U²**: la carga va con el cuadrado. Por eso cada norma fija la altura y el promedio del viento de cálculo (de media horaria a racha de 3 s del mismo temporal: +65 % de carga).

## Ideas que caen fijo · Bloque 3

1. Coriolis solo desvía; nula en el ecuador; a la derecha en el HN.
2. Geostrófico: paralelo a las isobaras (presión = Coriolis), por encima de ~1 km.
3. Buys-Ballot (HN): viento en la espalda, bajas a la izquierda.
4. Borrasca subgeostrófica, anticiclón supergeostrófico; pero las borrascas tienen más viento.
5. En superficie, el viento se frena y cruza las isobaras hacia la baja (más sobre tierra).
6. Un dato de viento sin altura y promedio no sirve. OMM 10 min; offshore 1 h; OCIMF 30 s; NHC 1 min.
7. Perfil logarítmico; sobre el mar z₀ por Charnock (iterando). Potencial: atajo empírico.
8. Estable = aire cálido sobre mar frío; inestable = aire frío sobre mar cálido; neutro = caso de diseño.
9. Frøya/NPD para buques y flotantes; Kaimal para aerogeneradores.
10. ERA5 subestima los vientos fuertes: los extremos se corrigen con medidas.
11. Viento: de dónde viene. Corriente: hacia dónde va.
12. Weibull para el régimen medio, nunca para extremos. Potencia ∝ U³, Betz 59 %.

# BLOQUE 4 · CORRIENTES Y NIVEL DEL MAR

## 0. Por qué importan

- **Calado y resguardo:** el agua disponible cambia metros en un día; ventanas de marea para entrar en puerto.
- **Amarre:** las estachas deben seguir la carrera de marea y aguantar las ondas largas de la dársena.
- **Maniobra:** una corriente transversal desvía el buque; a poca velocidad, manda la deriva.
- **Navegación y consumo:** un nudo a favor o en contra cambia consumo y hora de llegada.
- **Oleaje y corriente:** con corriente en contra la ola se acorta y se peralta.
- **Cotas de diseño:** muelles y plataformas se proyectan sobre un nivel extremo (marea + meteorológica + ola + subida del mar).

### El nivel en un punto es una suma

- **Nivel medio:** sube milímetros al año.
- **Marea astronómica:** horas a años; predecible.
- **Marea meteorológica:** horas a días; presión y viento.
- **Oleaje:** segundos; en la costa añade *set-up* y *run-up*.

**SWL = MSL + marea + meteorológica · TWL = SWL + set-up + run-up**

## 1. La marea astronómica

**Definición:** oscilación periódica del nivel del mar producida por la atracción gravitatoria de la Luna y el Sol. Se distingue de la meteorológica (viento y presión). Es suma de componentes armónicas de periodo conocido → **se predice con años de antelación**. La respuesta del océano es dinámica: batimetría y costa fijan la amplitud y la fase locales.

### La fuerza generadora

- La Luna atrae cada partícula con G·M·m/r²: un 3,4 % más en el punto más cercano y un 3,2 % menos en el más lejano que en el centro de la Tierra.
- Tierra y Luna giran alrededor de su centro de masas común (a ~4700 km del centro de la Tierra, dentro de ella). En esa traslación **la aceleración centrífuga es igual en todos los puntos**.
- **Fuerza generadora = atracción local − atracción en el centro.** Apunta hacia la Luna en el lado cercano y al revés en el lejano → **dos abultamientos**. A 90° el nivel baja.
- F ≈ 2·G·M·a/d³ (una diezmillonésima de g). **Va con 1/d³**: por eso el Sol, con mucha más masa, solo genera **0,46 veces** la marea lunar.
- En la marea de equilibrio el océano es un elipsoide alargado hacia la Luna; ≈ 0,5 m entre abultamiento y depresión.

### Día lunar

La Tierra gira bajo los dos abultamientos (dos pleamares y dos bajamares). La Luna avanza ~12° al día → **día lunar de 24 h 50 min**; pleamares cada **12 h 25 min (M2 = 12,42 h)**; **cada día la pleamar llega ~50 min más tarde**.

### Vivas y muertas

- **Sicigias** (luna nueva y llena): Sol y Luna alineados → **vivas** ≈ M2 + S2.
- **Cuadraturas** (cuartos): a 90° → **muertas** ≈ M2 − S2.
- Ciclo de **14,8 días** (medio mes sinódico de 29,5).
- Las mayores: **vivas equinocciales** (marzo y septiembre), y más si coinciden con el perigeo.

### Declinación, órbitas y ciclo nodal

- **Declinación:** la Luna no está sobre el ecuador → **desigualdad diurna** (las dos pleamares del día distintas).
- **Ciclo nodal de 18,6 años:** la órbita lunar está inclinada 5,1° sobre la eclíptica y su línea de nodos gira cada 18,6 años; la declinación máxima varía entre 18,3° y 28,6°. M2 cambia ±3,7 %; K1 ±11 %; O1 ±19 %.
- **Órbitas elípticas:** más marea en el perigeo lunar (cada 27,6 días) y en el perihelio (enero).

### La marea real: puntos anfidrómicos

- Los continentes cortan el paso de los abultamientos: la marea se propaga como **onda larga a c = √(gh)** (≈ 200 m/s en 4000 m), **más lenta que el giro del ecuador** (≈ 460 m/s): no puede seguir a la Luna.
- Por Coriolis, la onda **gira alrededor de puntos anfidrómicos** (antihorario en el HN).
- **En el punto anfidrómico la amplitud de esa componente es nula** (puede haber marea de otras).
- **Líneas cotidales:** unen puntos con pleamar a la misma hora.
- Carreras de más de 10 m lejos de los anfidrómicos, en plataformas anchas y bahías que resuenan (Fundy, Saint-Malo).

### Análisis armónico

η(t) = Z₀ + Σ Hi·cos(ωi·t − gi). Las amplitudes Hi y fases gi se obtienen **ajustando un año de registro horario de un mareógrafo**; con ellas se hacen los anuarios.

| Componente | Periodo | Origen |
|---|---|---|
| M2 | 12,42 h | Luna, semidiurna |
| S2 | 12,00 h | Sol, semidiurna |
| N2 | 12,66 h | Elipse lunar |
| K1 | 23,93 h | Luna y Sol, diurna |
| O1 | 25,82 h | Luna, diurna |
| M4 | 6,21 h | **Aguas someras** |

### Tipos de marea: factor de forma F = (K1 + O1) / (M2 + S2)

| F | Tipo |
|---|---|
| < 0,25 | Semidiurna |
| 0,25 – 1,5 | Mixta, predominantemente semidiurna |
| 1,5 – 3 | Mixta, predominantemente diurna |
| > 3 | Diurna |

- **Atlántico y Cantábrico españoles: semidiurnas** (F < 0,25).
- **Mediterráneo:** carreras de pocos decímetros, comparables a la meteorológica. Semidiurna en Málaga; mixta en Barcelona (predominio semidiurno) y Valencia (predominio diurno).

### Clasificación por carrera

**Micromareal < 2 m · mesomareal 2–4 m · macromareal > 4 m.** Santander 4,80, Bilbao 4,56, Vigo 4,18 (macro); Cádiz 3,99 (meso); Tarifa 1,30, Valencia 0,50, Barcelona 0,42 (micro). El Estrecho separa dos mundos. Al dar una carrera hay que decir cuál (media, de vivas, máxima astronómica).

### Corrientes de marea y prisma de marea

- **Prisma de marea:** volumen que entra y sale de una ría o bahía en cada marea (≈ área × carrera); tiene que pasar por la boca. **Boca más estrecha → corriente más rápida.**
- Dominan donde la carrera supera ~1,5 m: rías gallegas y estuarios cantábricos.
- Más intensas: **Estrecho de Gibraltar** (umbral de Camarinal, hasta 3,4 m/s), boca de Santander (1,5 m/s en vaciante), Ferrol (0,9–1 m/s), Sancti Petri. En plataforma abierta (BiMEP) solo 0,1–0,2 m/s y manda el viento. **En el Mediterráneo son débiles y dominan las de viento.**

## 2. Marea meteorológica y seiches

### Marea meteorológica

- **Residuo = nivel observado − marea astronómica predicha.**
- Causas: **presión** (barómetro invertido) y **viento** (arrastre y transporte de Ekman).
- Escala: horas a días (la de las borrascas). Decímetros en España; metros en plataformas anchas y someras (> 8 m con Katrina, 2005).
- **Lo peligroso: que coincida con pleamar de vivas.**
- En aguas someras marea y sobreelevación interactúan: no siempre se suman sin más.

### Barómetro invertido

**Δη ≈ −Δp/(ρg) ≈ −1 cm por hPa.** 980 hPa → +33 cm; 1035 hPa → −22 cm. **El anticiclón también cuenta: baja el mar y resta calado.** Es una respuesta estática: vale si la borrasca va despacio frente a √(gh); si avanza a √(gh), **resonancia** (meteotsunamis).

### Efecto del viento

- **Viento hacia la costa:** acumula agua. Δη ≈ τ·L/(ρ·g·h): **más sube cuanto más ancha y somera la plataforma** (Cantábrico ~2 cm; Mar del Norte ~0,9 m).
- **Viento paralelo a la costa:** por Coriolis el agua va **90° a la derecha** (transporte de Ekman, HN). **Costa a la derecha del viento → el nivel sube.** Costa a la izquierda → el agua se aleja, el nivel baja y **aflora** agua profunda.
- **Mar del Norte, 1953:** meteorológica + pleamar de vivas; más de 1800 muertos en los Países Bajos; origen del Plan Delta.

### Seiches

- **Oscilación libre y estacionaria** del agua en una cuenca cerrada o semicerrada (lago, bahía, puerto, dársena).
- **Su periodo es el propio de la cuenca** (depende de longitud y profundidad), no del forzamiento. Si el forzamiento tiene un periodo cercano → resonancia.
- Cerrada: T₁ = 2L/√(gh). **Abierta: T₁ = 4L/√(gh) (el doble).**
- Periodos de 25 s a varios minutos: **los de los modos horizontales del buque amarrado** (avance y deriva).
- **En el nodo el nivel no se mueve pero la corriente horizontal es máxima.**

### Ondas infragravitatorias (25 s – 5 min)

1. **Nacen de los grupos de olas:** bajo las olas altas el nivel medio baja y bajo las bajas sube: onda larga ligada al grupo.
2. **Se liberan en la rompiente** (y el punto de rotura que avanza y retrocede genera más).
3. Con 1–3 km de longitud **los diques no las frenan**: entran por la bocana y hacen resonar dársenas. El nivel sube centímetros, pero corrientes y buques amarrados se mueven mucho.

### Meteotsunamis: la rissaga de Ciutadella (15-6-2006)

1. Un salto de presión de pocos hPa viaja con un frente atmosférico.
2. **Resonancia de Proudman:** si avanza a √(gh) de la plataforma, la onda crece mientras viaja con él.
3. **Resonancia del puerto:** un puerto largo y estrecho con periodo propio parecido (~10 min) la amplifica otra vez → 4–5 m, más de 40 embarcaciones dañadas.
4. **Con cielo despejado y sin temporal: la mar en calma no avisa.**

## 3. Corrientes

### Cuatro corrientes que se suman

| | Origen | Magnitud |
|---|---|---|
| **Marea** | Periódica (12,4 h); domina en rías, estuarios y estrechos | 0,1–2 m/s; más en estrechos |
| **Viento** | Arrastre superficial en temporal; gira con Coriolis (Ekman) | cm/s a decenas de cm/s |
| **Circulación general** | Gradientes de presión y densidad equilibrados con Coriolis (geostrófica); giros y corrientes de frontera | cm/s; hasta 2 m/s en la corriente del Golfo |
| **Rotura del oleaje** | Corriente longitudinal y de retorno | Solo en la rompiente; hasta ~1 m/s |

Se caracterizan por separado y se combinan para el diseño. **La corriente se da hacia donde va.**

### Espiral de Ekman (HN)

1. **Capa superficial:** ~**45° a la derecha** del viento.
2. **Capas inferiores:** las mueve el rozamiento de la de encima; cada vez más lentas y más giradas → espiral, limitada a unos 50–100 m.
3. **Transporte total de la columna: 90° a la derecha del viento.** M = τ/(ρ·f) (solo así Coriolis equilibra el empuje del viento).

### Afloramiento gallego

- **Primavera-verano:** el anticiclón de las Azores trae **viento del norte** por la costa occidental → transporte de Ekman hacia el **oeste** → el agua superficial se aleja → **sube agua profunda, fría y rica en nutrientes**.
- **Otoño-invierno:** viento del sur → **hundimiento** (el agua se acumula contra la costa y baja).
- Interés: tomas de refrigeración, acuicultura (bateas), nieblas costeras. Mismo mecanismo en Canarias-NW de África, Perú y California.

### Circulación general

- **Corriente geostrófica:** la pendiente de la superficie y Coriolis se equilibran (f·U = g·Δη/Δx). La pendiente empuja del alto al bajo; Coriolis desvía a la derecha → **el agua circula a lo largo de las líneas de igual nivel, con el lado alto a su derecha** (como el viento en un anticiclón). Domina lejos de la costa y del fondo. 1 m de desnivel en 100 km ≈ 1 m/s (corriente del Golfo).
- **Circulación termohalina** (cinta transportadora): el agua del Atlántico norte se enfría y gana sal, **se hunde y vuelve por el fondo**. A cm/s; el ciclo dura ~mil años.
- Las corrientes de frontera oeste (Golfo, Kuroshio, Agulhas) pueden superar 1,5 m/s.

### Perfiles de corriente para el diseño

- **Marea:** ley potencial de 1/7 desde el fondo.
- **Viento:** decrece **linealmente** desde la superficie hasta d₀ = 20 m (o el fondo si es menor); en superficie ≈ 1–3 % del viento horario a 10 m.
- **Rotura:** depende de la pendiente del fondo y de la altura de ola en rotura.
- Sin datos, son el punto de partida; con datos, se ajustan a medidas de **ADCP**.

### Por qué una corriente pequeña importa tanto

- F = ½·ρ·C·A·U² y el agua es ~800 veces más densa que el aire: **1 nudo de corriente ≈ 29 nudos de viento** (√(ρagua/ρaire) ≈ 29).
- La obra viva es grande: la corriente fija buena parte de la carga media sobre el fondeo.
- A baja velocidad, 1–2 nudos de corriente son una fracción grande de la velocidad propia (1 kn transversal a 4 kn: ≈ 14° de desvío).

### Oleaje contra corriente

- **ω = σ + k·U** (efecto Doppler).
- **Corriente en contra: la ola se acorta, crece y se peralta.**
- **Bloqueo:** si la corriente supera ~c₀/4, la ola no avanza y rompe; ocurre antes con olas cortas.
- Dónde: bocas de rías y barras con vaciante; corriente de Agulhas (olas anómalas).

### El Estrecho de Gibraltar (ampliación)

- El Mediterráneo **evapora más de lo que recibe** → más salino y denso.
- **Intercambio en dos capas:** ~0,8 Sv de agua atlántica (≈ 36,2) entra en superficie y la mediterránea (≈ 38,4) sale por el fondo.
- Las corrientes de marea superan el flujo medio y llegan a invertirlo.
- Sobre el umbral de Camarinal se generan **ondas internas** de más de 200 m (visibles con SAR).

## 4. El nivel del mar en el diseño

### ¿Sobre qué cero?

| Cero | Quién lo usa |
|---|---|
| **Cero hidrográfico (≈ LAT)** | Cartas náuticas (IHM): sondas y calados |
| Cero del puerto (REDMAR) | Mareógrafos y obras de cada puerto |
| NMMA (nivel medio en Alicante) | Cotas en tierra (IGN) |

En el Atlántico se separan varios metros. **Un nivel sin su cero no sirve.** HAT y LAT salen de la predicción de 18,6 años (solo astronómica); **HSWL y LSWL añaden la meteorológica**.

### La ventana de marea

Canal a −13,0 m, buque de 14,5 m de calado + squat + oleaje + resguardo = 16,2 m → marea mínima +3,2 m. Vivas: 4,4 h de ventana; muertas: 1,8 h; **muertas con 1030 hPa: no hay ventana**. **La marea fija la ventana; la meteorológica puede cerrarla**: se programa con la previsión de nivel total, no con el anuario.

### Niveles de diseño

- **Condiciones normales** (operación, fatiga): rango de un año normal (periodo de retorno 1 año); sin datos, entre LAT y HAT.
- **Condiciones extremas** (estados límite últimos): nivel máximo y mínimo con el periodo de retorno de diseño; sin datos, HAT + meteorológica positiva y LAT − negativa.
- **Ojo con sumar extremos:** la pleamar máxima y el temporal máximo casi nunca coinciden; sumarlos es seguro pero **sobredimensiona**. Mejor: serie de nivel total (marea + residuo) con análisis extremal, o probabilidad conjunta.
- Para cada nivel, el oleaje compatible.

### Subida del nivel del mar

- +11 cm entre 1993 y 2023; **se acelera** (2,1 → 4,5 mm/año).
- 2100: 0,4–0,8 m según escenario, con colas altas por los hielos polares.
- Local: sumar subsidencia (delta del Ebro) y variación regional.
- **En el proyecto:** sumar la subida esperada en la vida útil, indicando escenario y percentil.

### Cota de cubierta (air gap)

**Cota ≥ HSWL_T + ηc,T + resguardo.** La cresta **no es H/2**: con olas no lineales llega a 0,6–0,7 H. Considerar también el run-up y el nivel mínimo (accesos y calados).

## 5. Fuentes de datos de nivel y corriente

- **Mareógrafos:** flotador (clásico, en pozo), presión (corregir densidad y presión atmosférica), acústico, **radar (sin contacto, el más usado hoy)**. REDMAR (Puertos del Estado, desde 1992); PSMSL, GLOSS, UHSLC. **Miden respecto al muelle: si el terreno se hunde, parece que el mar sube → se corrige con GNSS.**
- **Altimetría por satélite** (desde 1992: TOPEX/Poseidon → Jason → Sentinel-6): nivel medio y **pendiente de la superficie → corrientes geostróficas**. Falla cerca de la costa (10–20 km), donde mandan los mareógrafos. **SWOT** (2022): franja ancha, se acerca más a la costa.
- **ADCP:** velocidad en toda la columna por efecto Doppler. **Medida de referencia para el diseño: campaña de al menos un año** (calibrar el modelo y separar la marea).
- **Boyas REDEXT**, **derivadores** (ancla a 15 m, siguen la corriente superficial), **Argo** (~4000 flotadores; derivan a 1000 m, bajan a 2000 y suben midiendo T y S cada 10 días).
- **Radar HF:** dispersión de Bragg + Doppler → **mapas horarios de corriente en el primer metro, hasta 100–200 km de la costa**.
- **Modelos:** **2D** (promediados en vertical) para marea y meteorológica con columna bien mezclada, baratos; **3D** con estratificación (afloramientos, estuarios, Estrecho) y para perfiles. Operativos: NIVMAR (Puertos del Estado), IBI (Copernicus). Para diseño, **reanálisis** validado sobre el que se hace el análisis extremal.

### Movimientos del mar por periodo (ampliación)

| Movimiento | Periodo | Lo genera | Lo restaura |
|---|---|---|---|
| Ondas capilares | < 0,1 s | Viento | Tensión superficial |
| Oleaje | 1–25 s | Viento | Gravedad |
| Infragravitatorias | 25 s – 5 min | Grupos de olas | Gravedad |
| Seiches, meteotsunamis | minutos – horas | Presión, viento, infragravitatorias | Gravedad |
| Tsunamis | 5 min – 1 h | Terremotos, deslizamientos | Gravedad |
| Ondas internas | minutos – horas | Marea sobre umbrales, viento | Gravedad reducida |
| Marea astronómica | 12–24 h | Luna y Sol | Gravedad, Coriolis |
| Marea meteorológica | horas – días | Viento y presión | Gravedad, Coriolis |
| Corrientes costeras | días – semanas | Viento | Coriolis, fricción |
| Corrientes oceánicas | meses – años | Viento, densidad | Coriolis, fricción |

## Ideas que caen fijo · Bloque 4

1. Dos abultamientos: atracción local menos la del centro; el Sol da 0,46 de la Luna porque va con 1/d³.
2. Día lunar 24 h 50 min; M2 = 12,42 h; la pleamar se retrasa ~50 min al día.
3. Vivas en sicigias (M2 + S2), muertas en cuadraturas (M2 − S2); ciclo de 14,8 días; las mayores, equinocciales.
4. Declinación → desigualdad diurna. Ciclo nodal 18,6 años → HAT y LAT.
5. Punto anfidrómico: amplitud nula de esa componente; la onda gira antihorario (HN).
6. F < 0,25 semidiurna; > 3 diurna. Micro < 2 m, meso 2–4, macro > 4.
7. Marea meteorológica = observado − astronómica; −1 cm/hPa; peligrosa con pleamar de vivas.
8. Sobreelevación por viento: mayor en plataformas anchas y someras. Ekman: 90° a la derecha (HN).
9. Seiche: periodo propio de la cuenca; abierta = doble que cerrada; en el nodo, corriente máxima.
10. Infragravitatorias: de los grupos de olas. Rissaga: Proudman + resonancia del puerto.
11. Espiral de Ekman: superficie 45°, columna 90°. Afloramiento gallego con viento del N en verano.
12. Geostrófica: a lo largo de las isolíneas, lado alto a la derecha (HN).
13. 1 kn de corriente ≈ 29 kn de viento. Corriente en contra: ola más corta, alta y peraltada.
14. Cero hidrográfico ≈ LAT. Un nivel sin su cero no sirve.
15. No sumar sin más pleamar máxima y temporal máximo: analizar el nivel total.
16. Cresta no lineal 0,6–0,7 H. Sumar la subida del mar de la vida útil.
17. Mareógrafo de radar el más usado; GNSS para la subsidencia. ADCP de un año para el diseño.
