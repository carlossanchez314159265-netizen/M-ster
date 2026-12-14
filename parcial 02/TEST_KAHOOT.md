# Test Kahoot · Ingeniería de Integración · 50 preguntas

50 preguntas de los Kahoots de repaso de clase (bloques 5, 6 y 7). No son de exámenes anteriores. Las de verdadero/falso y de respuesta múltiple se han reescrito con cuatro opciones y una sola correcta.

Versión autocorregible, con historial de fallos: [test_kahoot.html](test_kahoot.html).

| Tema | Preguntas |
|---|---|
| B5 · Análisis de alternativas y selección del concepto (Kahoot 1) | 24 |
| B6 · Definición del diseño y MDO (Kahoot 2) | 12 |
| B7 · Implementación, interfaces e integración (Kahoot 2) | 14 |

---

## B5 · Análisis de alternativas y selección del concepto (Kahoot 1)

### 1. ¿Cuál es la principal diferencia entre arquitectura y diseño?

- **A.** No existe diferencia real: son dos nombres para la misma fase del proyecto
- **B.** La arquitectura solo estudia los costes y el diseño las prestaciones técnicas
- **C.** El diseño se realiza siempre antes que la arquitectura, que lo resume
- **D.** La arquitectura define bloques y relaciones; el diseño concreta la solución

<details><summary>Solución</summary>

**D.** Arquitectura: bloques, funciones e interfaces. Diseño: dimensiones, componentes y valores concretos.

</details>

### 2. En una matriz de Pugh, ¿qué significa un «+»?

- **A.** Que es mejor que la referencia en ese criterio
- **B.** Que la alternativa cumple el requisito asociado al criterio
- **C.** Que es la alternativa ganadora de la matriz
- **D.** Que ese criterio tiene un peso positivo en la suma

<details><summary>Solución</summary>

**A.** En Pugh: + mejor, 0 similar y − peor que la referencia (datum).

</details>

### 3. ¿Qué significa que una solución esté en el frente de Pareto?

- **A.** Que gana a las demás alternativas en la mayoría de los criterios
- **B.** Que no se puede mejorar un criterio sin empeorar otro
- **C.** Que tiene la mayor suma ponderada para cualquier juego de pesos
- **D.** Que es la mejor solución posible y debe elegirse directamente

<details><summary>Solución</summary>

**B.** Estar en el frente no significa ser la mejor solución: solo que no se puede mejorar un criterio sin empeorar otro.

</details>

### 4. En Point-Based Design, normalmente…

- **A.** Se mantienen muchas alternativas abiertas hasta el final
- **B.** Se parte de una solución y se mejora iterativamente
- **C.** Se eliminan siempre los diseños dominados antes de empezar
- **D.** Se comparan obligatoriamente las alternativas mediante AHP

<details><summary>Solución</summary>

**B.** Point-Based: una solución → iterar → mejorar.

</details>

### 5. ¿Qué caracteriza mejor al Set-Based Design?

- **A.** Elegir pronto la alternativa aparentemente mejor y desarrollarla a fondo
- **B.** Usar siempre criterios igualmente ponderados en la decisión
- **C.** Mantener varias posibilidades abiertas e ir restringiéndolas
- **D.** Optimizar una única solución mediante sucesivas iteraciones

<details><summary>Solución</summary>

**C.** Set-Based: varias posibilidades → aprender → restringir → converger.

</details>

### 6. ¿Cómo se aplica correctamente el método de Pugh?

- **A.** Comparando, eliminando, modificando y combinando alternativas, y volviendo a comparar
- **B.** Eliminando las dominadas y escogiendo la de menor coste del frente de Pareto
- **C.** Puntuando las alternativas una sola vez y eligiendo la de mayor puntuación
- **D.** Asignando pesos con la escala de Saaty y calculando la suma ponderada

<details><summary>Solución</summary>

**A.** Pugh es iterativo: comparar → aprender → eliminar → modificar → combinar → volver a comparar.

</details>

### 7. Una alternativa obtiene en Pugh: +, +, 0, −, +. ¿Cuál es su puntuación global?

- **A.** +3
- **B.** +1
- **C.** +4
- **D.** +2

<details><summary>Solución</summary>

**D.** Tres «+» menos un «−» = +2; el 0 no suma.

</details>

### 8. ¿Cuál sería mejor ejemplo de una MOE (medida de efectividad)?

- **A.** Velocidad máxima del buque en pruebas de mar con calma
- **B.** Porcentaje de misiones de rescate completadas con éxito
- **C.** Potencia instalada en la planta propulsora del buque
- **D.** Espesor de las planchas del casco en la zona de proa

<details><summary>Solución</summary>

**B.** La MOE mide el resultado desde la perspectiva del usuario: el éxito de la misión.

</details>

### 9. ¿Cuál sería una MOP (medida de prestación)?

- **A.** Personas rescatadas por año
- **B.** Valoración global de una alternativa
- **C.** Alcance del sensor
- **D.** Éxito de la misión

<details><summary>Solución</summary>

**C.** MOP = prestación técnica: velocidad, alcance, precisión, carga, tiempo de respuesta.

</details>

### 10. ¿Cuál de los siguientes es un parámetro de diseño?

- **A.** Capacidad de combustible
- **B.** Número de personas rescatadas
- **C.** Disponibilidad operacional
- **D.** Éxito de misión

<details><summary>Solución</summary>

**A.** Parámetros de diseño: eslora, potencia instalada, combustible, tipo de sensor.

</details>

### 11. ¿Cuál es una limitación de la matriz de Pugh tal como se plantea inicialmente?

- **A.** Exige conocer la utilidad de cada alternativa
- **B.** Solo admite comparar dos alternativas a la vez
- **C.** Necesita pesos calculados con la escala de Saaty
- **D.** Todos los criterios tienen la misma importancia

<details><summary>Solución</summary>

**D.** En Pugh todos los criterios pesan igual al principio: es una de sus limitaciones.

</details>

### 12. Suma ponderada: Coste 40 %, Mantenibilidad 20 %, Disponibilidad 40 %. ¿Qué criterio tiene mayor influencia?

- **A.** Coste
- **B.** Coste y Disponibilidad por igual
- **C.** Disponibilidad
- **D.** Mantenibilidad

<details><summary>Solución</summary>

**B.** Coste y Disponibilidad pesan ambos un 40 %.

</details>

### 13. En la escala de Saaty, un valor 9 indica…

- **A.** Importancia extrema
- **B.** Importancia fuerte
- **C.** Importancia moderada
- **D.** Igual importancia

<details><summary>Solución</summary>

**A.** 1 igual, 3 moderada, 5 fuerte, 7 muy fuerte, 9 extrema.

</details>

### 14. En AHP, si A es 5 veces preferible a B, ¿qué valor aparece al comparar B frente a A?

- **A.** 5
- **B.** 0
- **C.** 1/5
- **D.** −5

<details><summary>Solución</summary>

**C.** La matriz de comparaciones de AHP es recíproca.

</details>

### 15. Una alternativa tiene utilidad 0,8 en prestaciones. ¿Qué significa?

- **A.** Que tiene un 80 % de probabilidad de cumplir todos sus requisitos de prestación
- **B.** Que alcanza exactamente el 80 % de las prestaciones físicas máximas posibles
- **C.** Que cuesta un 80 % de lo que cuesta la alternativa de referencia
- **D.** Que es bastante preferida: la utilidad expresa preferencias, no magnitudes físicas

<details><summary>Solución</summary>

**D.** La utilidad representa preferencias del decisor, no una magnitud física.

</details>

### 16. Utilidad 0,9 en coste y 0,5 en prestaciones, con pesos del 50 % cada uno. ¿Utilidad global?

- **A.** 1,40
- **B.** 0,70
- **C.** 0,90
- **D.** 0,45

<details><summary>Solución</summary>

**B.** 0,5·0,9 + 0,5·0,5 = 0,70.

</details>

### 17. A: utilidad 0,6 segura. B: 50 % de obtener 1 y 50 % de obtener 0. ¿Cuál tiene mayor utilidad esperada?

- **A.** B
- **B.** Son iguales
- **C.** A
- **D.** No puede calcularse

<details><summary>Solución</summary>

**C.** UE(A) = 0,6; UE(B) = 0,5·1 + 0,5·0 = 0,5.

</details>

### 18. A domina a B si…

- **A.** A es estrictamente mejor que B en todos los criterios
- **B.** A gana a B en más criterios de los que pierde
- **C.** La suma ponderada de A es mayor que la de B
- **D.** A no es peor en ninguno y es mejor en al menos uno

<details><summary>Solución</summary>

**D.** Dominar no es ganar en más criterios: es no perder en ninguno y ganar en alguno.

</details>

### 19. A cuesta 100 y alcanza 500 km. B cuesta 120 y alcanza 500 km. Se quiere minimizar coste y maximizar alcance. ¿Qué ocurre?

- **A.** Hacen falta obligatoriamente pesos para decidir
- **B.** Ninguna domina a la otra
- **C.** A domina a B
- **D.** B domina a A

<details><summary>Solución</summary>

**C.** A es igual en alcance y mejor en coste.

</details>

### 20. A cuesta 100 y tiene 8 h de autonomía. B cuesta 80 y tiene 6 h. ¿Existe dominancia?

- **A.** Depende de la escala de Saaty
- **B.** A domina a B
- **C.** B domina a A
- **D.** Ninguna domina a la otra

<details><summary>Solución</summary>

**D.** A gana en autonomía y B en coste.

</details>

### 21. ¿Qué hace falta para identificar las alternativas no dominadas mediante Pareto?

- **A.** Conocer los pesos de todos los criterios
- **B.** Saber si cada criterio se maximiza o se minimiza
- **C.** Calcular la utilidad global de cada alternativa
- **D.** Tener una alternativa de referencia (datum)

<details><summary>Solución</summary>

**B.** Pareto no necesita pesos: solo el sentido de cada criterio.

</details>

### 22. Una alternativa pertenece al frente de Pareto. ¿Qué podemos afirmar?

- **A.** Es la alternativa óptima y la que hay que seleccionar
- **B.** Ninguna alternativa disponible la domina
- **C.** Obtendrá la máxima puntuación en la matriz de Pugh
- **D.** Tiene la mayor utilidad global de todas las alternativas

<details><summary>Solución</summary>

**B.** No significa que sea la óptima ni la de mayor utilidad: solo que no está dominada.

</details>

### 23. ¿Qué aspecto NO es característico del Point-Based Design?

- **A.** Modificar la solución e iterar
- **B.** Intentar hacer funcionar esa solución
- **C.** Explorar varias alternativas en paralelo
- **D.** Partir de una solución inicial

<details><summary>Solución</summary>

**C.** Explorar en paralelo es propio del Set-Based Design.

</details>

### 24. Tras aplicar Pareto quedan 5 no dominadas. ¿Qué harías si necesitas seleccionar una sola?

- **A.** Volver a incluir las dominadas para tener más información
- **B.** Incorporar preferencias mediante pesos, utilidad u otro método de decisión
- **C.** Elegir automáticamente la de menor coste porque es la más segura
- **D.** Elegir cualquiera, porque al estar en el frente son equivalentes entre sí

<details><summary>Solución</summary>

**B.** Pareto solo elimina las claramente inferiores; para elegir hay que introducir preferencias.

</details>


---

## B6 · Definición del diseño y MDO (Kahoot 2)

### 25. En MDO, ¿qué sería una variable de diseño?

- **A.** Resistencia calculada
- **B.** Gravedad
- **C.** Precio del combustible
- **D.** Eslora del buque

<details><summary>Solución</summary>

**D.** Precio del combustible = parámetro; gravedad = constante; resistencia = variable de estado.

</details>

### 26. En MDO, ¿qué sería una variable de estado?

- **A.** Manga seleccionada
- **B.** Resistencia al avance
- **C.** Precio del combustible
- **D.** Densidad del agua

<details><summary>Solución</summary>

**B.** Es un resultado interno calculado por los modelos.

</details>

### 27. Una solución cumple todas las restricciones. ¿Qué se puede afirmar?

- **A.** Que es viable, pero no necesariamente óptima
- **B.** Que ya no hace falta seguir optimizando
- **C.** Que domina a todas las demás soluciones
- **D.** Que es la solución óptima del problema

<details><summary>Solución</summary>

**A.** Viable no es lo mismo que óptima.

</details>

### 28. Según las diapositivas, ¿cuáles son ideas clave del MDO?

- **A.** Solo que las decisiones de una disciplina afectan a las demás disciplinas
- **B.** Solo buscar el mejor compromiso entre prestaciones, coste y restricciones
- **C.** Todas: acoplamiento, mejor compromiso, análisis integrado y explorar combinaciones
- **D.** Solo analizar el sistema integrado y explorar muchas combinaciones de diseño

<details><summary>Solución</summary>

**C.** Las cuatro aparecen como ideas clave del MDO.

</details>

### 29. ¿Cuál sería un objetivo de optimización?

- **A.** Autonomía ≥ 4.000 NM
- **B.** Cumplir estabilidad
- **C.** Minimizar consumo
- **D.** Velocidad ≥ 25 kn

<details><summary>Solución</summary>

**C.** Estabilidad, autonomía ≥ 4.000 NM y velocidad ≥ 25 kn son restricciones.

</details>

### 30. ¿Por qué MDO analiza conjuntamente varias disciplinas?

- **A.** Para reducir los requisitos
- **B.** Porque interactúan entre ellas
- **C.** Para evitar modelos físicos
- **D.** Para eliminar restricciones

<details><summary>Solución</summary>

**B.** Las decisiones de una disciplina afectan a las demás.

</details>

### 31. ¿Qué caracteriza principalmente a BLISS?

- **A.** Coordina el nivel sistema y las disciplinas
- **B.** Elimina el nivel de sistema del problema
- **C.** Optimiza cada disciplina de forma aislada
- **D.** Utiliza exclusivamente inteligencia artificial

<details><summary>Solución</summary>

**A.** BLISS trabaja en dos niveles (disciplina y sistema) más coordinación.

</details>

### 32. El diseño A cuesta menos y el B consume menos; ambos cumplen requisitos. ¿Cuál es mejor?

- **A.** Son equivalentes al cumplir ambos
- **B.** Siempre B, porque el consumo manda
- **C.** Siempre A, porque el coste manda
- **D.** Depende del compromiso entre objetivos

<details><summary>Solución</summary>

**D.** No siempre existe una única solución mejor en todo.

</details>

### 33. Si cada disciplina encuentra individualmente su óptimo, ¿qué pasa con el sistema completo?

- **A.** El sistema es óptimo si se cumplen todas las restricciones
- **B.** No está garantizado que el sistema esté optimizado
- **C.** El sistema completo queda optimizado automáticamente
- **D.** Solo hace falta repetir el cálculo de la disciplina más cara

<details><summary>Solución</summary>

**B.** El óptimo de cada disciplina no garantiza el óptimo del sistema.

</details>

### 34. Aumentamos la velocidad del buque. ¿Qué cadena es más coherente?

- **A.** Más velocidad → menos potencia necesaria → menos peso total
- **B.** Más velocidad → menos resistencia → más autonomía del buque
- **C.** Más velocidad → menos combustible a bordo → más peso en rosca
- **D.** Más velocidad → más potencia → más peso → más resistencia

<details><summary>Solución</summary>

**D.** Es el problema del acoplamiento entre disciplinas.

</details>

### 35. Un optimizador encuentra una solución desde cierto diseño inicial. ¿Es seguro que sea el óptimo global?

- **A.** Sí, si cumple requisitos
- **B.** Sí, si minimiza un objetivo
- **C.** No necesariamente
- **D.** Sí, si usa gradientes

<details><summary>Solución</summary>

**C.** Puede ser un óptimo local; depende del punto de partida y del algoritmo.

</details>

### 36. Se reduce peso quitando espacio de mantenimiento y se siguen cumpliendo las prestaciones. ¿Qué problema tiene?

- **A.** Ninguno: es la solución óptima
- **B.** Le sobran restricciones al problema
- **C.** Le falta el análisis hidrodinámico
- **D.** No considera la mantenibilidad

<details><summary>Solución</summary>

**D.** Es una optimización local que empeora otra dimensión del sistema.

</details>


---

## B7 · Implementación, interfaces e integración (Kahoot 2)

### 37. Implementar un producto significa principalmente…

- **A.** Ensamblar todos los subsistemas
- **B.** Validar la necesidad del usuario
- **C.** Convertir el diseño en algo real
- **D.** Optimizar el sistema completo

<details><summary>Solución</summary>

**C.** Fabricar, comprar, reutilizar, modificar o desarrollar software.

</details>

### 38. ¿Qué relación hay entre implementar e integrar?

- **A.** Integrar es la parte de la implementación que se hace en el astillero
- **B.** Son el mismo proceso con dos nombres distintos según la norma usada
- **C.** Implementar se hace siempre después de integrar todos los subsistemas
- **D.** Son procesos distintos: implementar crea los elementos e integrar los une

<details><summary>Solución</summary>

**D.** Implementar no es integrar.

</details>

### 39. ¿Cuál NO es uno de los cuatro tipos canónicos de interfaz?

- **A.** Flujo de energía
- **B.** Flujo de información
- **C.** Conexión física
- **D.** Flujo de requisitos

<details><summary>Solución</summary>

**D.** Canónicos: conexión física y flujos de energía, masa e información.

</details>

### 40. ¿Qué documento define «qué acordamos entre ambos lados» de una interfaz?

- **A.** IDD
- **B.** ICD
- **C.** IRD
- **D.** CDR

<details><summary>Solución</summary>

**B.** IRD = qué necesito; ICD = qué acordamos; IDD = cómo lo implemento.

</details>

### 41. ¿Qué describe principalmente un IDD?

- **A.** Cómo valido el sistema
- **B.** Qué acuerdan ambas partes
- **C.** Cómo implemento mi lado
- **D.** Qué necesita la interfaz

<details><summary>Solución</summary>

**C.** IDD = Interface Definition Document: cómo implemento mi lado.

</details>

### 42. Un cable Ethernet que alimenta y transmite datos a un equipo, ¿qué tipos de interfaz representa?

- **A.** Solo un flujo de información entre sistemas
- **B.** Solo una conexión física entre los dos equipos
- **C.** Ninguno canónico: es un flujo de requisitos
- **D.** Varios a la vez: conexión física, energía e información

<details><summary>Solución</summary>

**D.** Una misma conexión puede ser a la vez conexión física, flujo de energía eléctrica y de información.

</details>

### 43. ¿Qué suele hacer más delicada una interfaz externa?

- **A.** Une distintas responsabilidades
- **B.** Siempre utiliza software
- **C.** No puede probarse
- **D.** Siempre es bidireccional

<details><summary>Solución</summary>

**A.** Conecta elementos bajo distintas responsabilidades de diseño, suministro u operación.

</details>

### 44. Dos equipos funcionan perfectamente por separado, pero fallan al conectarlos. ¿Dónde buscarías primero?

- **A.** En los stakeholders
- **B.** En la CDR
- **C.** En sus interfaces
- **D.** En la arquitectura funcional

<details><summary>Solución</summary>

**C.** Muchos fallos ocurren entre componentes que por sí solos son correctos.

</details>

### 45. Un radar envía la velocidad en nudos y el receptor la interpreta en m/s. Ambos equipos funcionan bien. ¿Qué ha fallado?

- **A.** La implementación física del cableado
- **B.** La fabricación de los equipos
- **C.** La definición de la interfaz
- **D.** La arquitectura interna del radar

<details><summary>Solución</summary>

**C.** Hay que definir significado, formato y unidades de los datos.

</details>

### 46. ¿Dónde debería definirse que un dato se envía en nudos y no en m/s?

- **A.** ICD
- **B.** Plan de integración
- **C.** CDR
- **D.** Solo en el IDD

<details><summary>Solución</summary>

**A.** El ICD define unidades, mensajes y protocolos acordados entre ambos lados.

</details>

### 47. Un equipo aumenta de peso. ¿Qué razonamiento representa mejor la Ingeniería de Integración?

- **A.** Cambiar el equipo inmediatamente
- **B.** Aceptarlo si el equipo sigue funcionando
- **C.** Revisar solo el cálculo de estructuras
- **D.** Analizar impactos en varias disciplinas

<details><summary>Solución</summary>

**D.** Un cambio en un subsistema puede afectar a otros.

</details>

### 48. Si una interfaz está perfectamente especificada, ¿hacen falta pruebas de integración?

- **A.** No: una buena especificación sustituye a las pruebas
- **B.** Solo si la interfaz es externa al sistema
- **C.** Sí: las interfaces se verifican durante la integración
- **D.** Solo si lo exige la CDR para ese subsistema

<details><summary>Solución</summary>

**C.** Las interfaces se verifican durante la integración aunque estén bien especificadas.

</details>

### 49. Un equipo pesa más, consume más potencia y necesita más refrigeración. ¿Mejor decisión?

- **A.** Aumentar la potencia instalada
- **B.** Aumentar la refrigeración
- **C.** Evaluar el impacto global
- **D.** Sustituirlo siempre

<details><summary>Solución</summary>

**C.** Visión de sistema, no parches locales.

</details>

### 50. ¿Qué significan las siglas CDR?

- **A.** Configuration Design Review
- **B.** Comprehensive Design Review
- **C.** Concept Design Review
- **D.** Critical Design Review

<details><summary>Solución</summary>

**D.** La CDR aprueba el diseño final y da luz verde a fabricar.

</details>
