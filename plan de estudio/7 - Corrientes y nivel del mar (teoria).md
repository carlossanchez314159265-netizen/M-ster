# Sesión 7 · Corrientes y nivel del mar en el diseño (teoría) · 1,25 h

[← Sesión 6](<6 - Propagacion II - difraccion.md>) · [Volver al plan](README.md) · Siguiente: [Sesión 8 · Simulacro →](<8 - Simulacro de examen.md>)

Si el lunes vas justo por el examen de IINT, haz al menos las preguntas 1 a 12 y deja el test rápido.

**Objetivo de cierre:** las 14 preguntas escritas a mano y corregidas, con tus ✗ apuntadas.

## Pasos

1. **Repaso de la sesión 4 (10 min).** Vuelve a escribir solo las preguntas de mareas que marcaste con ✗. [Ir a la sesión 4](<4 - Mareas y marea meteorologica (teoria).md#preguntas>).
2. **Lectura (20 min).** En el [resumen](<../parcial 2/Resumen teoria Bloques 3 y 4.md#3-corrientes>), Bloque 4, secciones 3, 4 y 5. Con las [diapositivas del Bloque 4](<../05-corrientes-y-nivel-del-mar/Oceanografia - Bloque 4 - Corrientes y nivel del mar.pdf>) al lado, mira las págs. 30–36 del PDF (corrientes) y 38–42 (nivel en el diseño).
3. **Preguntas 1 a 7 (25 min).** Corrientes. [Ir a las preguntas](#preguntas).
4. **Preguntas 8 a 12 (20 min).** Nivel del mar en el diseño.
5. **Preguntas 13 y 14 (opcional, 10 min).** Fuentes de datos (lo primero que se quita si vas justo).
6. **Test rápido (opcional, 5 min).** En el [test de teoría](<../parcial 2/test_bloques_3_4_teoria.html>), filtra «Corrientes» y «Nivel en diseño y datos» y haz 10 preguntas.

## Preguntas

**1. ¿Qué tipos de corriente se suman en un punto y qué orden de magnitud tiene cada una?**

<details><summary>Respuesta modelo</summary>

**Marea** (0,1–2 m/s, domina en rías y estrechos), **viento** (cm/s a decenas de cm/s), **circulación general** (geostrófica y termohalina, cm/s; hasta 2 m/s en la corriente del Golfo) y **rotura** (solo en la rompiente, hasta ~1 m/s). **La corriente se da hacia donde va.**

</details>

**2. Explica la espiral de Ekman y el transporte de Ekman.**

<details><summary>Respuesta modelo</summary>

El viento arrastra la capa superficial, que Coriolis desvía **~45° a la derecha** (HN). Cada capa inferior va **más lenta y más girada**: una espiral de unos 50–100 m. **El transporte neto va 90° a la derecha del viento**: M = τ/(ρf).

</details>

**3. ¿Por qué hay afloramiento en la costa gallega en verano?**

<details><summary>Respuesta modelo</summary>

En verano el **anticiclón de las Azores** da **viento del norte** en la costa oeste. El transporte de Ekman va **90° a la derecha, mar adentro**: el agua superficial se aleja y **sube agua profunda, fría y con nutrientes**. En invierno, con viento del sur, hay hundimiento.

</details>

**4. ¿Qué es una corriente geostrófica y qué es la circulación termohalina?**

<details><summary>Respuesta modelo</summary>

**Geostrófica**: la **pendiente de la superficie del mar se equilibra con Coriolis** y el agua corre **a lo largo de las líneas de igual nivel, con el lado alto a la derecha** (HN). **Termohalina**: el agua fría y salada del Atlántico norte **se hunde y vuelve por el fondo**; muy lenta (cm/s, ~1000 años).

</details>

**5. ¿Qué perfiles de corriente se usan en el diseño cuando no hay medidas?**

<details><summary>Respuesta modelo</summary>

**Marea**: ley potencial de **1/7 desde el fondo**. **Viento**: decrece **linealmente desde la superficie hasta 20 m**, con **1–3 % del viento a 10 m** en superficie. **Rotura**: según la pendiente y la ola en rotura. Con datos, se ajustan con **ADCP**.

</details>

**6. ¿Por qué una corriente de 1 nudo importa tanto en un buque o un fondeo?**

<details><summary>Respuesta modelo</summary>

La fuerza va con **ρ·U²** y el agua es **~800 veces más densa que el aire**: **1 nudo de corriente empuja como ~29 nudos de viento**. Además, a poca velocidad 1 nudo es mucho para el buque: **1 nudo transversal a 4 nudos lo desvía ~14°**.

</details>

**7. ¿Qué le pasa al oleaje cuando encuentra una corriente en contra?**

<details><summary>Respuesta modelo</summary>

Por **efecto Doppler** la ola **se acorta, crece y se peralta**. Si la corriente supera **~c₀/4 hay bloqueo**: la ola no avanza y rompe. Pasa en **bocas de rías con la vaciante** y en corrientes fuertes como la de Agulhas (olas anómalas).

</details>

**8. ¿Por qué «un nivel sin su cero no sirve»? Explica los ceros y los niveles HAT, LAT, HSWL y LSWL.**

<details><summary>Respuesta modelo</summary>

Porque **hay varios ceros, separados metros**: **cero hidrográfico ≈ LAT** (cartas y calados), **cero del puerto** y **NMMA de Alicante** (tierra). **HAT y LAT**: pleamar y bajamar astronómicas extremas en **18,6 años**. **HSWL y LSWL** añaden la **marea meteorológica**.

</details>

**9. ¿Cómo se calcula la ventana de marea para que entre un buque y por qué la meteorológica puede cerrarla?**

<details><summary>Respuesta modelo</summary>

**Calado + squat + movimiento por oleaje + resguardo − sonda = marea mínima**; la ventana es el tiempo con el nivel por encima de ella. **Un anticiclón baja el mar ~1 cm/hPa** y puede cerrar una ventana de muertas: se programa con la **previsión de nivel total**, no con el anuario.

</details>

**10. ¿Qué niveles se usan para diseñar y por qué no conviene sumar sin más los extremos?**

<details><summary>Respuesta modelo</summary>

**Normales** (operación, fatiga): entre LAT y HAT. **Extremas** (ELU): HAT + meteorológica positiva y LAT − negativa, o el nivel del periodo de retorno. **Pleamar máxima y temporal máximo casi nunca coinciden**: sumarlos **sobredimensiona**; mejor un **análisis extremal del nivel total**.

</details>

**11. ¿Cómo entra la subida del nivel del mar en un proyecto?**

<details><summary>Respuesta modelo</summary>

El mar sube **~4,5 mm/año y se acelera** (2,1 en los noventa); para 2100, **0,4–0,8 m** según el escenario. Se **suma la subida esperada en la vida útil**, indicando **escenario y percentil**, más los **efectos locales** como la subsidencia (delta del Ebro).

</details>

**12. ¿Cómo se fija la cota de cubierta (air gap) de una plataforma?**

<details><summary>Respuesta modelo</summary>

**Cota ≥ HSWL + cresta de la ola + resguardo**, todo del periodo de retorno. **La cresta no es H/2**: con olas no lineales llega a **0,6–0,7·H**, así que usar H/2 es inseguro. También se revisan el run-up en las columnas y el nivel mínimo.

</details>

**13. ¿Cómo se mide el nivel del mar? Compara mareógrafos y altimetría.**

<details><summary>Respuesta modelo</summary>

**Mareógrafos** (hoy de **radar**; red REDMAR): mucha precisión en la costa, pero **respecto al muelle**: se corrigen con **GNSS** si el terreno se hunde. **Altimetría** (desde 1992): todo el océano y su pendiente (**corrientes geostróficas**), pero **falla cerca de la costa**.

</details>

**14. ¿Cómo se miden las corrientes y qué se usa para el diseño?**

<details><summary>Respuesta modelo</summary>

**ADCP**: perfil completo por efecto Doppler; **campaña de al menos un año** para calibrar el modelo. **Radar HF**: mapas superficiales hasta 100–200 km de la costa. También derivadores y Argo. Para diseñar: **modelo 2D o 3D (con estratificación) o reanálisis validado**, con análisis extremal.

</details>

---

[← Sesión 6](<6 - Propagacion II - difraccion.md>) · [Volver al plan](README.md) · Siguiente: [Sesión 8 · Simulacro →](<8 - Simulacro de examen.md>)
