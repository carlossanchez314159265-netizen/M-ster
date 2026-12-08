# Test de teoría · Bloques 3 y 4 · 97 preguntas

Solo teoría, sin cálculos: viento y variables atmosféricas (Bloque 3) y corrientes y nivel del mar (Bloque 4). Preguntas originales sacadas de las diapositivas del profesor, no de exámenes anteriores. Elige una opción y verás al momento si es correcta y por qué.

Versión autocorregible, con historial de fallos: [test_bloques_3_4_teoria.html](test_bloques_3_4_teoria.html).

| Tema | Preguntas |
|---|---|
| Viento · Física del viento (presión, Coriolis, rozamiento) | 9 |
| Viento · En la superficie del mar (perfil, estabilidad, turbulencia, promedios) | 16 |
| Viento · Clima, fuentes de datos y del dato al diseño | 22 |
| Nivel · Marea astronómica | 17 |
| Nivel · Marea meteorológica, seiches y ondas largas | 12 |
| Corrientes | 9 |
| Nivel del mar en el diseño y fuentes de datos | 12 |

---

## Viento · Física del viento (presión, Coriolis, rozamiento)

### 1. ¿Qué efecto tiene la fuerza de Coriolis sobre el aire en movimiento?

- **A.** Lo acelera hacia las bajas presiones, perpendicular a las isobaras
- **B.** Lo frena en el primer kilómetro, más sobre tierra que sobre el mar
- **C.** Es máxima en el ecuador y se anula en los polos
- **D.** Solo lo desvía (a la derecha en el HN); no lo acelera

<details><summary>Solución</summary>

**D.** Coriolis actúa perpendicular a la velocidad: cambia la dirección, no el módulo. Crece con la velocidad y con la latitud (f = 2Ω sen φ) y es nula en el ecuador.

</details>

### 2. Por encima de la capa límite (≳ 1 km) y con isobaras rectas, el viento es:

- **A.** Perpendicular a las isobaras, de las altas hacia las bajas presiones
- **B.** Geostrófico: paralelo a las isobaras, por equilibrio entre presión y Coriolis
- **C.** Ciclostrófico: solo equilibran el gradiente y la fuerza centrípeta
- **D.** De gradiente: cruza las isobaras hacia la baja presión por efecto del rozamiento

<details><summary>Solución</summary>

**B.** Lejos del suelo no hay rozamiento: solo presión y Coriolis. Con isobaras rectas se equilibran y el viento sopla paralelo a ellas (geostrófico); con isobaras curvas es viento de gradiente.

</details>

### 3. Regla de Buys-Ballot (hemisferio norte): con el viento en la espalda,

- **A.** las bajas presiones quedan a la derecha
- **B.** las bajas presiones quedan a la izquierda
- **C.** las altas presiones quedan delante, en la dirección del viento
- **D.** las bajas presiones quedan justo detrás del observador

<details><summary>Solución</summary>

**B.** En el HN el viento gira antihorario alrededor de las borrascas: de espaldas al viento, la baja queda a la izquierda (en el HS, a la derecha).

</details>

### 4. A igual gradiente de presión, ¿cómo es el viento de gradiente frente al geostrófico?

- **A.** Siempre mayor que el geostrófico, por la fuerza centrífuga
- **B.** Supergeostrófico en las borrascas y subgeostrófico en los anticiclones
- **C.** Igual al geostrófico en ambos casos, solo cambia el sentido de giro
- **D.** Subgeostrófico en las borrascas y supergeostrófico en los anticiclones

<details><summary>Solución</summary>

**D.** En la borrasca el gradiente (hacia dentro) aporta Coriolis y centrípeta: V < Vg. En el anticiclón Coriolis (hacia dentro) aporta el gradiente y la centrípeta: V > Vg.

</details>

### 5. Si a igual gradiente el anticiclón da más viento, ¿por qué en la realidad las borrascas tienen más viento?

- **A.** Porque el aire de los anticiclones es más denso y se mueve más despacio
- **B.** Porque en las borrascas la fuerza de Coriolis es mayor al estar más al norte
- **C.** En el anticiclón el gradiente admisible está acotado y se anula hacia el centro
- **D.** Porque en los anticiclones el rozamiento con la superficie es mucho mayor

<details><summary>Solución</summary>

**C.** En el anticiclón Coriolis tiene que equilibrar gradiente y centrípeta, lo que limita el gradiente a f·Vg ≤ f²R/4; con R → 0 en el centro, las isobaras se separan y el viento es flojo. Las borrascas pueden tener gradientes muy intensos.

</details>

### 6. Dentro de la capa límite (capa de Ekman), el viento cerca de la superficie respecto al geostrófico:

- **A.** Se acelera y gira hacia la alta presión, más sobre el mar que sobre tierra
- **B.** Mantiene la velocidad pero gira 90° hacia la baja presión
- **C.** Se frena y gira hacia la baja presión, más sobre tierra que sobre el mar
- **D.** Se frena pero sigue exactamente paralelo a las isobaras

<details><summary>Solución</summary>

**C.** Orientativamente, a 10 m: sobre el mar 0,7–0,8·Vg y giro de 10–20°; sobre tierra 0,4–0,6·Vg y giro de 30–45°, siempre hacia la baja.

</details>

### 7. ¿Cuándo es más gruesa la capa límite atmosférica?

- **A.** Con viento fuerte y con aire más frío que el mar
- **B.** Siempre igual: su espesor lo fija la latitud a través de f
- **C.** Con aire cálido sobre mar frío, porque la estratificación la estabiliza
- **D.** Con calma y cielo despejado, de noche

<details><summary>Solución</summary>

**A.** Crece con la mezcla mecánica (viento fuerte) y con la convección (aire frío sobre mar cálido); se reduce con aire cálido sobre mar frío (estable).

</details>

### 8. ¿Por qué importa la densidad del aire en las cargas de viento?

- **A.** Porque la carga es proporcional a ρ³, mucho más que a la velocidad
- **B.** No importa: en proyecto se desprecia y se trabaja solo con U²
- **C.** Porque el aire húmedo es más denso y aumenta la carga un 15 %
- **D.** Porque la carga va con ρ·U² y ρ cambia ~15 % entre invierno y verano

<details><summary>Solución</summary>

**D.** F ∝ ρ·U²; ρ = p/(Rd·T): ~1,34 kg/m³ a −10 °C y ~1,16 a 30 °C. El vapor de agua es más ligero: el aire húmedo es algo MENOS denso. En proyecto se usa 1,225 kg/m³.

</details>

### 9. ¿Qué valor de densidad del aire se usa como referencia en proyecto?

- **A.** ≈ 1,025 kg/m³, como la del agua de mar dividida por mil
- **B.** ≈ 1,225 kg/m³ (atmósfera estándar, 15 °C, 1013,25 hPa)
- **C.** ≈ 1,16 kg/m³, la del verano cálido a 30 °C
- **D.** ≈ 1,34 kg/m³, la del invierno frío, por seguridad

<details><summary>Solución</summary>

**B.** La norma usa el aire seco de la atmósfera estándar a 15 °C: ≈ 1,225 kg/m³.

</details>


---

## Viento · En la superficie del mar (perfil, estabilidad, turbulencia, promedios)

### 10. Un dato de viento solo tiene sentido si se indica:

- **A.** La altura de medida, el tiempo de promediado y la fuente
- **B.** La presión atmosférica y la temperatura del aire en el momento
- **C.** El tipo de anemómetro utilizado y su fabricante
- **D.** La velocidad máxima registrada y la dirección hacia donde sopla

<details><summary>Solución</summary>

**A.** El mismo temporal da 15,4 m/s (1 h a 10 m) o 20,0 m/s (1 min a 35 m): sin altura y promedio no se puede usar.

</details>

### 11. ¿Qué referencia de viento usa la OMM para la observación meteorológica?

- **A.** 10 m de altura y media de 10 min
- **B.** 10 m de altura y media de 30 s
- **C.** 10 m de altura y media de 1 h
- **D.** 10 m de altura y media de 1 min, la del Centro Nacional de Huracanes

<details><summary>Solución</summary>

**A.** OMM: 10 m y 10 min (racha de 3 s). ISO 19901-1/DNV offshore: 1 h. OCIMF (amarre): 30 s. NHC (huracanes): 1 min.

</details>

### 12. Para las cargas de viento sobre buques amarrados (OCIMF), el promedio de referencia es:

- **A.** La media de 10 min a 10 m
- **B.** La media horaria a 10 m
- **C.** La media de 30 s a 10 m
- **D.** La racha de 3 s a la altura del puente

<details><summary>Solución</summary>

**C.** OCIMF usa 30 s a 10 m; en amarre se suele usar esa media para el viento de cálculo.

</details>

### 13. El diseño de estructuras offshore según ISO 19901-1 y DNV-RP-C205 usa como viento de referencia:

- **A.** La media de 1 h a 10 m
- **B.** La media de 10 min a 10 m
- **C.** La media de 1 min a 35 m
- **D.** La racha de 3 s a 10 m

<details><summary>Solución</summary>

**A.** Offshore (ISO/DNV): 10 m y 1 h. El Eurocódigo (estructuras en tierra y portuarias) usa 10 min.

</details>

### 14. ¿Por qué crece el viento con la altura cerca del mar?

- **A.** La superficie frena el aire y la turbulencia sube ese frenado, cada vez menor
- **B.** Porque Coriolis es mayor cuanto más lejos está el aire de la superficie
- **C.** Porque el gradiente de presión aumenta con la altura en la capa superficial
- **D.** Porque la densidad del aire disminuye con la altura y el aire se acelera

<details><summary>Solución</summary>

**A.** Rugosidad + turbulencia: el déficit de velocidad disminuye al alejarse de la superficie; el viento crece hasta ~1 km según la rugosidad y la estabilidad.

</details>

### 15. En el perfil logarítmico U(z) = (u*/κ)·ln(z/z₀), ¿qué es z₀?

- **A.** El espesor de la capa de Ekman, entre 0,1 y 1 km
- **B.** La velocidad de fricción, ≈ 0,6 m/s con 15 m/s a 10 m
- **C.** La longitud de rugosidad: ≈ 0,1–1 mm sobre el mar y ≈ 3 cm en campo abierto
- **D.** La altura de referencia de 10 m a la que se normaliza el perfil de velocidades

<details><summary>Solución</summary>

**C.** z₀ es la longitud de rugosidad; u* es la velocidad de fricción y κ = 0,4 la constante de von Kármán.

</details>

### 16. La relación de Charnock z₀ = αCh·u*²/g expresa que sobre el mar:

- **A.** La rugosidad solo depende de la profundidad del agua
- **B.** La pone el oleaje y depende del propio viento: se resuelve iterando
- **C.** La rugosidad crece con la altura de medida del anemómetro
- **D.** La rugosidad es constante e igual a la de campo abierto

<details><summary>Solución</summary>

**B.** Más viento → más oleaje → más rugosidad. αCh ≈ 0,011–0,018, mayor con mar joven. Es la base física que usan los modelos meteorológicos y de oleaje.

</details>

### 17. Frente a la ley logarítmica + Charnock, la ley potencial U(z) = U₁₀·(z/10)^α:

- **A.** Solo es válida por encima de 1 km, en la atmósfera libre
- **B.** Es empírica y sin iteración; no distingue estado de mar ni estabilidad
- **C.** Tiene en cuenta la estabilidad atmosférica a través de α = z/L
- **D.** Tiene más base física y es la que usan los modelos meteorológicos y de oleaje

<details><summary>Solución</summary>

**B.** Atajo de ingeniería (α ≈ 0,12 en mar abierto, DNV), aceptable en los primeros 100 m. La diferencia con la logarítmica es de un 4 % en velocidad (8 % en carga).

</details>

### 18. Una atmósfera estable (z/L > 0) se da típicamente con:

- **A.** Aire cálido sobre mar frío; el viento crece rápido con la altura
- **B.** Aire frío sobre mar cálido; convección intensa, perfil uniforme y rachas fuertes
- **C.** Calma total; el perfil es uniforme con la altura
- **D.** Viento fuerte con cielo cubierto; perfil logarítmico puro

<details><summary>Solución</summary>

**A.** Estable: la burbuja que sube queda más fría que el entorno y vuelve a bajar; se amortigua la turbulencia, hay mucha cizalla (p. ej., primavera en el Cantábrico).

</details>

### 19. ¿Qué caso de estabilidad es el de diseño habitual y da el perfil logarítmico?

- **A.** Neutro: viento fuerte y cielo cubierto, domina la turbulencia mecánica
- **B.** Estable: aire cálido sobre mar frío en primavera
- **C.** Cualquiera, porque el perfil no depende de la estabilidad
- **D.** Inestable: aire frío sobre mar cálido tras el paso de un frente frío, con rachas

<details><summary>Solución</summary>

**A.** Con atmósfera neutra (z/L ≈ 0) el perfil es el logarítmico, el caso de diseño habitual.

</details>

### 20. En atmósfera inestable (aire frío sobre mar cálido), el perfil de viento es:

- **A.** Más uniforme con la altura y con rachas más fuertes
- **B.** Con mucha cizalla: el viento crece muy rápido con la altura
- **C.** Exactamente el logarítmico neutro
- **D.** Decreciente con la altura por encima de 10 m

<details><summary>Solución</summary>

**A.** La convección mezcla la columna: perfil más uniforme y rachas más intensas (z/L < 0).

</details>

### 21. La intensidad de turbulencia Iu = σu/U sobre el mar en temporal vale aproximadamente:

- **A.** 0,3–0,5; sobre tierra, aproximadamente la mitad
- **B.** 0,06–0,10; igual sobre tierra que sobre el mar
- **C.** Cerca de 1, porque las rachas duplican la media
- **D.** 0,06–0,10; sobre tierra, del orden del doble

<details><summary>Solución</summary>

**D.** El mar es menos rugoso: Iu ≈ 0,06–0,10 en temporal; sobre tierra, el doble.

</details>

### 22. ¿Por qué la energía del espectro de viento a periodos de ~30–300 s es importante para los buques?

- **A.** Determina el balance del buque en mar de viento
- **B.** Excita la vibración de la estructura del casco y de los equipos a alta frecuencia
- **C.** Excita los movimientos lentos de buques amarrados y con posicionamiento dinámico
- **D.** Genera el oleaje de mar de fondo que llega a la costa

<details><summary>Solución</summary>

**C.** El pico de Kaimal (T ≈ 44 s en el ejemplo) cae en la banda de movimientos lentos de un buque amarrado.

</details>

### 23. ¿Qué espectro de viento recomienda la normativa offshore (ISO 19901-1, DNV-RP-C205) para buques y flotantes?

- **A.** Davenport
- **B.** Kaimal
- **C.** Frøya/NPD
- **D.** von Kármán

<details><summary>Solución</summary>

**C.** Frøya/NPD (temporales en la costa noruega) recoge mucha energía en periodos de minutos. Kaimal se usa para aerogeneradores (IEC 61400-1); Davenport, en estructuras en tierra; von Kármán, en aeronáutica.

</details>

### 24. El espectro de Kaimal se caracteriza por:

- **A.** Proceder de medidas sobre el mar; es la alternativa offshore a Frøya
- **B.** Tener mucha energía en minutos; lo recomienda DNV para fondeos
- **C.** No depender de la altura de medida; se usa en edificios y estructuras en tierra
- **D.** Depender de la altura, con pico en f ≈ U/(4L); se usa en aerogeneradores

<details><summary>Solución</summary>

**D.** Kaimal (1972, Kansas, capa superficial sobre terreno llano) depende de la altura y se usa en la IEC 61400-1. Davenport no depende de la altura; Ochi-Shin es la alternativa offshore.

</details>

### 25. Ordena de mayor a menor la velocidad de un mismo temporal a 10 m según el tiempo de promediado:

- **A.** 1 h > 10 min > 1 min > racha 3 s
- **B.** 10 min > 1 h > 1 min > racha 3 s
- **C.** Todas iguales, el promedio solo afecta a la dirección
- **D.** Racha 3 s > 1 min > 10 min > 1 h

<details><summary>Solución</summary>

**D.** Cuanto más corto el promedio, más alto el valor (capta las rachas). Ejemplo: 19,8 / 17,9 / 16,5 / 15,4 m/s.

</details>


---

## Viento · Clima, fuentes de datos y del dato al diseño

### 26. ¿Qué diferencia hay entre tiempo y clima?

- **A.** Tiempo se refiere al viento y clima a la temperatura
- **B.** Tiempo: estadística de 30 años; clima: estado de la atmósfera en un momento
- **C.** Son sinónimos; solo cambia la escala espacial considerada
- **D.** Tiempo: el estado de hoy (operar); clima: estadística de años (diseñar)

<details><summary>Solución</summary>

**D.** El tiempo sirve para derrota meteorológica, ventanas y maniobras; el clima (medias, frecuencias y extremos) para viento de proyecto, regímenes y operabilidad anual.

</details>

### 27. En la circulación general, ¿en qué cinturón está la península ibérica?

- **A.** 0–5°: calmas ecuatoriales (doldrums)
- **B.** 5–30°: alisios del NE
- **C.** ≈ 30°: altas subtropicales y calmas de las latitudes de los caballos
- **D.** 30–60°: vientos del oeste y trayectoria de las borrascas

<details><summary>Solución</summary>

**D.** Tres células por hemisferio (Hadley, Ferrel, polar). La Península está en el cinturón de los oestes.

</details>

### 28. ¿Por qué de día sopla brisa de mar (virazón)?

- **A.** La tierra se calienta más que el mar y crea una baja relativa
- **B.** El mar se calienta más que la tierra y el aire sale hacia la costa
- **C.** Coriolis desvía el viento general hacia la costa durante el día
- **D.** El anticiclón de las Azores se desplaza hacia el continente cada mañana

<details><summary>Solución</summary>

**A.** El agua tiene más capacidad calorífica y mezcla el calor: la tierra se calienta (y enfría) más. De noche, brisa de tierra (terral), más débil. En el HN la brisa gira a la derecha a lo largo del día.

</details>

### 29. ¿Cómo se forma el levante del Estrecho?

- **A.** Frente frío de una borrasca que cruza el golfo de Vizcaya
- **B.** Anticiclón al NW y borrasca en el golfo de Génova, con el flujo canalizado por el valle del Ebro
- **C.** Anticiclón atlántico frente a una borrasca en el golfo de León
- **D.** Anticiclón sobre Europa y baja relativa en el golfo de Cádiz; el flujo se canaliza y acelera

<details><summary>Solución</summary>

**D.** Levante: frío y húmedo en la orilla este, cálido y seco en la oeste; ~165 días/año. Las otras opciones describen tramontana, cierzo/mestral y galerna.

</details>

### 30. La tramontana es un viento:

- **A.** Del NW, que baja por el valle del Ebro y sale al mar como mestral
- **B.** Del norte, seco, frío y violento, en el Ampurdán y el golfo de León
- **C.** Del W–NW, con salto brusco y caída de temperatura de hasta 12 °C en el Cantábrico
- **D.** Del este, húmedo, que se canaliza en el Estrecho de Gibraltar

<details><summary>Solución</summary>

**B.** Tramontana: anticiclón atlántico-cantábrico frente a borrasca en León/Génova, tras frentes fríos; más en invierno y equinoccios. El cierzo/mestral es el del Ebro; la galerna, la del Cantábrico.

</details>

### 31. ¿Qué caracteriza a la galerna del Cantábrico?

- **A.** Un viento del este que se canaliza entre dos costas y se acelera
- **B.** Una brisa de tierra nocturna especialmente intensa en verano
- **C.** Un viento del sur cálido y seco que sopla durante varios días seguidos tras el paso de un frente
- **D.** Un salto brusco del viento al NW, muy racheado, con caída de temperatura de hasta 12 °C

<details><summary>Solución</summary>

**D.** Antes, calma o sur cálido. La de 1878 ahogó a 322 pescadores; de ahí la cubierta corrida, los partes y el salvamento.

</details>

### 32. En Canarias, ¿cuándo es máximo el viento medio?

- **A.** Es constante todo el año
- **B.** En invierno, como en la costa gallega
- **C.** En verano, cuando se refuerza el alisio
- **D.** En otoño, con el paso de las borrascas atlánticas

<details><summary>Solución</summary>

**C.** Canarias va al revés que la Península: el alisio se refuerza en verano.

</details>

### 33. ¿Por qué la operabilidad de una campaña offshore se calcula mes a mes y no con la media anual?

- **A.** Porque los reanálisis solo dan datos mensuales
- **B.** Porque la norma OMM obliga a promediar el viento en meses
- **C.** Porque la media anual sobreestima siempre la operabilidad en verano
- **D.** Porque en el Atlántico Norte el invierno cambia mucho el viento

<details><summary>Solución</summary>

**D.** Ejemplo del bloque: límite de 12 m/s superado el 20 % del tiempo en invierno y el 2 % en verano. Además hace falta persistencia (ventanas seguidas).

</details>

### 34. ¿Qué son los escenarios SSP del IPCC (AR6)?

- **A.** Hipótesis coherentes de emisiones y socioeconomía, sin probabilidad asignada
- **B.** Predicciones con probabilidad asignada del clima futuro
- **C.** Forzamientos radiativos sin narrativa socioeconómica, iguales que los RCP del AR5
- **D.** Registros históricos del calentamiento desde 1850

<details><summary>Solución</summary>

**A.** No son predicciones. Los SSP añaden la narrativa socioeconómica a los RCP del AR5; el número significa lo mismo (RCP4.5 ≈ SSP2-4.5, RCP8.5 ≈ SSP5-8.5).

</details>

### 35. Según los modelos con RCP8.5, ¿qué pasa con el viento en la costa ibérica a final de siglo?

- **A.** No cambia nada, ni el medio ni los extremos
- **B.** El medio baja algo; en los extremos los modelos no se ponen de acuerdo
- **C.** El medio no cambia, pero los extremos bajan claramente
- **D.** El medio sube un 10 % y los extremos un 20 %

<details><summary>Solución</summary>

**B.** Para el diseño naval pesa más la subida del nivel del mar que el cambio del viento.

</details>

### 36. ¿Cuál es el principal inconveniente de los reanálisis como ERA5 para el viento?

- **A.** Miden en un solo punto, con series cortas y con huecos
- **B.** Suavizan: subestiman los vientos fuertes en el mar cerca de la superficie
- **C.** Solo dan dato cuando pasa el satélite y no llegan a la costa, como los escaterómetros
- **D.** Sobrestiman sistemáticamente los vientos flojos y las calmas

<details><summary>Solución</summary>

**B.** Los modelos dan series largas y continuas, pero los extremos se corrigen con medidas (boyas, lidar).

</details>

### 37. ¿Cómo mide el viento un escaterómetro (p. ej., ASCAT)?

- **A.** Mide el Doppler de un láser sobre las partículas en suspensión
- **B.** Mide con un anemómetro a unos 3 m sobre una boya a la deriva
- **C.** Mide la distancia satélite-mar con un radar para obtener la pendiente de la superficie
- **D.** Deduce el viento a 10 m de la rugosidad del mar con un radar de microondas

<details><summary>Solución</summary>

**D.** Más viento → mar más rugoso → más señal. Varias antenas dan la dirección. Celdas de 12,5 km; no hay serie continua en un punto ni llega bien a la costa.

</details>

### 38. ¿Qué limitación tiene la boya oceanográfica como medida de viento?

- **A.** No tiene series largas: la red REDEXT empezó hace pocos años y tiene muchos huecos
- **B.** Es la más cara y solo puede instalarse en aguas someras
- **C.** Solo mide la dirección del viento, no su velocidad
- **D.** Mide a unos 3 m y el movimiento y el abrigo de las olas falsean la medida

<details><summary>Solución</summary>

**D.** Es la medida más disponible, pero antes de compararla con un modelo hay que llevarla a 10 m y al mismo promedio.

</details>

### 39. ¿Qué convenio de dirección se usa para el viento y para las corrientes?

- **A.** Ambos se dan hacia dónde van
- **B.** Viento: de dónde viene. Corriente: hacia dónde va
- **C.** Viento: hacia dónde va. Corriente: de dónde viene
- **D.** Ambos se dan de dónde vienen

<details><summary>Solución</summary>

**B.** La rosa de vientos es de procedencia; las corrientes se dan hacia donde van.

</details>

### 40. ¿Para qué se usa el régimen medio (rosa y Weibull) del viento?

- **A.** Cargas de diseño, amarres y estabilidad
- **B.** Calcular las rachas de 3 s en un temporal
- **C.** Operabilidad, fatiga y recurso energético
- **D.** Obtener el viento de 50 años de periodo de retorno

<details><summary>Solución</summary>

**C.** Régimen medio: cómo es el viento normalmente. Régimen extremal (máximos anuales o POT): cargas de diseño, amarres, estabilidad.

</details>

### 41. En la distribución de Weibull del viento, un parámetro de forma k cercano a 2 en mar abierto indica:

- **A.** Que el viento es muy irregular y racheado; cuanto mayor es k, más dispersión hay
- **B.** Que la distribución se parece a la de Rayleigh; a mayor k, viento más regular
- **C.** Que la velocidad media es de unos 2 m/s
- **D.** Que hay dos direcciones dominantes en la rosa

<details><summary>Solución</summary>

**B.** c (escala) está cerca de la media; k (forma) mide la regularidad. k = 2 es la Rayleigh.

</details>

### 42. ¿Se puede usar el ajuste de Weibull del régimen medio para obtener extremos?

- **A.** No: ajusta el cuerpo de la distribución, no los temporales
- **B.** Sí, siempre que k sea mayor que 2
- **C.** Solo si se ajusta por máxima verosimilitud en vez de por momentos
- **D.** Sí, es el método recomendado por DNV para el viento de 50 años

<details><summary>Solución</summary>

**A.** Para extremos se usa el régimen extremal (Gumbel/GEV con máximos anuales o POT). La Weibull se comprueba en la cola y se ajusta por estación y sector para operabilidad.

</details>

### 43. ¿Por qué para evaluar el recurso eólico no basta con la velocidad media?

- **A.** Porque P ∝ U³ y la media del cubo no es el cubo de la media
- **B.** Porque la densidad del aire no influye en la potencia disponible
- **C.** Porque el límite de Betz depende de la desviación típica
- **D.** Porque la potencia es proporcional a U² y depende de la racha

<details><summary>Solución</summary>

**A.** Con c = 8 m/s y k = 2 salen 417 W/m², casi el doble que ½ρŪ³. Hace falta la distribución completa (Weibull).

</details>

### 44. El límite de Betz indica que un aerogenerador puede aprovechar como máximo:

- **A.** 16/27 ≈ 59 % de la potencia del viento
- **B.** La totalidad si las palas son suficientemente largas
- **C.** 8/9 ≈ 89 % de la potencia del viento
- **D.** 1/2 ≈ 50 % de la potencia del viento

<details><summary>Solución</summary>

**A.** Ningún aerogenerador aprovecha toda la potencia ½ρAU³; las turbinas actuales se quedan por debajo del 59 %.

</details>

### 45. Además del porcentaje de tiempo bajo el límite, una operación offshore necesita:

- **A.** Que el viento medio anual sea inferior al límite de la operación
- **B.** Persistencia: una ventana seguida de la duración de la operación
- **C.** Que el factor de forma de Weibull sea superior a 2
- **D.** Que la rosa de vientos tenga una sola dirección dominante

<details><summary>Solución</summary>

**B.** Un 80 % repartido en ratos de 2 h no sirve para un izado de 6 h.

</details>

### 46. ¿Es raro que un buque con 25 años de vida útil vea el «viento de 50 años»?

- **A.** Sí: la probabilidad es del 2 %, uno entre cincuenta
- **B.** No: la probabilidad es de un 40 % aproximadamente
- **C.** No: es seguro que lo verá, la probabilidad es del 100 %
- **D.** Sí: solo ocurre una vez cada 50 años, después de su vida útil

<details><summary>Solución</summary>

**B.** P = 1 − (1 − 1/T)^N = 1 − 0,98²⁵ ≈ 40 %.

</details>

### 47. La fuerza del viento F = ½·ρa·C·A·U² implica que, sobre el dato de viento de cálculo,

- **A.** cada norma fija altura y promedio, porque pequeños cambios en U pesan al cuadrado
- **B.** la densidad del aire se toma siempre igual a la del agua de mar
- **C.** la altura de medida es irrelevante porque C ya la tiene en cuenta
- **D.** basta con conocer la velocidad media anual en la zona de navegación del buque

<details><summary>Solución</summary>

**A.** Pasar de la media horaria a la racha de 3 s del mismo temporal supone un 65 % más de carga; de la boya a 3 m a 10 m, un 30 %.

</details>


---

## Nivel · Marea astronómica

### 48. ¿Qué es la marea astronómica?

- **A.** Oscilación libre y estacionaria del agua en una cuenca semicerrada a su periodo propio
- **B.** Subida lenta del nivel medio por la expansión térmica del océano
- **C.** Oscilación del nivel causada por la presión atmosférica y el viento
- **D.** Oscilación periódica y predecible del nivel causada por la atracción de la Luna y el Sol

<details><summary>Solución</summary>

**D.** Se distingue de la marea meteorológica (viento y presión). Es suma de armónicos de periodo conocido, por eso se predice con años de antelación.

</details>

### 49. ¿Por qué la Luna genera dos abultamientos mareales en lados opuestos de la Tierra?

- **A.** Porque el Sol atrae el agua en el lado opuesto al de la Luna
- **B.** La fuerza generadora es la atracción local menos la del centro de la Tierra
- **C.** Porque la fuerza centrífuga de la rotación diaria es máxima en los dos puntos
- **D.** Porque la atracción lunar es igual en todos los puntos de la Tierra

<details><summary>Solución</summary>

**B.** La aceleración de la traslación Tierra-Luna es igual en todos los puntos; la atracción lunar es 3,4 % mayor en el punto cercano y 3,2 % menor en el lejano. La diferencia forma los dos abultamientos.

</details>

### 50. ¿Por qué el Sol, con mucha más masa, genera solo 0,46 veces la marea lunar?

- **A.** Porque la fuerza generadora va con M/d³ y el Sol está mucho más lejos
- **B.** Porque la luz solar evapora parte del abultamiento mareal
- **C.** Porque la fuerza generadora va con 1/d y el Sol gira alrededor de la Tierra más despacio
- **D.** Porque el Sol solo actúa durante el día en cada punto

<details><summary>Solución</summary>

**A.** F ≈ 2GMa/d³: la dependencia con el cubo de la distancia pesa más que la masa.

</details>

### 51. ¿Por qué la pleamar llega cada día unos 50 min más tarde?

- **A.** Porque el Sol retrasa la marea lunar en las cuadraturas
- **B.** Porque la Luna avanza unos 12° al día en su órbita y el día lunar dura 24 h 50 min
- **C.** Porque la onda de marea viaja a √(gh), más despacio que el ecuador
- **D.** Porque la Tierra tarda exactamente 24 h 50 min en dar una vuelta completa sobre sí misma

<details><summary>Solución</summary>

**B.** Dos pleamares cada 24 h 50 min, separadas 12 h 25 min: es la componente M2 (12,42 h).

</details>

### 52. Las mareas vivas se producen:

- **A.** En sicigias (luna nueva y llena), con Sol y Luna alineados
- **B.** Cuando la declinación de la Luna es máxima
- **C.** Solo en el perigeo lunar, una vez cada 27,6 días, cuando la Luna está más cerca
- **D.** En cuadraturas (cuartos), con Sol y Luna a 90°

<details><summary>Solución</summary>

**A.** Vivas ≈ M2 + S2; muertas ≈ M2 − S2 (cuartos). Ciclo de 14,8 días. Las mayores: vivas equinocciales, y más si coinciden con el perigeo.

</details>

### 53. ¿Qué es el ciclo nodal de 18,6 años?

- **A.** El periodo de la componente armónica K1 de la marea diurna
- **B.** El periodo con que se repiten las mareas vivas equinocciales en perigeo
- **C.** El tiempo que tarda la onda de marea en dar la vuelta a un punto anfidrómico
- **D.** El giro de la línea de nodos lunar, que cambia la declinación máxima

<details><summary>Solución</summary>

**D.** La declinación máxima varía entre 18,3° y 28,6°; M2 cambia ±3,7 %, K1 ±11 % y O1 ±19 %. Por eso HAT y LAT salen de una predicción de 18,6 años.

</details>

### 54. La desigualdad diurna (dos pleamares del mismo día distintas) se debe a:

- **A.** El efecto del barómetro invertido
- **B.** La declinación de la Luna respecto al ecuador
- **C.** La alternancia de sicigias y cuadraturas a lo largo del mes sinódico
- **D.** La elipticidad de la órbita terrestre

<details><summary>Solución</summary>

**B.** Con la Luna fuera del plano del ecuador, los dos abultamientos que atraviesa un punto en un día son distintos.

</details>

### 55. ¿Por qué la marea real no sigue a la Luna como en la marea de equilibrio?

- **A.** Porque la densidad del agua cambia con la profundidad
- **B.** Porque el Sol frena la onda de marea en las cuadraturas
- **C.** Los continentes la cortan y la onda viaja a √(gh), más lenta que el ecuador
- **D.** Porque la fuerza generadora es demasiado pequeña frente a g

<details><summary>Solución</summary>

**C.** c ≈ 200 m/s en 4000 m frente a ≈ 460 m/s del ecuador. Con Coriolis, la onda gira alrededor de puntos anfidrómicos.

</details>

### 56. ¿Qué ocurre en un punto anfidrómico?

- **A.** La pleamar se produce a la misma hora todos los días
- **B.** La amplitud de esa componente es nula, aunque puede haber marea de otras
- **C.** No existe ninguna componente de marea
- **D.** La carrera de marea es máxima por la resonancia de la cuenca con la componente M2

<details><summary>Solución</summary>

**B.** La onda gira a su alrededor (antihorario en el HN). Las líneas cotidales salen de él y unen puntos con pleamar a la misma hora.

</details>

### 57. ¿Dónde se dan carreras de marea de más de 10 m?

- **A.** En el océano abierto, lejos de cualquier costa
- **B.** Lejos de los anfidrómicos, en plataformas anchas y bahías resonantes
- **C.** Junto a los puntos anfidrómicos, donde la amplitud es máxima
- **D.** En mares cerrados como el Mediterráneo, por resonancia de la cuenca

<details><summary>Solución</summary>

**B.** La batimetría y la forma de la costa fijan la amplitud local.

</details>

### 58. ¿Qué componente armónica corresponde a aguas someras?

- **A.** N2 (12,66 h)
- **B.** S2 (12,00 h)
- **C.** K1 (23,93 h)
- **D.** M4 (6,21 h)

<details><summary>Solución</summary>

**D.** M2 Luna semidiurna; S2 Sol semidiurna; N2 elipse lunar; K1 Luna y Sol diurna; O1 Luna diurna; M4 aguas someras.

</details>

### 59. ¿Cómo se obtienen las amplitudes y fases armónicas de un puerto?

- **A.** Calculándolas directamente con la ley de gravitación de Newton
- **B.** Ajustando un año de registro horario de un mareógrafo
- **C.** A partir de la altimetría por satélite de mar abierto
- **D.** Con una sola pleamar y bajamar medidas en vivas

<details><summary>Solución</summary>

**B.** Con Hi y gi de cada componente se predice la marea de cualquier fecha: así se hacen los anuarios.

</details>

### 60. Con el factor de forma F = (K1 + O1)/(M2 + S2), una marea es semidiurna si:

- **A.** F > 3
- **B.** 0,25 < F < 1,5
- **C.** F < 0,25
- **D.** 1,5 < F < 3

<details><summary>Solución</summary>

**C.** < 0,25 semidiurna; 0,25–1,5 mixta semidiurna; 1,5–3 mixta diurna; > 3 diurna. Las costas atlánticas y cantábricas españolas son semidiurnas.

</details>

### 61. ¿Cómo se clasifica la marea de Cádiz (carrera ≈ 3,99 m)?

- **A.** Mixta predominantemente diurna
- **B.** Macromareal (> 4 m)
- **C.** Micromareal (< 2 m)
- **D.** Mesomareal (2–4 m)

<details><summary>Solución</summary>

**D.** Santander, Bilbao y Vigo son macromareales; Cádiz, mesomareal por poco; Tarifa, Valencia y Barcelona, micromareales.

</details>

### 62. En el Mediterráneo español, la marea astronómica:

- **A.** Es diurna en toda la costa, con F > 3
- **B.** Es macromareal y la marea astronómica domina siempre sobre la meteorológica
- **C.** Es nula porque el Mediterráneo es un punto anfidrómico
- **D.** Tiene carreras de decímetros, comparables a la marea meteorológica

<details><summary>Solución</summary>

**D.** Semidiurna en Málaga, mixta en Barcelona (predominio semidiurno) y Valencia (predominio diurno); la meteorológica pesa tanto o más.

</details>

### 63. ¿Qué es el prisma de marea?

- **A.** La zona de la costa que queda al descubierto en bajamar de vivas
- **B.** El volumen que entra y sale de una ría o bahía en cada marea y pasa por su boca
- **C.** La forma de elipsoide alargado que adopta el océano en la marea de equilibrio
- **D.** El volumen de agua comprendido entre LAT y HAT en todo un puerto

<details><summary>Solución</summary>

**B.** Prisma ≈ área de la bahía × carrera. Cuanto más estrecha la boca, más rápida la corriente de marea.

</details>

### 64. ¿Dónde son más intensas las corrientes de marea en España?

- **A.** En el golfo de León, por la tramontana
- **B.** En el Mediterráneo, por su pequeña carrera de marea
- **C.** En el Estrecho de Gibraltar (umbral de Camarinal) y en las bocas atlánticas
- **D.** En la plataforma abierta del Cantábrico, lejos de las rías y de los estrechamientos

<details><summary>Solución</summary>

**C.** Hasta 3,4 m/s en Camarinal; 1,5 m/s en la boca de Santander. En plataforma abierta (BiMEP) ≈ 0,1–0,2 m/s y la domina el viento.

</details>


---

## Nivel · Marea meteorológica, seiches y ondas largas

### 65. ¿Cómo se define la marea meteorológica?

- **A.** Como la oscilación propia de un puerto o una dársena excitada por el viento
- **B.** Como el residuo: nivel observado menos la marea astronómica predicha
- **C.** Como la subida del nivel medio por el cambio climático
- **D.** Como la suma de la marea astronómica y el set-up del oleaje

<details><summary>Solución</summary>

**B.** La causan la presión (barómetro invertido) y el viento (arrastre y Ekman). Escala de horas a días.

</details>

### 66. Según el barómetro invertido, una subida de presión de 1 hPa produce:

- **A.** Una subida del nivel de aproximadamente 1 cm
- **B.** Una bajada del nivel de aproximadamente 1 cm
- **C.** Ningún cambio, solo afecta al viento
- **D.** Una bajada del nivel de aproximadamente 10 cm

<details><summary>Solución</summary>

**B.** Δη ≈ −Δp/(ρg) ≈ −1 cm/hPa. Ojo: un anticiclón de 1035 hPa baja el mar ~20 cm y resta calado.

</details>

### 67. ¿Cuándo deja de valer la respuesta estática del barómetro invertido?

- **A.** En aguas profundas, donde la presión no llega al fondo
- **B.** Cuando la perturbación avanza a una velocidad cercana a √(gh) y entra en resonancia
- **C.** Cuando la borrasca se mueve muy despacio frente a la velocidad de la onda larga
- **D.** Cuando la presión es superior a 1013 hPa

<details><summary>Solución</summary>

**B.** Es la resonancia de Proudman, origen de los meteotsunamis.

</details>

### 68. ¿Dónde produce más sobreelevación el viento que sopla hacia la costa?

- **A.** En plataformas anchas y someras (Mar del Norte)
- **B.** Igual en todas partes, solo depende de la velocidad del viento
- **C.** En plataformas estrechas y profundas (Cantábrico)
- **D.** En mar abierto, lejos de la costa

<details><summary>Solución</summary>

**A.** Δη ≈ τL/(ρgh): crece con la anchura L y baja con la profundidad h. Ejemplo: ~2 cm en el Cantábrico frente a ~0,9 m en el Mar del Norte.

</details>

### 69. En el hemisferio norte, con viento paralelo a la costa y la costa a la derecha del viento:

- **A.** El agua sigue exactamente la dirección del viento y el nivel no cambia
- **B.** El nivel baja por el efecto del barómetro invertido
- **C.** El transporte de Ekman aleja el agua de la costa y aflora agua profunda
- **D.** El transporte de Ekman lleva agua hacia la costa y el nivel sube

<details><summary>Solución</summary>

**D.** Ekman desplaza el agua 90° a la derecha del viento en el HN. Con la costa a la izquierda, el agua se aleja, el nivel baja y hay afloramiento.

</details>

### 70. ¿Qué hizo especialmente grave el temporal del Mar del Norte de 1953?

- **A.** Un tsunami generado por un deslizamiento submarino
- **B.** La coincidencia de la marea meteorológica con una pleamar de vivas
- **C.** La subida del nivel del mar por el cambio climático
- **D.** Una seiche en los puertos excitada por ondas infragravitatorias del mar de fondo

<details><summary>Solución</summary>

**B.** Más de 1800 muertos en los Países Bajos; origen del Plan Delta. Lo peligroso de la marea meteorológica es que coincida con pleamar de vivas.

</details>

### 71. ¿Qué es una seiche?

- **A.** Una onda progresiva de periodo largo generada por un terremoto en el fondo marino
- **B.** La sobreelevación del nivel causada por el viento hacia la costa
- **C.** Una corriente de retorno generada por la rotura del oleaje
- **D.** Una oscilación libre y estacionaria del agua en una cuenca cerrada o semicerrada

<details><summary>Solución</summary>

**D.** Su periodo es el propio de la cuenca (depende de su longitud y profundidad), no del forzamiento; si este tiene periodo cercano, entra en resonancia.

</details>

### 72. A igual longitud y profundidad, el periodo fundamental de una dársena abierta al mar respecto a una cerrada es:

- **A.** La mitad (L/√(gh) frente a 2L/√(gh))
- **B.** El mismo, porque solo depende de la profundidad
- **C.** Cuatro veces mayor (8L/√(gh) frente a 2L/√(gh))
- **D.** El doble (4L/√(gh) frente a 2L/√(gh))

<details><summary>Solución</summary>

**D.** Cerrada: Tn = 2L/(n√(gh)). Abierta: Tn = 4L/((2n − 1)√(gh)). En el ejemplo, 92 s frente a 184 s.

</details>

### 73. En el nodo de una seiche:

- **A.** El nivel oscila con la máxima amplitud y no hay ninguna corriente horizontal
- **B.** Tanto el nivel como la corriente son nulos
- **C.** El nivel no se mueve, pero la corriente horizontal es máxima
- **D.** Tanto el nivel como la corriente son máximos

<details><summary>Solución</summary>

**C.** Por eso un buque amarrado cerca de un nodo sufre grandes movimientos horizontales (avance y deriva).

</details>

### 74. ¿De dónde nacen las ondas infragravitatorias (25 s – 5 min)?

- **A.** De la tensión superficial que actúa sobre el rizado
- **B.** De la atracción gravitatoria de la Luna y el Sol
- **C.** De los terremotos y deslizamientos submarinos
- **D.** De los grupos de olas: una onda larga ligada que se libera al romper

<details><summary>Solución</summary>

**D.** Bajo las olas altas del grupo el nivel medio baja y bajo las bajas sube. Con 1–3 km de longitud, los diques no las frenan y hacen resonar dársenas.

</details>

### 75. ¿Qué dos resonancias explican la rissaga de Ciutadella (2006)?

- **A.** La de las ondas internas en la interfase y la del umbral de Camarinal en el Estrecho
- **B.** La de Proudman (salto de presión a √(gh)) y la del puerto largo y estrecho
- **C.** La de la marea astronómica y la del perigeo lunar
- **D.** La del transporte de Ekman y la del afloramiento

<details><summary>Solución</summary>

**B.** Un salto de presión de pocos hPa viaja con un frente; si avanza a √(gh) la onda crece, y al llegar a un puerto con periodo propio parecido (≈ 10 min) se amplifica otra vez: 4–5 m.

</details>

### 76. ¿Qué tiene de traicionero un meteotsunami como la rissaga?

- **A.** Solo afecta a puertos con carrera de marea superior a 4 m
- **B.** Solo ocurre con huracanes de categoría 5
- **C.** Puede producirse con cielo despejado y sin temporal
- **D.** Llega siempre con varias horas de aviso por el mareógrafo

<details><summary>Solución</summary>

**C.** La mar en calma no avisa: lo genera un salto de presión de pocos hPa.

</details>


---

## Corrientes

### 77. ¿Cuáles son las cuatro componentes de corriente que se suman para el diseño?

- **A.** Superficial, intermedia, de fondo y de plataforma, según la profundidad a la que actúan
- **B.** Geostrófica, termohalina, Ekman y Coriolis
- **C.** Marea, oleaje, seiche y meteotsunami
- **D.** Marea, viento, circulación general y rotura del oleaje

<details><summary>Solución</summary>

**D.** Cada una tiene su origen, su escala y su perfil vertical: se caracterizan por separado y se combinan.

</details>

### 78. En la espiral de Ekman (HN), la capa superficial se mueve:

- **A.** Unos 45° a la derecha del viento
- **B.** En la misma dirección del viento
- **C.** Unos 45° a la izquierda del viento
- **D.** 90° a la derecha del viento

<details><summary>Solución</summary>

**A.** Las capas inferiores van más lentas y más giradas; el transporte total de la columna (M = τ/(ρf)) es 90° a la derecha. La espiral se limita a unos 50–100 m.

</details>

### 79. ¿Por qué hay afloramiento en la costa gallega en primavera y verano?

- **A.** El viento del norte produce transporte de Ekman hacia el oeste
- **B.** La corriente del Golfo se acerca a la costa y la enfría
- **C.** El viento del sur acumula agua contra la costa y la hace subir
- **D.** La marea de vivas arrastra el agua profunda hacia las rías

<details><summary>Solución</summary>

**A.** El anticiclón de las Azores trae viento del N; el transporte va 90° a la derecha (W). Con viento del S (otoño-invierno) hay hundimiento.

</details>

### 80. En una corriente geostrófica del hemisferio norte, el agua circula:

- **A.** Siempre hacia el oeste, independientemente de la pendiente
- **B.** Del lado alto al lado bajo, perpendicular a las líneas de igual nivel
- **C.** A lo largo de las líneas de igual nivel, con el lado alto a su izquierda
- **D.** A lo largo de las líneas de igual nivel, con el lado alto a su derecha

<details><summary>Solución</summary>

**D.** La pendiente empuja del alto al bajo y Coriolis desvía a la derecha hasta equilibrarla (f·U = g·Δη/Δx), como el viento alrededor de un anticiclón.

</details>

### 81. ¿Qué es la circulación termohalina?

- **A.** El intercambio de agua causado por la marea en los estrechos
- **B.** La corriente de retorno perpendicular a la costa en la rompiente
- **C.** La debida a diferencias de densidad: agua fría y salada que se hunde
- **D.** La circulación superficial forzada por los alisios y los oestes

<details><summary>Solución</summary>

**C.** Es la «cinta transportadora oceánica»: va a cm/s y el ciclo dura unos mil años.

</details>

### 82. En los perfiles de corriente de diseño, la corriente de viento:

- **A.** Decrece linealmente desde la superficie hasta d0 = 20 m (o el fondo si es menor)
- **B.** Sigue una ley potencial de exponente 1/7 desde el fondo hasta la superficie libre
- **C.** Crece con la profundidad hasta alcanzar el fondo
- **D.** Es uniforme en toda la columna de agua

<details><summary>Solución</summary>

**A.** Uv(z) = Uv(0)(1 + z/d0) con Uv(0) = k·U1h,10 (k ≈ 0,01–0,03). La de marea sigue la ley de 1/7.

</details>

### 83. ¿Por qué una corriente de 1 nudo es tan importante como un viento mucho mayor?

- **A.** Porque el coeficiente de arrastre del agua es 29 veces mayor
- **B.** Porque la corriente actúa sobre la obra muerta, que tiene mucha más superficie expuesta
- **C.** Porque el agua es unas 800 veces más densa: 1 kn de corriente ≈ 29 kn de viento
- **D.** Porque la fuerza de la corriente va con U³ y la del viento con U²

<details><summary>Solución</summary>

**C.** A igual área y coeficiente, F ∝ ρU²: √(ρagua/ρaire) ≈ 29. Además la obra viva es grande.

</details>

### 84. Cuando el oleaje encuentra una corriente en contra:

- **A.** El periodo absoluto cambia, pero la longitud y la altura se mantienen
- **B.** La ola se refracta hacia la corriente, pero sin cambiar ni de altura ni de peralte
- **C.** La ola se alarga y disminuye su altura, como al pasar a aguas profundas
- **D.** La ola se acorta, crece y se peralta; si la corriente es suficiente, se bloquea y rompe

<details><summary>Solución</summary>

**D.** ω = σ + k·U (efecto Doppler). Bloqueo con corriente ≳ c₀/4: antes en olas cortas. Pasa en bocas de rías con vaciante y en Agulhas.

</details>

### 85. ¿Por qué hay intercambio en dos capas en el Estrecho de Gibraltar?

- **A.** Porque el levante acumula agua en el Mediterráneo y la hace salir por arriba
- **B.** Porque la marea del Atlántico es mayor y empuja el agua por el fondo
- **C.** El Mediterráneo evapora más de lo que recibe y su agua salina sale por el fondo
- **D.** Porque el Mediterráneo recibe más agua de los ríos de la que evapora

<details><summary>Solución</summary>

**C.** Entra agua atlántica en superficie (~36,2) y sale la mediterránea (~38,4) por el fondo, ~0,8 Sv. Sobre Camarinal se generan ondas internas de más de 200 m.

</details>


---

## Nivel del mar en el diseño y fuentes de datos

### 86. ¿Qué cero usan las cartas náuticas para sondas y calados?

- **A.** El nivel medio en Alicante (NMMA)
- **B.** El cero del puerto de la red REDMAR de Puertos del Estado
- **C.** El cero hidrográfico, aproximadamente la LAT
- **D.** El nivel medio del mar local (MSL)

<details><summary>Solución</summary>

**C.** Cero hidrográfico (≈ LAT): cartas (IHM). Cero del puerto: mareógrafos y obras. NMMA: cotas en tierra (IGN). En el Atlántico se separan varios metros.

</details>

### 87. ¿Qué distingue HAT/LAT de HSWL/LSWL?

- **A.** HAT y LAT son medidas; HSWL y LSWL son predicciones del anuario
- **B.** Son lo mismo con distinta nomenclatura según la norma
- **C.** HAT y LAT son solo marea astronómica (18,6 años); HSWL y LSWL añaden la meteorológica
- **D.** HAT y LAT incluyen el oleaje; HSWL y LSWL contienen solo la marea astronómica predicha

<details><summary>Solución</summary>

**C.** Sin datos: condiciones normales entre LAT y HAT; extremas, HAT + meteorológica positiva y LAT − negativa.

</details>

### 88. En el caso de la ventana de marea para entrar en puerto, ¿qué demuestra el anticiclón?

- **A.** Que la meteorológica puede cerrarla: hay que usar la previsión de nivel total
- **B.** Que con anticiclón la ventana se alarga porque baja el oleaje
- **C.** Que basta con el anuario de mareas para programar la entrada
- **D.** Que el anticiclón solo afecta en mareas vivas, nunca en muertas

<details><summary>Solución</summary>

**A.** Con muertas y 1030 hPa (−17 cm) no hay ventana. La marea fija la ventana; la meteorológica puede cerrarla.

</details>

### 89. Para el nivel extremo de diseño, ¿por qué no conviene sumar sin más la pleamar máxima y el temporal máximo?

- **A.** Porque queda del lado de la inseguridad y la norma lo prohíbe
- **B.** Porque casi nunca coinciden y se sobredimensiona mucho
- **C.** Porque la marea meteorológica siempre es negativa en pleamar
- **D.** Porque la pleamar máxima ya incluye la marea meteorológica

<details><summary>Solución</summary>

**B.** Sumar queda del lado de la seguridad pero puede sobredimensionar mucho. Mejor: serie de marea + residuo con análisis extremal, o probabilidad conjunta.

</details>

### 90. En la cota de cubierta (air gap), ¿qué no hay que olvidar sobre la cresta de la ola?

- **A.** Que es menor que H/2 porque el seno es más largo que la cresta
- **B.** Que es siempre exactamente H/2, como en teoría lineal
- **C.** Que no es H/2: con olas no lineales llega a 0,6–0,7 H
- **D.** Que no depende de la altura de ola sino solo del periodo

<details><summary>Solución</summary>

**C.** Cota ≥ HSWL_T + ηc,T + resguardo. La no linealidad hace las crestas más altas que los senos.

</details>

### 91. ¿Cómo se trata la subida del nivel del mar en un proyecto?

- **A.** Se sustituye por la marea meteorológica, que es mayor
- **B.** Se suma la subida esperada en la vida útil, con escenario y percentil
- **C.** Se incluye solo si la estructura tiene más de 100 años de vida
- **D.** Se ignora, porque es de milímetros al año

<details><summary>Solución</summary>

**B.** Se acelera (2,1 → 4,5 mm/año entre 1993 y 2023); 0,4–0,8 m a 2100 según escenario. Localmente hay que sumar la subsidencia (p. ej., delta del Ebro).

</details>

### 92. Un mareógrafo mide el nivel respecto al muelle. ¿Qué problema tiene?

- **A.** Solo funciona en mar abierto, lejos de la costa
- **B.** Si el terreno se hunde, parece que el mar sube; se corrige con GNSS
- **C.** No puede medir la marea meteorológica, solo la astronómica
- **D.** Se contamina con la señal de tierra en los últimos 10–20 km y no mide junto a la costa

<details><summary>Solución</summary>

**B.** El último problema es el de la altimetría por satélite cerca de la costa, donde mandan precisamente los mareógrafos.

</details>

### 93. ¿Qué tipo de mareógrafo es el más usado hoy?

- **A.** El acústico, que mide el tiempo de ida y vuelta en un tubo
- **B.** El de flotador en un pozo que filtra el oleaje
- **C.** El de presión con el sensor sumergido
- **D.** El de radar, sin contacto con el agua

<details><summary>Solución</summary>

**D.** El de presión necesita corregir densidad y presión atmosférica; el de flotador es el clásico.

</details>

### 94. ¿Qué aporta la altimetría por satélite además del nivel medio?

- **A.** La corriente en el primer metro cerca de la costa, cada hora y en celdas de pocos km
- **B.** La temperatura y salinidad hasta 2000 m de profundidad
- **C.** La pendiente de la superficie, de la que salen las corrientes geostróficas
- **D.** El perfil vertical de corriente en toda la columna de agua

<details><summary>Solución</summary>

**C.** Serie continua desde 1992 (TOPEX/Poseidon → Sentinel-6). SWOT (2022) mide una franja ancha y se acerca más a la costa.

</details>

### 95. ¿Cuál es la medida de referencia de la corriente para el diseño en un emplazamiento?

- **A.** Una campaña de ADCP de al menos un año
- **B.** Los flotadores Argo que bajan a 2000 m
- **C.** Los derivadores con ancla de arrastre a 15 m
- **D.** La altimetría por satélite de Copernicus

<details><summary>Solución</summary>

**A.** El ADCP mide por efecto Doppler en toda la columna; un año permite calibrar el modelo y separar la marea del resto.

</details>

### 96. ¿Qué da el radar de alta frecuencia (HF) costero?

- **A.** Mapas horarios de corriente en el primer metro hasta 100–200 km de la costa
- **B.** El nivel medio del mar con precisión de milímetros
- **C.** El perfil de corriente en toda la columna de agua en un punto fijo, por efecto Doppler
- **D.** El viento a 10 m a partir de la rugosidad del mar

<details><summary>Solución</summary>

**A.** Las ondas de radio rebotan en olas de media longitud de onda (dispersión de Bragg) y el Doppler da la corriente.

</details>

### 97. ¿Cuándo hace falta un modelo 3D de corrientes en lugar de uno 2D?

- **A.** Siempre que se quiera simular la marea meteorológica en la costa durante un temporal
- **B.** Con estratificación (afloramientos, estuarios, el Estrecho) y para perfiles de corriente
- **C.** Para simular varias décadas con poco coste de cálculo
- **D.** Cuando la columna de agua está bien mezclada en la plataforma

<details><summary>Solución</summary>

**B.** Los 2D (promediados en vertical) bastan para marea y meteorológica con columna bien mezclada y son baratos.

</details>
