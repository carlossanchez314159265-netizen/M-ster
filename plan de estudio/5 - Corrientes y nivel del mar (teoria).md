# Sesión 5 · Corrientes y nivel del mar en el diseño (teoría) · 1,5 h

[← Sesión 4](<4 - Problemas cortos de viento, corrientes y nivel.md>) · [Volver al plan](README.md) · Siguiente: [Sesión 6 · Simulacro →](<6 - Simulacro de examen.md>)

Si el lunes vas justo por el examen de IINT, haz al menos las preguntas 1 a 12 y deja el test rápido.

**Objetivo de cierre:** las 14 preguntas escritas a mano y corregidas, con tus ✗ apuntadas.

## Pasos

1. **Repaso de la sesión 3 (10 min).** Vuelve a escribir solo las preguntas de mareas que marcaste con ✗. [Ir a la sesión 3](<3 - Mareas y marea meteorologica (teoria).md#preguntas>).
2. **Lectura (20 min).** En el [resumen](<../parcial 2/Resumen teoria Bloques 3 y 4.md#3-corrientes>), Bloque 4, secciones 3, 4 y 5. Con las [diapositivas del Bloque 4](<../05-corrientes-y-nivel-del-mar/Oceanografia - Bloque 4 - Corrientes y nivel del mar.pdf>) al lado, mira las págs. 30–36 del PDF (corrientes) y 38–42 (nivel en el diseño).
3. **Preguntas 1 a 7 (25 min).** Corrientes. [Ir a las preguntas](#preguntas).
4. **Preguntas 8 a 12 (20 min).** Nivel del mar en el diseño.
5. **Preguntas 13 y 14 (10 min).** Fuentes de datos (lo primero que se quita si vas justo).
6. **Test rápido (5 min).** En el [test de teoría](<../parcial 2/test_bloques_3_4_teoria.html>), filtra «Corrientes» y «Nivel en diseño y datos» y haz 10 preguntas.

## Preguntas

**1. ¿Qué tipos de corriente se suman en un punto y qué orden de magnitud tiene cada una?**

<details><summary>Respuesta modelo</summary>

**Marea** (periódica, 12,4 h; 0,1–2 m/s, más en estrechos; domina en rías y estuarios). **Viento** (arrastre en temporal, girado por Coriolis; cm/s a decenas de cm/s). **Circulación general** (geostrófica y termohalina; cm/s, hasta ~2 m/s en la corriente del Golfo). **Rotura del oleaje** (longitudinal y de retorno, solo en la rompiente; hasta ~1 m/s). Se caracterizan por separado y se combinan para el diseño. **La corriente se da hacia donde va** (el viento, de dónde viene).

</details>

**2. Explica la espiral de Ekman y el transporte de Ekman.**

<details><summary>Respuesta modelo</summary>

El viento arrastra la **capa superficial**, que Coriolis desvía **~45° a la derecha** (HN). Cada capa inferior la mueve el rozamiento de la de encima: **más lenta y más girada**, formando una espiral limitada a unos 50–100 m. Sumando toda la columna, **el transporte neto va 90° a la derecha del viento**, M = τ/(ρ·f): es la única dirección en la que Coriolis equilibra el empuje del viento.

</details>

**3. ¿Por qué hay afloramiento en la costa gallega en verano?**

<details><summary>Respuesta modelo</summary>

En primavera-verano el **anticiclón de las Azores** trae **viento del norte** a lo largo de la costa occidental. El transporte de Ekman va 90° a su derecha, **hacia el oeste**, mar adentro; el agua superficial se aleja y **sube agua profunda, fría y rica en nutrientes**. En otoño-invierno, con viento del sur, ocurre lo contrario (**hundimiento**). Importa para tomas de refrigeración, acuicultura y nieblas.

</details>

**4. ¿Qué es una corriente geostrófica y qué es la circulación termohalina?**

<details><summary>Respuesta modelo</summary>

**Geostrófica:** la **pendiente de la superficie del mar se equilibra con Coriolis** (f·U = g·Δη/Δx). La pendiente empuja del lado alto al bajo, Coriolis desvía a la derecha, y al final **el agua corre a lo largo de las líneas de igual nivel, con el lado alto a su derecha** (HN). Domina lejos de costa y fondo; 1 m en 100 km ≈ 1 m/s. **Termohalina:** el agua del Atlántico norte se enfría y gana sal, **se hunde y vuelve por el fondo**; va a cm/s y el ciclo dura ~mil años.

</details>

**5. ¿Qué perfiles de corriente se usan en el diseño cuando no hay medidas?**

<details><summary>Respuesta modelo</summary>

**Marea:** ley potencial de **1/7 desde el fondo**. **Viento:** decrece **linealmente desde la superficie hasta d₀ = 20 m** (o el fondo si es menor), con un valor en superficie de **1–3 % del viento horario a 10 m**. **Rotura:** depende de la pendiente del fondo y de la altura de ola en rotura. Son el punto de partida; con datos se ajustan a **medidas de ADCP**.

</details>

**6. ¿Por qué una corriente de 1 nudo importa tanto en un buque o un fondeo?**

<details><summary>Respuesta modelo</summary>

La fuerza va con **½·ρ·C·A·U²** y **el agua es ~800 veces más densa que el aire**: **1 nudo de corriente hace la misma fuerza que ~29 nudos de viento** (√(ρagua/ρaire) ≈ 29). La obra viva es grande, así que la corriente fija buena parte de la carga media sobre el fondeo. Y a baja velocidad 1–2 nudos son una fracción grande de la velocidad del buque: 1 nudo transversal a 4 nudos desvía ~14°.

</details>

**7. ¿Qué le pasa al oleaje cuando encuentra una corriente en contra?**

<details><summary>Respuesta modelo</summary>

Por **efecto Doppler** (ω = σ + k·U), con corriente en contra **la ola se acorta, crece y se peralta**. Si la corriente supera **~c₀/4 hay bloqueo**: la ola no avanza y rompe, antes cuanto más corta es. Pasa en bocas de rías y barras con la vaciante y en corrientes intensas como la de Agulhas (olas anómalas).

</details>

**8. ¿Por qué «un nivel sin su cero no sirve»? Explica los ceros y los niveles HAT, LAT, HSWL y LSWL.**

<details><summary>Respuesta modelo</summary>

Porque hay varios ceros, que en el Atlántico se separan metros: el **cero hidrográfico (≈ LAT)** de las cartas náuticas, para sondas y calados; el **cero del puerto** de cada mareógrafo y obra; y el **NMMA (Alicante)** para cotas en tierra. **HAT y LAT** son la pleamar y bajamar astronómicas máxima y mínima, de la **predicción de 18,6 años**; **HSWL y LSWL añaden la marea meteorológica**.

</details>

**9. ¿Cómo se calcula la ventana de marea para que entre un buque y por qué la meteorológica puede cerrarla?**

<details><summary>Respuesta modelo</summary>

Se suma lo que necesita el buque (**calado + squat + movimiento por oleaje + resguardo**) y se compara con la sonda del canal: la diferencia es la **marea mínima**, y la ventana es el tiempo con el nivel por encima. En vivas la ventana es más larga que en muertas. **Un anticiclón baja el mar** (~1 cm/hPa) y puede cerrar la ventana de muertas, así que se programa con la **previsión de nivel total**, no con el anuario.

</details>

**10. ¿Qué niveles se usan para diseñar y por qué no conviene sumar sin más los extremos?**

<details><summary>Respuesta modelo</summary>

**Condiciones normales** (operación, fatiga): el rango de un año normal; sin datos, entre LAT y HAT. **Condiciones extremas** (estados límite últimos): niveles máximo y mínimo del periodo de retorno de diseño; sin datos, HAT + meteorológica positiva y LAT − negativa. **La pleamar máxima y el temporal máximo casi nunca coinciden**: sumarlos es seguro pero **sobredimensiona**. Mejor un análisis extremal de la **serie de nivel total** o la probabilidad conjunta, y para cada nivel el oleaje compatible.

</details>

**11. ¿Cómo entra la subida del nivel del mar en un proyecto?**

<details><summary>Respuesta modelo</summary>

El mar ha subido **~11 cm entre 1993 y 2023 y se acelera** (de 2,1 a 4,5 mm/año); para 2100 se esperan **0,4–0,8 m** según el escenario. En el proyecto se **suma la subida esperada durante la vida útil**, indicando **escenario y percentil**, y además la **variación local**: subsidencia (delta del Ebro) y diferencias regionales. Para el diseño naval pesa más que el cambio en el viento.

</details>

**12. ¿Cómo se fija la cota de cubierta (air gap) de una plataforma?**

<details><summary>Respuesta modelo</summary>

**Cota ≥ HSWL_T + ηc,T + resguardo**: el nivel de agua extremo del periodo de retorno, más la cresta de la ola de ese periodo, más un margen. **La cresta no es H/2**: con olas no lineales llega a **0,6–0,7·H**, así que tomar H/2 queda del lado inseguro. También hay que mirar el run-up sobre las columnas y el **nivel mínimo** (accesos y calados).

</details>

**13. ¿Cómo se mide el nivel del mar? Compara mareógrafos y altimetría.**

<details><summary>Respuesta modelo</summary>

**Mareógrafos** (flotador, presión, acústico y **radar, el más usado hoy**; red REDMAR): miden en la costa con mucha resolución, pero **respecto al muelle**: si el terreno se hunde parece que sube el mar, y **se corrige con GNSS**. **Altimetría por satélite** (desde 1992, TOPEX → Jason → Sentinel-6): nivel en todo el océano y su **pendiente, de la que salen las corrientes geostróficas**, pero **falla a 10–20 km de la costa**. SWOT (2022) se acerca más.

</details>

**14. ¿Cómo se miden las corrientes y qué se usa para el diseño?**

<details><summary>Respuesta modelo</summary>

**ADCP:** perfil de velocidad en toda la columna por efecto Doppler; **la referencia para el diseño es una campaña de al menos un año**, para calibrar el modelo y separar la marea. **Radar HF:** mapas horarios de la corriente en el primer metro hasta 100–200 km de la costa. También **derivadores** y **Argo** (perfiles de T y S). Los **modelos 2D** sirven para marea y meteorológica con la columna mezclada; los **3D**, con estratificación. Para diseñar se usa un **reanálisis validado** con análisis extremal.

</details>

---

[← Sesión 4](<4 - Problemas cortos de viento, corrientes y nivel.md>) · [Volver al plan](README.md) · Siguiente: [Sesión 6 · Simulacro →](<6 - Simulacro de examen.md>)
