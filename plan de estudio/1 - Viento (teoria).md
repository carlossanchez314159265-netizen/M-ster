# Sesión 1 · Viento (teoría) · 2 h

[← Volver al plan](README.md) · Siguiente: [Sesión 2 · Problemas de propagación →](<2 - Problemas de propagacion.md>)

**Objetivo de cierre:** las 14 preguntas escritas a mano y corregidas, con tus ✗ apuntadas.

## Pasos

1. **Lectura (35 min).** Lee el Bloque 3 del [resumen](<../parcial 2/Resumen teoria Bloques 3 y 4.md#bloque-3--viento-y-variables-atmosféricas>), secciones 1 a 5. Con las [diapositivas del Bloque 3](<../04-viento/Oceanografia - Bloque 3 - Viento y variables atmosfericas.pdf>) al lado, mira estas figuras: págs. 10–13 del PDF (fuerzas, geostrófico, borrasca y anticiclón, capa límite), 17–20 (perfil y estabilidad), 24 (promedios) y 43–51 (del dato al diseño).
2. **Preguntas 1 a 7 (40 min).** Física del viento y viento en superficie. [Ir a las preguntas](#preguntas).
3. **Descanso (5 min).**
4. **Preguntas 8 a 14 (30 min).** Clima, datos y diseño.
5. **Test rápido (10 min).** Abre el [test de teoría](<../parcial 2/test_bloques_3_4_teoria.html>), filtra los temas de viento y haz 15 preguntas.

## Preguntas

Escribe cada una en 3 a 5 líneas antes de desplegar la respuesta.

**1. ¿Qué fuerzas mueven el aire y qué papel tiene cada una?**

<details><summary>Respuesta modelo</summary>

Tres fuerzas. El **gradiente de presión** empuja el aire de altas a bajas presiones, perpendicular a las isobaras, y es mayor cuanto más juntas están. La **fuerza de Coriolis no acelera, solo desvía** (a la derecha en el hemisferio norte); crece con la velocidad y con la latitud y es **nula en el ecuador** (f = 2Ω sen φ). El **rozamiento** frena el aire en el primer kilómetro, menos sobre el mar que sobre tierra.

</details>

**2. ¿Qué es el viento geostrófico, dónde se da y cómo sopla respecto a las isobaras?**

<details><summary>Respuesta modelo</summary>

Es el viento por encima de la capa límite (**≳ 1 km**), donde no hay rozamiento y el **gradiente de presión se equilibra con Coriolis**. Sopla **paralelo a las isobaras**, más fuerte cuanto más juntas: Vg = Δp/(ρ·f·d). Si las isobaras son curvas es viento de gradiente: antihorario en borrascas y horario en anticiclones (HN). **Buys-Ballot (HN):** con el viento en la espalda, las bajas quedan a la izquierda.

</details>

**3. A igual gradiente, ¿por qué el viento es más flojo en una borrasca que en un anticiclón? ¿Por qué entonces las borrascas tienen más viento?**

<details><summary>Respuesta modelo</summary>

En la borrasca el gradiente apunta hacia dentro y Coriolis hacia fuera, y su diferencia da la aceleración centrípeta: el viento es **subgeostrófico** (V < Vg). En el anticiclón Coriolis apunta hacia dentro y tiene que dar el gradiente y la centrípeta: es **supergeostrófico** (V > Vg). Pero en el anticiclón **el gradiente admisible está limitado** y se anula hacia el centro (isobaras separadas), mientras que en una borrasca el gradiente puede ser muy intenso.

</details>

**4. ¿Cómo cambia el viento en la capa límite respecto al geostrófico?**

<details><summary>Respuesta modelo</summary>

El rozamiento **frena el viento y lo hace cruzar las isobaras hacia la baja**. Sobre el mar el viento a 10 m es **0,7–0,8·Vg** y gira 10–20°; sobre tierra, 0,4–0,6·Vg y 30–45°, porque la rugosidad es mayor. La capa límite (de Ekman, 0,1–1 km) se engrosa con viento fuerte y con aire frío sobre mar cálido, y se adelgaza con aire cálido sobre mar frío.

</details>

**5. ¿Por qué un dato de viento no sirve si no se dice su altura, su promedio y su fuente? Pon ejemplos de referencias.**

<details><summary>Respuesta modelo</summary>

Porque el viento **crece con la altura** y **cuanto más corto es el promedio, mayor es el valor**: en el mismo temporal la racha de 3 s es ~30 % mayor que la media horaria, y la carga, que va con U², un ~70 %. Cada norma fija su referencia: **OMM 10 m y 10 min; ISO 19901-1/DNV 10 m y 1 h; OCIMF 30 s (buques amarrados); NHC 1 min**. Antes de usar un dato o un criterio hay que **llevarlo a la misma altura y promedio**.

</details>

**6. Explica el perfil logarítmico de viento y cómo se trata la rugosidad sobre el mar.**

<details><summary>Respuesta modelo</summary>

En atmósfera neutra, **U(z) = (u*/κ)·ln(z/z₀)**: u* es la velocidad de fricción (√(τ/ρa)), κ = 0,4 la constante de von Kármán y **z₀ la longitud de rugosidad** (mar 0,1–1 mm; campo abierto 3 cm). Sobre el mar **la rugosidad la pone el oleaje**: **Charnock**, z₀ = αCh·u*²/g, depende del propio viento y **se resuelve iterando**. El atajo es la **ley potencial** U₁₀·(z/10)^α con α ≈ 0,12: empírica, sin iteración, vale en los primeros 100 m.

</details>

**7. ¿Qué es la estabilidad atmosférica, cuándo se da cada caso y cómo cambia el perfil?**

<details><summary>Respuesta modelo</summary>

Se mira una burbuja que sube y se enfría 9,8 °C/km. **Estable** (aire cálido sobre mar frío, p. ej. primavera en el Cantábrico): la burbuja queda más fría y baja; **mucha cizalla**. **Inestable** (aire frío sobre mar cálido, tras un frente frío): queda más caliente y sigue subiendo; perfil más uniforme y **rachas más fuertes**. **Neutra** (viento fuerte, cielo cubierto): perfil logarítmico, **el caso de diseño habitual**.

</details>

**8. Turbulencia del viento: ¿cómo se mide y por qué importa su espectro para un buque amarrado o con posicionamiento dinámico? ¿Qué espectro se usa?**

<details><summary>Respuesta modelo</summary>

Se mide con la **intensidad de turbulencia Iu = σu/U** (≈ 0,06–0,10 sobre el mar en temporal, el doble en tierra) y la **ráfaga**, máximo de la media de 3 s. El espectro tiene energía en periodos de **segundos a minutos (30–300 s)**, que **excita los movimientos lentos** (avance, deriva) del buque amarrado o con DP. Para buques y flotantes la normativa offshore (ISO 19901-1, DNV) recomienda **Frøya/NPD**, que recoge esa energía de baja frecuencia; Kaimal es para aerogeneradores.

</details>

**9. Diferencia entre tiempo y clima. ¿Qué explica la circulación general y dónde está la Península?**

<details><summary>Respuesta modelo</summary>

El **tiempo** es el estado de la atmósfera en un lugar y momento y sirve para **operar**; el **clima** es la estadística de muchos años y sirve para **diseñar**. El ecuador recibe más energía que los polos y la atmósfera la redistribuye en **tres células por hemisferio (Hadley, Ferrel, polar)**: calmas ecuatoriales, alisios entre 5 y 30°, altas subtropicales hacia 30° y **vientos del oeste con borrascas entre 30 y 60°, donde está la Península**.

</details>

**10. Explica cómo se forman las brisas.**

<details><summary>Respuesta modelo</summary>

El agua tiene más capacidad calorífica y mezcla el calor, así que **de día la tierra se calienta más que el mar** y de noche se enfría más. De día el aire sube sobre tierra, deja una baja relativa y entra aire del mar: **brisa de mar (virazón)**, con retorno en altura, máxima a primera hora de la tarde. De noche ocurre al revés: **terral, más débil** por el menor contraste. En el HN la brisa gira a la derecha a lo largo del día.

</details>

**11. Tres familias de datos de viento: ¿qué ventajas e inconvenientes tiene cada una y cómo se combinan?**

<details><summary>Respuesta modelo</summary>

**Medidas in situ** (boyas, mástiles, lidar flotante): dan el dato real con turbulencia, pero en un punto, con series cortas y huecos. **Satélite (escaterómetro)**: viento a 10 m a partir de la rugosidad del mar en todo el océano, pero solo al paso del satélite y sin llegar a la costa. **Modelos (reanálisis como ERA5, SIMAR)**: series largas y continuas, pero **suavizan y subestiman los vientos fuertes**. Se combinan: **la serie larga la da el modelo y las medidas la validan y corrigen, sobre todo en los extremos**.

</details>

**12. Régimen medio y régimen extremal del viento: ¿para qué sirve cada uno y con qué herramientas se obtiene?**

<details><summary>Respuesta modelo</summary>

El **régimen medio** dice cómo es el viento normalmente: **rosa de vientos y Weibull**; sirve para operabilidad, fatiga y recurso energético. El **régimen extremal** da el peor viento esperable: **máximos anuales (Gumbel, GEV) o picos sobre umbral (POT)**; sirve para cargas de diseño, amarres y estabilidad. **Weibull ajusta el cuerpo, no la cola: no sirve para extremos.** En la rosa, el viento se da **de dónde viene**, y la dirección más frecuente no tiene por qué ser la de los vientos más fuertes.

</details>

**13. ¿Por qué para el recurso energético hace falta conocer bien la distribución del viento y no basta la media?**

<details><summary>Respuesta modelo</summary>

Porque la **potencia va con el cubo de la velocidad**, P = ½·ρ·A·U³: un 5 % de error en U es un 16 % en P. Y **la media del cubo no es el cubo de la media**, así que hace falta la distribución completa (Weibull). Además influyen la densidad (más potencia con aire frío) y el perfil supuesto hasta la altura de buje. Una turbina solo puede extraer como máximo el **límite de Betz, 16/27 ≈ 59 %**.

</details>

**14. Operabilidad y periodo de retorno: ¿qué hay que tener en cuenta? ¿Es raro que un buque vea el viento de 50 años?**

<details><summary>Respuesta modelo</summary>

La operabilidad es la fracción del tiempo bajo el límite de la operación; se calcula **mes a mes** y **no basta el porcentaje: hace falta persistencia** (una ventana seguida tan larga como la operación). La probabilidad de ver el valor de periodo de retorno T en N años es **P = 1 − (1 − 1/T)^N**: con T = 50 y N = 25, **≈ 40 %**, así que no es raro. Antes de ajustar extremos hay que corregir el sesgo del reanálisis y usar muchos años.

</details>

---

[← Volver al plan](README.md) · Siguiente: [Sesión 2 · Problemas de propagación →](<2 - Problemas de propagacion.md>)
