# Sesión 1 · Viento (teoría) · 1,5 h

[← Volver al plan](README.md) · Siguiente: [Sesión 2 · Propagación I →](<2 - Propagacion I - refraccion.md>)

**Objetivo de cierre:** las 14 preguntas escritas a mano y corregidas, con tus ✗ apuntadas.

## Pasos

1. **Lectura (25 min).** Lee el Bloque 3 del [resumen](<../parcial 2/Resumen teoria Bloques 3 y 4.md#bloque-3--viento-y-variables-atmosféricas>), secciones 1 a 5. Con las [diapositivas del Bloque 3](<../04-viento/Oceanografia - Bloque 3 - Viento y variables atmosfericas.pdf>) al lado, mira estas figuras: págs. 10–13 del PDF (fuerzas, geostrófico, borrasca y anticiclón, capa límite), 17–20 (perfil y estabilidad), 24 (promedios) y 43–51 (del dato al diseño).
2. **Preguntas 1 a 7 (35 min).** Física del viento y viento en superficie. [Ir a las preguntas](#preguntas).
3. **Preguntas 8 a 14 (30 min).** Clima, datos y diseño.
4. **Test rápido (opcional, 10 min).** Abre el [test de teoría](<../parcial 2/test_bloques_3_4_teoria.html>), filtra los temas de viento y haz 15 preguntas.

## Preguntas

Escribe cada una en 3 a 5 líneas antes de desplegar la respuesta.

**1. ¿Qué fuerzas mueven el aire y qué papel tiene cada una?**

<details><summary>Respuesta modelo</summary>

**Gradiente de presión**: empuja de altas a bajas, perpendicular a las isobaras. **Coriolis**: no acelera, **solo desvía** (derecha en el HN), crece con la velocidad y la latitud y es nula en el ecuador. **Rozamiento**: frena el aire cerca del suelo, menos sobre el mar.

</details>

**2. ¿Qué es el viento geostrófico, dónde se da y cómo sopla respecto a las isobaras?**

<details><summary>Respuesta modelo</summary>

Viento por encima de la capa límite (**≳ 1 km**), sin rozamiento, donde **el gradiente de presión se equilibra con Coriolis**. Sopla **paralelo a las isobaras**, más fuerte cuanto más juntas. **Buys-Ballot (HN):** de espaldas al viento, las bajas quedan a la izquierda.

</details>

**3. A igual gradiente, ¿por qué el viento es más flojo en una borrasca que en un anticiclón? ¿Por qué entonces las borrascas tienen más viento?**

<details><summary>Respuesta modelo</summary>

En la borrasca la centrípeta se resta y el viento es **subgeostrófico**; en el anticiclón se suma a Coriolis y es **supergeostrófico**. Pero **en el anticiclón el gradiente está limitado** (isobaras separadas), y en la borrasca puede ser muy fuerte: por eso las borrascas tienen más viento.

</details>

**4. ¿Cómo cambia el viento en la capa límite respecto al geostrófico?**

<details><summary>Respuesta modelo</summary>

El rozamiento **frena el viento y lo gira hacia la baja**, cruzando las isobaras. **Sobre el mar: 0,7–0,8·Vg y 10–20°**; sobre tierra, 0,4–0,6·Vg y 30–45°, por la mayor rugosidad. La capa límite mide 0,1–1 km.

</details>

**5. ¿Por qué un dato de viento no sirve si no se dice su altura, su promedio y su fuente? Pon ejemplos de referencias.**

<details><summary>Respuesta modelo</summary>

El viento **crece con la altura** y **cuanto más corto el promedio, mayor el valor** (la racha de 3 s es ~30 % mayor que la media horaria; la carga va con U²). Referencias: **OMM 10 m y 10 min; ISO/DNV 10 m y 1 h; OCIMF 30 s**. Hay que llevar todo a la misma altura y promedio.

</details>

**6. Explica el perfil logarítmico de viento y cómo se trata la rugosidad sobre el mar.**

<details><summary>Respuesta modelo</summary>

**U(z) = (u*/κ)·ln(z/z₀)**, con u* la velocidad de fricción, κ = 0,4 y z₀ la rugosidad. Sobre el mar **la rugosidad la crea el oleaje**: **Charnock**, z₀ = α·u*²/g, y se resuelve **iterando**. El atajo es la **ley potencial**, U₁₀·(z/10)^0,12.

</details>

**7. ¿Qué es la estabilidad atmosférica, cuándo se da cada caso y cómo cambia el perfil?**

<details><summary>Respuesta modelo</summary>

Una burbuja que sube se enfría 9,8 °C/km. **Estable** (aire cálido sobre mar frío): baja de nuevo, **mucha cizalla**. **Inestable** (aire frío sobre mar cálido): sigue subiendo; perfil uniforme y **rachas fuertes**. **Neutra** (viento fuerte): perfil logarítmico, **el de diseño**.

</details>

**8. Turbulencia del viento: ¿cómo se mide y por qué importa su espectro para un buque amarrado o con posicionamiento dinámico? ¿Qué espectro se usa?**

<details><summary>Respuesta modelo</summary>

Con la **intensidad de turbulencia Iu = σu/U** (0,06–0,10 sobre el mar) y la **ráfaga** de 3 s. Su espectro tiene energía en **30–300 s**, que **excita los movimientos lentos** (avance, deriva) del buque amarrado o con DP. Se usa **Frøya/NPD** (ISO, DNV); Kaimal es para aerogeneradores.

</details>

**9. Diferencia entre tiempo y clima. ¿Qué explica la circulación general y dónde está la Península?**

<details><summary>Respuesta modelo</summary>

**Tiempo**: estado de la atmósfera en un momento, para **operar**. **Clima**: estadística de años, para **diseñar**. El exceso de energía ecuatorial se reparte en **tres células por hemisferio** (Hadley, Ferrel, polar). La Península está en la franja de **vientos del oeste y borrascas (30–60°)**.

</details>

**10. Explica cómo se forman las brisas.**

<details><summary>Respuesta modelo</summary>

La tierra se calienta y se enfría más rápido que el mar. **De día** el aire sube sobre tierra y entra aire del mar: **brisa de mar (virazón)**, máxima por la tarde. **De noche**, al revés: **terral**, más débil. En el HN la brisa gira a la derecha a lo largo del día.

</details>

**11. Tres familias de datos de viento: ¿qué ventajas e inconvenientes tiene cada una y cómo se combinan?**

<details><summary>Respuesta modelo</summary>

**In situ** (boyas, lidar): dato real, pero puntual y con series cortas. **Satélite**: cubre todo el océano, pero solo al paso y sin llegar a la costa. **Modelos/reanálisis** (ERA5, SIMAR): series largas, pero **subestiman los extremos**. Se combinan: **el modelo da la serie y las medidas la corrigen**.

</details>

**12. Régimen medio y régimen extremal del viento: ¿para qué sirve cada uno y con qué herramientas se obtiene?**

<details><summary>Respuesta modelo</summary>

**Régimen medio**: cómo es el viento normalmente (**rosa de vientos, Weibull**); para operatividad, fatiga y energía. **Régimen extremal**: el peor viento esperable (**Gumbel/GEV o POT**); para cargas de diseño. **Weibull no sirve para extremos.**

</details>

**13. ¿Por qué para el recurso energético hace falta conocer bien la distribución del viento y no basta la media?**

<details><summary>Respuesta modelo</summary>

Porque **P = ½·ρ·A·U³**: un 5 % de error en U es un 16 % en P, y **la media del cubo no es el cubo de la media**, así que hace falta la distribución (Weibull). Una turbina extrae como máximo el **límite de Betz, 59 %**.

</details>

**14. Operabilidad y periodo de retorno: ¿qué hay que tener en cuenta? ¿Es raro que un buque vea el viento de 50 años?**

<details><summary>Respuesta modelo</summary>

La operatividad se calcula **mes a mes** y exige **persistencia** (ventanas seguidas tan largas como la operación), no solo un porcentaje. **P = 1 − (1 − 1/T)^N**: con T = 50 y N = 25 años, **≈ 40 %**, así que **no es raro**.

</details>

---

[← Volver al plan](README.md) · Siguiente: [Sesión 2 · Propagación I →](<2 - Propagacion I - refraccion.md>)
