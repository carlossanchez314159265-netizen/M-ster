# Test Parcial 02 · Ingeniería de Integración · 96 preguntas

96 preguntas de práctica sobre los bloques 5 a 11 (como mucho 15 por bloque). Son originales, sacadas de las presentaciones de la asignatura: no son de exámenes anteriores. Elige una opción y verás al momento si es correcta y por qué.

Versión autocorregible, con historial de fallos: [test_interactivo.html](test_interactivo.html).

| Tema | Preguntas |
|---|---|
| B5 · Análisis de alternativas y selección del concepto | 15 |
| B6 · Definición del diseño y optimización multidisciplinar (MDO) | 14 |
| B7 · Implementación, interfaces e integración | 15 |
| B8 · Verificación, validación y riesgos | 15 |
| B9 · Transición, operación y fin de vida | 12 |
| B10 · Gestión del ciclo de vida | 15 |
| B11 · Adaptación de la ingeniería de sistemas (tailoring) | 10 |

---

## B5 · Análisis de alternativas y selección del concepto

### 1. ¿Cuál es una ventaja del diseño basado en un punto (espiral «point-based design»)?

- **A.** Su rapidez, que lo hace adecuado para preparar ofertas
- **B.** Mantiene abiertas muchas alternativas hasta el final del proyecto
- **C.** Garantiza llegar al óptimo global del espacio de diseño
- **D.** No necesita iterar: la primera solución ya cumple los requisitos

<details><summary>Solución</summary>

**A.** Cada vuelta de la espiral da una alternativa realizable y rápida, pero el número de iteraciones lo limitan tiempo y presupuesto y no produce un óptimo global.

</details>

### 2. ¿Qué secuencia resume el diseño basado en conjuntos (Set-Based Concurrent Engineering)?

- **A.** Puntuar las alternativas → quedarse con la ganadora → detallar
- **B.** Fijar pesos → calcular la suma ponderada → elegir la de mayor nota
- **C.** Una solución → iterar → mejorar hasta que cumpla los requisitos
- **D.** Varias posibilidades → aprender → restringir → converger

<details><summary>Solución</summary>

**D.** SBCE considera un conjunto amplio de diseños, cada especialista diseña desde su punto de vista y se buscan coincidencias. «Una solución → iterar → mejorar» es el point-based design.

</details>

### 3. En una matriz de Pugh, ¿cómo se obtiene el total general de cada alternativa?

- **A.** Número de (+) dividido entre el número de (−) de la referencia
- **B.** Número de (+) más número de (0), dividido entre los criterios
- **C.** Suma de las puntuaciones multiplicadas por el peso de cada criterio
- **D.** Número de (+) menos número de (−)

<details><summary>Solución</summary>

**D.** Se cuentan +, − y 0 y el total es (+) − (−). Es una orientación, no un valor absoluto: Pugh compara de forma relativa frente al datum.

</details>

### 4. Frente a una referencia, la alternativa C obtiene en cinco criterios: +, +, 0, −, +. ¿Cuál es su puntuación de Pugh?

- **A.** +4
- **B.** +3
- **C.** +2
- **D.** +1

<details><summary>Solución</summary>

**C.** Hay tres (+) y un (−); el 0 no suma. Total = 3 − 1 = +2.

</details>

### 5. ¿Qué puntuación recibe la alternativa de referencia (datum) en una matriz de Pugh?

- **A.** La máxima de la escala, porque sirve de patrón de cumplimiento
- **B.** + en los criterios donde es la mejor de todas
- **C.** 0 en todos los criterios
- **D.** La media de las puntuaciones de las demás alternativas

<details><summary>Solución</summary>

**C.** La referencia siempre obtiene 0 respecto a sí misma; las demás se valoran como mejores (+), iguales (0) o peores (−) que ella.

</details>

### 6. ¿Cuál es una limitación de la matriz de Pugh según el bloque?

- **A.** Todos los criterios tienen inicialmente la misma importancia
- **B.** Solo puede compararse un máximo de tres alternativas a la vez
- **C.** Exige conocer las funciones de utilidad de cada stakeholder
- **D.** Necesita modelos de alta fidelidad para puntuar cada criterio

<details><summary>Solución</summary>

**A.** Otras limitaciones: depende del criterio del equipo, la elección del referente influye, la escala +/0/− no recoge matices y el total no es una decisión automática.

</details>

### 7. ¿Para qué NO es válida la matriz de Pugh?

- **A.** Para eliminar los conceptos débiles y retener los fuertes
- **B.** Para identificar oportunidades de combinar conceptos entre sí
- **C.** Para estructurar de forma disciplinada la discusión del equipo
- **D.** Para tomar decisiones automáticas

<details><summary>Solución</summary>

**D.** Pugh no sirve para decisiones automáticas, para controlar el proceso de decisión como único filtro ni para estudios de mercado.

</details>

### 8. Suma ponderada con pesos Coste 40 %, Mantenibilidad 20 %, Disponibilidad 40 %. A puntúa 8, 5 y 6; B puntúa 6, 8 y 9. ¿Qué resultado sale?

- **A.** Gana A con 7,6 frente a 6,6 de B
- **B.** Empatan las dos con 7,0 puntos
- **C.** Gana B con 7,6 frente a 6,6 de A
- **D.** Gana B con 7,7 frente a 6,3 de A

<details><summary>Solución</summary>

**C.** A = 0,4·8 + 0,2·5 + 0,4·6 = 3,2 + 1 + 2,4 = 6,6. B = 0,4·6 + 0,2·8 + 0,4·9 = 2,4 + 1,6 + 3,6 = 7,6.

</details>

### 9. ¿Qué aporta el AHP (Saaty) frente a la suma ponderada simple?

- **A.** Elimina las alternativas dominadas sin necesidad de introducir pesos
- **B.** Sustituye las puntuaciones por + / 0 / − respecto a una referencia
- **C.** Obtiene los pesos de forma sistemática comparando criterios dos a dos
- **D.** Convierte cada atributo en euros para sumarlos en una sola cifra

<details><summary>Solución</summary>

**C.** En la suma ponderada los pesos se ponen directamente; AHP pregunta qué criterio es más importante y cuánto, y de esas comparaciones por parejas saca el vector de pesos.

</details>

### 10. En AHP se juzga que Disponibilidad es 7 veces preferible a Adquisición. ¿Qué valor va en la casilla Adquisición/Disponibilidad?

- **A.** 1/7
- **B.** 0,7
- **C.** −7
- **D.** 7

<details><summary>Solución</summary>

**A.** La matriz de comparaciones es recíproca: si a/b = 7, entonces b/a = 1/7. En la escala de Saaty, 7 significa importancia muy fuerte.

</details>

### 11. Una alternativa tiene un 60 % de probabilidad de dar utilidad 0,9 y un 40 % de dar utilidad 0,3. ¿Cuál es su utilidad esperada?

- **A.** 1,20
- **B.** 0,54
- **C.** 0,60
- **D.** 0,66

<details><summary>Solución</summary>

**D.** EU = Σ P(Oi)·U(Oi) = 0,6·0,9 + 0,4·0,3 = 0,54 + 0,12 = 0,66.

</details>

### 12. Según el bloque, la utilidad de una alternativa es:

- **A.** Un valor fijo que todos los clientes asignan igual a un resultado
- **B.** El valor esperado en euros de los resultados de la alternativa
- **C.** Una representación de las preferencias del decisor
- **D.** Una propiedad física medible de la alternativa, como su peso o su coste

<details><summary>Solución</summary>

**C.** La utilidad no es una propiedad física: dos clientes pueden dar utilidades distintas al mismo resultado (pasar de 20 a 25 nudos puede importar mucho a una armada y poco a otra).

</details>

### 13. En la teoría de elección racional, ¿qué tipo de decisión se estudia con la teoría de juegos?

- **A.** La decisión bajo riesgo, en la que se estiman probabilidades
- **B.** La decisión por dominancia, en la que no se necesitan pesos
- **C.** La decisión con certeza, en la que se conocen todas las consecuencias
- **D.** La decisión estratégica, que depende de lo que decidan otros

<details><summary>Solución</summary>

**D.** Con certeza se comparan atributos; bajo incertidumbre o riesgo aparece la utilidad esperada; cuando el resultado depende de otros agentes entra la teoría de juegos.

</details>

### 14. ¿Cuándo el diseño A domina al diseño B?

- **A.** Cuando la suma ponderada de A es mayor que la de B
- **B.** Cuando A gana a B en más de la mitad de los criterios considerados
- **C.** Cuando A no es peor en ningún criterio y es mejor en al menos uno
- **D.** Cuando A es mejor que B en el criterio de mayor peso

<details><summary>Solución</summary>

**C.** Dominar no es ganar en más criterios: es no perder en ninguno y ser estrictamente mejor en al menos uno.

</details>

### 15. ¿Qué permite el frente de Pareto en la fase conceptual?

- **A.** Calcular los pesos de los criterios comparándolos por parejas
- **B.** Eliminar las alternativas claramente inferiores sin tener que fijar pesos
- **C.** Elegir la única mejor solución entre las no dominadas
- **D.** Asegurar que la alternativa elegida maximiza la utilidad global

<details><summary>Solución</summary>

**B.** Pareto solo necesita saber si cada criterio se maximiza o minimiza. Estar en el frente no significa ser la mejor: no dice cuál de las no dominadas elegir.

</details>


---

## B6 · Definición del diseño y optimización multidisciplinar (MDO)

### 16. ¿Qué es la optimización multidisciplinar del diseño (MDO)?

- **A.** Optimizar cada disciplina por separado y unir después los mejores resultados
- **B.** Repartir el diseño entre especialistas para que cada uno lo cierre por su cuenta
- **C.** Buscar la mejor solución considerando a la vez varias disciplinas y sus interacciones
- **D.** Elegir entre conceptos alternativos comparándolos frente a una referencia

<details><summary>Solución</summary>

**C.** MDO no optimiza las partes por separado: analiza el sistema integrado y busca el mejor compromiso entre prestaciones, coste y restricciones.

</details>

### 17. ¿Por qué no basta con optimizar cada disciplina por separado?

- **A.** Porque los modelos disciplinares son siempre lineales y poco precisos
- **B.** Porque cada disciplina usa unidades distintas que no pueden convertirse
- **C.** Porque las disciplinas están acopladas y puede salir un mal diseño global
- **D.** Porque la normativa exige un único modelo de cálculo para todo el buque

<details><summary>Solución</summary>

**C.** Una decisión local afecta al conjunto y mejorar una prestación puede empeorar otras; cuando todo influye en todo, el óptimo por partes no es el óptimo del sistema.

</details>

### 18. En el ejemplo de aumentar la velocidad del buque, ¿por qué se habla del problema del acoplamiento?

- **A.** Porque más potencia trae más peso y consumo, lo que exige aún más potencia
- **B.** Porque al subir la velocidad baja la resistencia y sobra potencia instalada
- **C.** Porque la velocidad depende solo de la propulsión y no afecta a otras disciplinas
- **D.** Porque la velocidad es un parámetro fijo que no puede cambiar el diseñador

<details><summary>Solución</summary>

**A.** Velocidad → potencia → motores mayores → peso y desplazamiento → resistencia → consumo → combustible → nuevo aumento de peso, además de coste, energía y espacio.

</details>

### 19. En la representación de un problema MDO, la resistencia al avance calculada por el modelo hidrodinámico es:

- **A.** Una constante del problema, como la densidad del agua
- **B.** Una variable de estado (y)
- **C.** Una variable de diseño (x) que elige el proyectista
- **D.** Un parámetro (p) fijado para el análisis, como el perfil de misión

<details><summary>Solución</summary>

**B.** Las variables de estado son resultados internos que calculan los modelos (resistencia, desplazamiento, demanda eléctrica). Las de diseño son las decisiones, como eslora o potencia.

</details>

### 20. En el patrullero del ejercicio, «velocidad ≥ 25 kn» y «autonomía ≥ 4.000 NM» son:

- **A.** Restricciones
- **B.** Objetivos a minimizar
- **C.** Variables de diseño
- **D.** Modelos disciplinares

<details><summary>Solución</summary>

**A.** Las restricciones son condiciones que el diseño debe cumplir obligatoriamente; los objetivos son lo que se quiere mejorar (minimizar coste o consumo).

</details>

### 21. En la formulación min f(x) sujeto a gᵢ(x) ≤ 0 y hⱼ(x) = 0, ¿qué son gᵢ y hⱼ?

- **A.** Objetivos secundarios que se suman a la función f
- **B.** Los límites mínimo y máximo de cada variable de diseño
- **C.** Las funciones de utilidad de cada stakeholder del sistema
- **D.** Restricciones de desigualdad y de igualdad

<details><summary>Solución</summary>

**D.** f(x) es el objetivo, gᵢ y hⱼ las condiciones que el diseño debe cumplir, y xᵢmin ≤ xᵢ ≤ xᵢmax son los límites de diseño de cada variable.

</details>

### 22. ¿Por qué el resultado de un optimizador basado en gradiente puede depender del punto de partida?

- **A.** Porque el gradiente solo existe en problemas con relaciones lineales
- **B.** Porque cada punto de partida usa distintas restricciones del problema
- **C.** Porque en problemas no lineales puede quedarse en un óptimo local
- **D.** Porque los métodos de gradiente prueban todas las combinaciones posibles

<details><summary>Solución</summary>

**C.** Con relaciones no lineales un pequeño cambio tiene efectos distintos según el punto; el óptimo local es el mejor de una región, el global el de todo el espacio de diseño.

</details>

### 23. ¿Qué estructura introduce BLISS (Bi-Level Integrated System Synthesis)?

- **A.** Dos niveles, disciplina y sistema, con coordinación entre ellos
- **B.** Una cadena secuencial en la que cada disciplina cierra su diseño y pasa a la siguiente
- **C.** Tres alternativas de concepto que se puntúan frente a una referencia
- **D.** Un único nivel en el que todas las disciplinas comparten un solo modelo

<details><summary>Solución</summary>

**A.** BLISS (NASA Langley, 1998) combina optimización a nivel disciplinar, optimización a nivel sistema y coordinación entre ambos.

</details>

### 24. En BLISS, ¿qué devuelven las disciplinas al nivel de sistema?

- **A.** Prestaciones, pesos, consumos, márgenes y restricciones incumplidas
- **B.** El presupuesto del proyecto y el calendario de entregas
- **C.** Las variables de diseño, los objetivos y los requisitos del sistema
- **D.** Solo la decisión final de qué componente comprar

<details><summary>Solución</summary>

**A.** La coordinación va en ambos sentidos: el sistema da variables, objetivos, límites y requisitos; las disciplinas devuelven resultados, márgenes y, si procede, sensibilidades.

</details>

### 25. Según el bloque, la mejor solución del sistema:

- **A.** Puede usar componentes que no son óptimos por separado
- **B.** Siempre está formada por el motor más eficiente y la estructura más ligera
- **C.** Es la que obtiene la menor resistencia al avance de todas las estudiadas
- **D.** Coincide con el óptimo de la disciplina de mayor peso en el coste

<details><summary>Solución</summary>

**A.** El nivel de sistema no busca el mejor motor ni la estructura más ligera, sino la mejor combinación de todos para cumplir la misión y los requisitos.

</details>

### 26. En el algoritmo multinivel MLS, ¿qué minimiza la optimización a nivel de sistema?

- **A.** La distancia euclídea escalada hasta el punto Utopía
- **B.** El coste computacional de cada evaluación con CFD
- **C.** La suma de los pesos de los criterios en la matriz de AHP
- **D.** El número de disciplinas que intervienen en el problema

<details><summary>Solución</summary>

**A.** En cada iteración del nivel sistema se actualizan los parámetros, límites y punto inicial de las optimizaciones disciplinares, hasta lograr la convergencia.

</details>

### 27. ¿Qué describe el desafío MDO «fidelidad frente a coste»?

- **A.** Reducir el coste del buque siempre empeora su fiabilidad en servicio
- **B.** Los modelos rápidos exploran más alternativas, pero con menos detalle
- **C.** Los modelos de alta fidelidad son siempre más baratos de construir y de ejecutar
- **D.** La fidelidad del cliente aumenta cuanto menor es el coste de adquisición

<details><summary>Solución</summary>

**B.** Evaluar cientos o miles de diseños con CFD/FEM de alta fidelidad es muy costoso; los modelos rápidos permiten explorar más a cambio de representar el sistema con menos detalle.

</details>

### 28. Según el bloque, ¿qué papel tiene la IA en MDO?

- **A.** Solo sirve para redactar la documentación de la revisión CDR
- **B.** Complementa y acelera la exploración, por ejemplo con modelos sustitutos
- **C.** Sustituye por completo a los modelos físicos como CFD y FEM
- **D.** Fija los pesos de los criterios en lugar de los stakeholders

<details><summary>Solución</summary>

**B.** La IA puede predecir resistencia, estimar pesos, explorar geometrías o crear surrogate models, pero no sustituye necesariamente a los modelos físicos.

</details>

### 29. ¿Qué revisión aprueba el diseño final con todos sus detalles y da luz verde a cortar y fabricar?

- **A.** CDR, Critical Design Review
- **B.** MDR, Mission Definition Review
- **C.** SRR, System Requirements Review
- **D.** PDR, Preliminary Design Review

<details><summary>Solución</summary>

**A.** La SRR comprueba los requisitos, la PDR que la arquitectura es viable y el diseño preliminar puede cumplirlos, y la CDR que el diseño detallado está maduro para fabricar o integrar.

</details>


---

## B7 · Implementación, interfaces e integración

### 30. En la realización del producto, ¿qué proceso consiste en entregar el sistema al siguiente nivel o al entorno operativo?

- **A.** La implementación
- **B.** La validación
- **C.** La integración
- **D.** La transición

<details><summary>Solución</summary>

**D.** Los cinco procesos son implementación, integración, verificación, validación y transición; esta última pasa el sistema al siguiente nivel o a operación.

</details>

### 31. ¿Cuál de estas actividades NO es una forma de implementar un elemento?

- **A.** Fabricarlo o desarrollar su software
- **B.** Reutilizar o modificar uno existente
- **C.** Ensamblarlo con otros y probar que funcionan juntos
- **D.** Comprarlo a un suministrador

<details><summary>Solución</summary>

**C.** Implementar es convertir el diseño en algo real (fabricar, comprar, reutilizar, modificar, desarrollar software). Ensamblar y probar en conjunto es integrar.

</details>

### 32. ¿Qué quiere decir el bloque con «implementar no es integrar»?

- **A.** La implementación siempre se hace después de la integración del sistema
- **B.** Implementar solo se refiere a software y integrar solo a hardware
- **C.** Si cada elemento está verificado, la integración ya no necesita pruebas
- **D.** Dos elementos correctos por separado pueden no funcionar al conectarlos

<details><summary>Solución</summary>

**D.** Un sistema complejo falla muchas veces no porque falle un componente, sino porque dos componentes correctos no se entienden entre sí.

</details>

### 33. ¿Dónde estuvo el fallo del vuelo 501 del Ariane 5?

- **A.** En una tarjeta que tapaba el piloto de fallo de una válvula
- **B.** En la falta de indicadores en cabina sobre el estado de las compuertas
- **C.** En la rotura estructural de una tobera durante el despegue
- **D.** En una conversión de coma flotante de 64 bits a entero de 16 bits

<details><summary>Solución</summary>

**D.** Fue un fallo de interfaz software-hardware en el SRI; además, el módulo de alineación previa seguía activo tras el despegue sin necesidad. Faltaron pruebas integrales.

</details>

### 34. ¿Qué problema de interfaz contribuyó al vuelco del ferry Herald of Free Enterprise (1987)?

- **A.** Una conversión errónea de datos en el sistema de navegación
- **B.** Una tarjeta que tapaba la luz de alarma de la válvula de lastre
- **C.** Un fallo de la soldadura entre la rampa Ro-Ro y el casco
- **D.** No había indicadores en el puente de si las puertas estaban cerradas

<details><summary>Solución</summary>

**D.** Es un fallo de la interfaz entre el sistema y el operador: el puente no tenía información sobre el estado de las puertas. El barco volcó en menos de 90 segundos.

</details>

### 35. En el accidente de Three Mile Island (1979), ¿qué falló en la interfaz con el operador?

- **A.** El software convirtió mal la velocidad de una bomba de refrigeración
- **B.** No existía ningún sensor de temperatura en el núcleo del reactor
- **C.** Una tarjeta tapaba la luz que indicaba el fallo de una válvula
- **D.** Una brida del circuito primario se soltó por un mal apriete

<details><summary>Solución</summary>

**C.** La información existía, pero el operador no la veía. Llevó a mejoras en instrumentación, entrenamiento, protocolos de emergencia y comunicación.

</details>

### 36. ¿Cuáles son los cuatro tipos «canónicos» de interfaces?

- **A.** Requisitos, definición, control y verificación
- **B.** Interna, externa, temporal y permanente
- **C.** Mecánica, eléctrica, software y humana
- **D.** Conexión física, flujo de energía, flujo de masa y flujo de información

<details><summary>Solución</summary>

**D.** Para identificarlas se pregunta qué cruza la frontera entre dos elementos. La lista mecánica, eléctrica, datos, software, fluida, térmica, humana y funcional es otra clasificación por ejemplos.

</details>

### 37. Un cable Ethernet, ¿a qué tipo canónico de interfaz pertenece?

- **A.** A varios: conexión física, energía eléctrica e información
- **B.** Solo a flujo de información, porque transmite datos
- **C.** Solo a conexión física, porque es un elemento enchufable
- **D.** A flujo de masa, porque circula una corriente por el cable

<details><summary>Solución</summary>

**A.** Una misma interfaz real puede pertenecer a varias categorías a la vez.

</details>

### 38. ¿Qué característica tienen normalmente las interfaces de flujo de masa?

- **A.** Son siempre bidireccionales y simétricas en la DSM
- **B.** No necesitan ninguna conexión física por debajo
- **C.** Tienen dirección, de la fuente al consumidor
- **D.** Solo transportan gases, nunca líquidos ni sólidos

<details><summary>Solución</summary>

**C.** Combustible, refrigerante, aire, gases de escape o incluso tóner: suelen tener una conexión física subyacente y dirección, por lo que no son simétricas en la DSM.

</details>

### 39. Al definir una interfaz de información, ¿qué hay que especificar además del dato que se transmite?

- **A.** El material del cable y el par de apriete de los conectores
- **B.** Solo el nombre de la variable, porque el resto lo decide cada equipo
- **C.** El coste del sensor y el nombre del suministrador de cada lado
- **D.** Significado, formato, unidades, frecuencia, dirección y comportamiento ante fallos

<details><summary>Solución</summary>

**D.** No basta con decir qué dato pasa: dos equipos pueden enviar «velocidad» en unidades o formatos distintos y fallar al integrarse.

</details>

### 40. ¿Por qué las interfaces externas suelen requerir un control especial?

- **A.** Porque no pueden documentarse en un ICD y se acuerdan de palabra
- **B.** Porque solo aparecen al final del ciclo de vida, durante la retirada
- **C.** Porque unen elementos bajo distintas responsabilidades de diseño, suministro u operación
- **D.** Porque siempre son interfaces de flujo de masa con fluidos peligrosos

<details><summary>Solución</summary>

**C.** Las internas conectan elementos dentro del sistema (sensor-controlador-actuador); las externas lo conectan con otros sistemas, usuarios o el entorno.

</details>

### 41. ¿Qué es la gestión de interfaces?

- **A.** Un proceso transversal que identifica, define, acuerda y controla las interfaces en todo el ciclo
- **B.** La prueba en la que se comprueba que el sistema sirve para la necesidad
- **C.** La tarea de cada suministrador de diseñar su equipo sin contar con los demás
- **D.** Una actividad puntual que se hace solo durante la integración final

<details><summary>Solución</summary>

**A.** Incluye identificar, definir, asignar responsables, documentar y acordar, controlar los cambios y verificarlas en la integración. Reduce incompatibilidades, retrabajos y riesgos.

</details>

### 42. ¿Qué documento define y controla cómo deben interactuar los dos lados de una interfaz?

- **A.** El IDD, Interface Definition Document
- **B.** El SRR, System Requirements Review
- **C.** El IRD, Interface Requirements Document
- **D.** El ICD, Interface Control Document

<details><summary>Solución</summary>

**D.** IRD = qué necesito; ICD = qué acordamos entre ambos lados (conexiones, protocolos, mensajes, unidades, tolerancias, estados y errores); IDD = cómo lo implemento.

</details>

### 43. ¿Qué describe el IDD (Interface Definition Document)?

- **A.** Qué necesita la interfaz: funciones, prestaciones y restricciones
- **B.** Cómo implementa un producto concreto su lado de la interfaz
- **C.** Lo que acuerdan ambos lados sobre mensajes, unidades y tolerancias
- **D.** La lista de stakeholders que participan en la definición del sistema

<details><summary>Solución</summary>

**B.** El IRD recoge los requisitos de la interfaz, el ICD el acuerdo entre ambos lados y el IDD la implementación de un lado.

</details>

### 44. ¿Qué es la integración según el bloque?

- **A.** Ensamblar progresivamente los elementos y comprobar que funcionan juntos
- **B.** Convertir el diseño en algo real fabricando, comprando o reutilizando
- **C.** Entregar el sistema terminado al cliente o al entorno de operación
- **D.** Comprobar que el sistema terminado sirve para la necesidad prevista

<details><summary>Solución</summary>

**A.** Integrar no es solo conectar: se ensamblan subsistemas, se conectan flujos y se configura el software según la arquitectura y las interfaces, probando para detectar incompatibilidades.

</details>


---

## B8 · Verificación, validación y riesgos

### 45. ¿Qué pregunta responde la verificación?

- **A.** ¿Hemos construido bien el sistema?
- **B.** ¿Hemos construido el sistema adecuado para el usuario?
- **C.** ¿Responde el sistema a la necesidad real del stakeholder?
- **D.** ¿Es rentable el sistema a lo largo de todo su ciclo de vida?

<details><summary>Solución</summary>

**A.** Verificar es comprobar que el sistema cumple los requisitos especificados; validar es comprobar que satisface la necesidad real y el uso previsto.

</details>

### 46. Según el bloque, el bucle de validación mira hacia:

- **A.** El interior del desarrollo y sus especificaciones
- **B.** La necesidad del stakeholder
- **C.** La consistencia interna del modelo de diseño
- **D.** Los costes de fabricación de cada componente

<details><summary>Solución</summary>

**B.** El bucle de verificación mira hacia dentro del desarrollo (requisitos, modelo, solución); el de validación, hacia fuera, a la necesidad y la función prevista.

</details>

### 47. ¿Qué obliga a decidir la matriz de verificación para cada requisito?

- **A.** Cómo, cuándo, dónde y quién demostrará que se cumple
- **B.** Qué alternativa de concepto cumple mejor el requisito
- **C.** Qué stakeholder propuso el requisito y con qué prioridad
- **D.** Cuánto pesa cada requisito en la suma ponderada final

<details><summary>Solución</summary>

**A.** Sus columnas son requisito, elemento, criterio, método, dónde, fase, responsable y resultado (p. ej. REQ-025 velocidad ≥ 15 kn, prueba en pruebas de mar).

</details>

### 48. Comprobar pesando el dron completo que su masa es ≤ 8 kg es un ejemplo de verificación por:

- **A.** Prueba
- **B.** Demostración
- **C.** Inspección
- **D.** Análisis

<details><summary>Solución</summary>

**C.** La inspección es una comprobación directa sin necesidad de operar el sistema (equipo correcto, dimensiones, masa).

</details>

### 49. Comprobar mediante cálculo o simulación que la estructura soporta 3 veces la carga máxima es verificación por:

- **A.** Análisis
- **B.** Prueba
- **C.** Demostración
- **D.** Inspección

<details><summary>Solución</summary>

**A.** El análisis usa cálculos, modelos, simulaciones o datos; es útil cuando el presupuesto no permite resolverlo todo con pruebas físicas.

</details>

### 50. ¿Qué diferencia hay entre demostración y prueba?

- **A.** La demostración enseña que funciona; la prueba mide cuánto, cómo y en qué condiciones
- **B.** La demostración solo usa simulaciones; la prueba solo usa inspección visual del equipo
- **C.** Son sinónimos: las dos miden prestaciones en condiciones controladas y repetibles
- **D.** La demostración la hace el cliente y la prueba siempre la hace el suministrador

<details><summary>Solución</summary>

**A.** Demostración: «mira, funciona» (despegue vertical). Prueba: se somete al sistema a condiciones definidas y se miden resultados (velocidad ≥ 50 km/h).

</details>

### 51. Una patrullera alcanza 26,1 kn en pruebas (requisito ≥ 25 kn), pero la misión exige interceptar embarcaciones que van a 30 kn. ¿Qué ocurre?

- **A.** Está validado, pero el requisito no está verificado
- **B.** Está verificado y validado, porque supera el requisito
- **C.** Está verificado, pero la capacidad no está validada
- **D.** No está verificado ni validado, porque falló la prueba

<details><summary>Solución</summary>

**C.** Que se cumplan todos los requisitos no garantiza que el sistema sirva: el requisito puede estar mal especificado.

</details>

### 52. Las pruebas de mar, la experiencia de estabilidad y la revisión pre-entrega se presentan en el bloque como ejemplos de:

- **A.** Gestión de interfaces entre subcontratas
- **B.** Validación en ingeniería naval
- **C.** Análisis de riesgos cualitativo del astillero
- **D.** Verificación durante el diseño, como las pruebas en canal

<details><summary>Solución</summary>

**B.** La verificación naval incluye pruebas en canal, estudios de estabilidad, FEM e inspección de construcción; la validación, las pruebas de mar y la pre-entrega.

</details>

### 53. ¿Qué diferencia hay entre un riesgo y un problema?

- **A.** No hay diferencia: los dos se gestionan en el registro de incidencias
- **B.** El riesgo es externo al proyecto; el problema siempre es técnico
- **C.** El riesgo afecta al coste; el problema afecta solo a las prestaciones
- **D.** El riesgo podría ocurrir; el problema ya ha ocurrido

<details><summary>Solución</summary>

**D.** Un riesgo es un evento incierto que, si ocurre, afecta a los objetivos; se caracteriza por probabilidad e impacto (riesgo = P × I).

</details>

### 54. ¿Qué estructura propone el bloque para formular un riesgo?

- **A.** Debido a [causa], podría ocurrir [evento], provocando [consecuencia]
- **B.** Si [consecuencia], entonces [probabilidad] por [impacto] es el nivel
- **C.** [Responsable] debe evitar [evento] antes de la fecha de [hito]
- **D.** [Evento] ha ocurrido en [fase] y ha costado [importe] al proyecto

<details><summary>Solución</summary>

**A.** Todo riesgo combina causa, evento, consecuencia y su probabilidad e impacto.

</details>

### 55. ¿Qué diferencia hay entre el Plan de Gestión de Riesgos y el Registro de Riesgos?

- **A.** El plan solo se usa en la oferta; el registro solo durante las pruebas de mar
- **B.** El plan lo redacta el cliente; el registro lo redacta cada suministrador
- **C.** El plan fija las reglas del juego; el registro recoge los riesgos concretos
- **D.** El plan recoge los riesgos concretos; el registro fija los criterios de evaluación

<details><summary>Solución</summary>

**C.** El plan define criterios de evaluación, tolerancia, responsabilidades, acciones, seguimiento y comunicación.

</details>

### 56. Con la escala del ejercicio (P e I de 1 a 4), un riesgo con P = 3 e I = 4 tiene un nivel de:

- **A.** 7, tolerable
- **B.** 9, significativo
- **C.** 12, significativo
- **D.** 12, inaceptable

<details><summary>Solución</summary>

**D.** Nivel = P × I = 12. Clasificación: 1-3 insignificante, 4-6 tolerable, 8-9 significativo, 12-16 inaceptable.

</details>

### 57. ¿Cuál de estas medidas reduce sobre todo el IMPACTO de un riesgo, no su probabilidad?

- **A.** Construir prototipos antes de fabricar
- **B.** Aumentar el control de las interfaces
- **C.** Hacer pruebas tempranas de integración
- **D.** Instalar redundancia o sistemas de respaldo

<details><summary>Solución</summary>

**D.** Reducen el impacto: redundancia, respaldo, proveedor alternativo, márgenes, planes de contingencia, diseño tolerante a fallos. Las otras reducen la probabilidad.

</details>

### 58. Tras pruebas HIL tempranas, un riesgo pasa de P = 3, I = 4 a P = 2, I = 4. ¿Qué se puede afirmar?

- **A.** El riesgo queda eliminado y puede cerrarse en el registro
- **B.** Se ha reducido el impacto y el riesgo residual es 6
- **C.** El riesgo residual es 8, así que el proyecto puede continuar sin más
- **D.** Se ha reducido la probabilidad y el riesgo residual es 8

<details><summary>Solución</summary>

**D.** Residual = 2 × 4 = 8 (significativo). Si con eso se puede seguir no lo dice la matriz: depende de los criterios del Plan de Gestión de Riesgos.

</details>

### 59. ¿Cuáles son las cuatro acciones del seguimiento y control de riesgos?

- **A.** Inspeccionar, analizar, demostrar y probar
- **B.** Monitorizar, revisar las medidas, actuar y actualizar
- **C.** Planificar, delegar, auditar y certificar
- **D.** Identificar, evaluar, aceptar y cerrar

<details><summary>Solución</summary>

**B.** Gestionar un riesgo no termina al decidir una medida: hay que comprobar si funciona, cerrar riesgos, incorporar nuevos y comunicar cambios.

</details>


---

## B9 · Transición, operación y fin de vida

### 60. Según el bloque, ¿qué engloba la transición?

- **A.** Definición de requisitos, arquitectura y diseño detallado
- **B.** Desactivación, desmantelamiento y reciclaje del sistema
- **C.** Entrega, formación, documentación, aceptación y puesta en servicio
- **D.** Explotación, mantenimiento, repuestos y actualizaciones

<details><summary>Solución</summary>

**C.** La operación incluye explotación, mantenimiento, repuestos y modificaciones; la retirada, desactivación, desmantelamiento y eliminación o reciclaje.

</details>

### 61. ¿Qué se pide en el proceso de entrega respecto a los modos de operación?

- **A.** Copiarlos del sistema anterior sin revisarlos con el usuario
- **B.** Definir solo los modos normales, porque los anormales no son previsibles
- **C.** Dejarlos abiertos para que el operador los defina después en servicio
- **D.** Definirlos y documentar cómo actuar en condiciones normales y anormales

<details><summary>Solución</summary>

**D.** Hay que «imaginar lo posible y lo imposible» y diseñar para facilitar la operación, en concurrencia con el ALI.

</details>

### 62. ¿Qué busca el Apoyo Logístico Integrado (ALI, «Design for Support»)?

- **A.** Organizar el transporte del sistema hasta el cliente en la entrega
- **B.** Reducir al mínimo el precio de compra del sistema en la oferta
- **C.** Garantizar que el sistema se diseñe sin tener en cuenta el mantenimiento
- **D.** Que el sistema pueda operar y mantenerse toda su vida a un coste sostenible

<details><summary>Solución</summary>

**D.** La sostenibilidad del sistema se diseña desde el principio: no basta con que funcione, tiene que poder mantenerse.

</details>

### 63. ¿Cuáles son los tres objetivos del ALI según el bloque?

- **A.** Verificación, validación y transición
- **B.** Coste, plazo y prestaciones
- **C.** Seguridad, calidad y normativa
- **D.** Disponibilidad, fiabilidad y mantenibilidad

<details><summary>Solución</summary>

**D.** Disponible cuando se necesita, que funcione el tiempo esperado y que se recupere rápido ante un fallo.

</details>

### 64. ¿Qué es la mantenibilidad en el contexto del ALI?

- **A.** Que el sistema pueda recuperarse rápidamente cuando aparece un fallo
- **B.** Que el sistema funcione sin fallar durante el tiempo esperado
- **C.** Que el sistema pueda desmontarse y reciclarse al final de su vida
- **D.** Que el sistema esté disponible en el momento en que se necesita

<details><summary>Solución</summary>

**A.** Disponibilidad = estar cuando se necesita; fiabilidad = funcionar el tiempo esperado; mantenibilidad = recuperarse rápido.

</details>

### 65. ¿Qué incluye el coste del ciclo de vida (LCC)?

- **A.** Solo los costes de diseño y de construcción del prototipo
- **B.** Adquisición, operación, soporte, modernización y retirada
- **C.** Solo el precio de compra y la garantía del astillero
- **D.** Adquisición y operación; el soporte se paga aparte del LCC

<details><summary>Solución</summary>

**B.** LCC = C_adquisición + C_operación + C_soporte + C_modernización + C_retirada: todo lo necesario durante la vida útil.

</details>

### 66. Según el bloque, en ALI el objetivo económico es:

- **A.** Disponer de la capacidad necesaria toda la vida a un coste razonable
- **B.** Minimizar el coste de compra aunque suba el de mantenimiento
- **C.** Retrasar todas las decisiones de soporte hasta la operación
- **D.** Maximizar el número de repuestos almacenados a bordo

<details><summary>Solución</summary>

**A.** Las decisiones de diseño condicionan el coste futuro: el LCC es una herramienta de decisión de diseño.

</details>

### 67. ¿Qué es la OTACV citada en el bloque?

- **A.** La Oficina Técnica de Apoyo al Ciclo de Vida de los submarinos
- **B.** Una herramienta PLM para gestionar la configuración del buque
- **C.** La Organización Técnica de Aceptación y Calidad de Verificación
- **D.** Un convenio internacional sobre reciclaje de buques de guerra

<details><summary>Solución</summary>

**A.** La forman DGAM, Armada, Navantia como autoridad técnica y otros suministradores; busca navegación segura, costes de sostenimiento optimizados y máxima disponibilidad.

</details>

### 68. ¿Qué es el IHM en el reciclaje de buques?

- **A.** El índice de horas de mantenimiento acumuladas por el buque
- **B.** El informe de homologación de la instalación de reciclaje
- **C.** El inventario de materiales peligrosos presentes a bordo
- **D.** El plan de hitos de desmantelamiento acordado con la IMO

<details><summary>Solución</summary>

**C.** Inventory of Hazardous Materials: permite conocer e identificar los materiales peligrosos del buque.

</details>

### 69. Sobre el Convenio de Hong Kong (IMO), ¿qué es correcto?

- **A.** España aún no se ha adherido y no le es de aplicación
- **B.** Se adoptó en 2009 y está en vigor desde el 26 de junio de 2025
- **C.** Solo regula las instalaciones de reciclaje, no el diseño del buque
- **D.** Se adoptó en 2013 y solo afecta a buques con bandera de la UE

<details><summary>Solución</summary>

**B.** Cubre diseño, construcción, operación, preparación para el reciclaje e instalaciones, con inspección y certificación. España se adhirió en 2021.

</details>

### 70. ¿Qué establece el Reglamento (UE) 1257/2013?

- **A.** La obligación de desguazar todos los buques con más de 25 años
- **B.** La prohibición total de reutilizar equipos de buques retirados
- **C.** El uso de instalaciones de reciclaje autorizadas para buques de bandera UE
- **D.** Los criterios de estabilidad de los buques en navegación

<details><summary>Solución</summary>

**C.** También pide gestionar los materiales peligrosos durante la vida del buque y mantiene una Lista Europea de instalaciones autorizadas.

</details>

### 71. ¿Qué significa el enfoque «cradle to grave» que destaca la IMO?

- **A.** Diseñar solo la fase de construcción, desde la grada hasta la botadura
- **B.** Hundir el buque al final de su vida para crear arrecifes artificiales
- **C.** Garantizar el buque desde la entrega hasta que acaba la garantía
- **D.** Considerar el buque desde su diseño hasta su reciclaje al final de la vida

<details><summary>Solución</summary>

**D.** Muchos materiales y equipos pueden reutilizarse o reciclarse; la retirada debe planificarse para proteger personas y medioambiente.

</details>


---

## B10 · Gestión del ciclo de vida

### 72. ¿Qué diferencia hay entre una review y un decision gate?

- **A.** La review aporta evidencias; el gate toma la decisión
- **B.** Son lo mismo: dos nombres para el mismo hito del calendario
- **C.** La review es informal y el gate es la única revisión documentada
- **D.** La review toma la decisión; el gate solo recoge la documentación

<details><summary>Solución</summary>

**A.** En el gate, con los resultados de la revisión, se decide continuar, continuar con acciones o no continuar.

</details>

### 73. Según el bloque, ¿cuándo avanza el desarrollo a la siguiente etapa?

- **A.** Cuando todas las disciplinas han terminado su diseño detallado
- **B.** Cuando se demuestra madurez suficiente para pasar a ella
- **C.** Cuando el cliente ha pagado el hito anterior del contrato
- **D.** Cuando se cumple la fecha prevista en el calendario inicial

<details><summary>Solución</summary>

**B.** Los hitos representan niveles de madurez, no simples fechas (caso F-110: la CDR prevista para 2020 se completó en 2022).

</details>

### 74. ¿Qué revisión confirma la necesidad de negocio y debe hacerse antes de desarrollar el concepto?

- **A.** SRR, System Requirement Review
- **B.** TRR, Test Readiness Review
- **C.** BRR, Business Requirement Review
- **D.** SAR, System Acceptance Review

<details><summary>Solución</summary>

**C.** La BRR evita «hacer el diseño perfecto del sistema equivocado»: confirma que los objetivos del sistema responden a los del negocio.

</details>

### 75. ¿Qué supone una SRR exitosa?

- **A.** Autoriza el comienzo de las pruebas de validación
- **B.** Congela los requisitos del programa
- **C.** Transfiere la propiedad del sistema al comprador
- **D.** Aprueba la línea base de diseño detallado

<details><summary>Solución</summary>

**B.** La SRR confirma los requisitos de alto nivel, su trazabilidad y viabilidad, y concreta las TPM.

</details>

### 76. ¿Qué evalúa la SDR/MDR (System/Mission Definition Review)?

- **A.** Si los medios y procedimientos de prueba están preparados
- **B.** Si la arquitectura responde a los requisitos y todos están asignados
- **C.** Si el personal y el material para producir están disponibles
- **D.** Si el producto entregado cumple las expectativas del cliente

<details><summary>Solución</summary>

**B.** Su pregunta es «¿la solución propuesta parece viable?»; su éxito permite pasar al diseño de la arquitectura y comenzar la adquisición.

</details>

### 77. ¿Qué aprueba una PDR exitosa?

- **A.** Los planes de producción y el comienzo de la fabricación
- **B.** La línea base de diseño, y autoriza el diseño final
- **C.** La aceptación final del sistema por parte del comprador
- **D.** La necesidad de negocio que justifica el proyecto

<details><summary>Solución</summary>

**B.** La PDR demuestra que el diseño preliminar cumple los requisitos con riesgo aceptable, con plan de riesgos e interfaces identificadas.

</details>

### 78. En la CDR, ¿qué debe ocurrir con los issues abiertos previamente?

- **A.** Estar cerrados o con plan de cierre dentro de calendario
- **B.** Trasladarse sin más a la fase de operación del sistema
- **C.** Ignorarse si no afectan al presupuesto aprobado
- **D.** Reabrirse para volver a discutir los requisitos

<details><summary>Solución</summary>

**A.** La CDR aprueba las líneas de referencia de construcción, los planes de producción, verificación, integración y pruebas y los desarrollos de software.

</details>

### 79. ¿Qué comprueba la PRR (Production Readiness Review)?

- **A.** Si los sistemas están listos para integrarse en el calendario fijado
- **B.** Si personas y material necesarios para producir están disponibles
- **C.** Si los medios y procedimientos para las pruebas están disponibles
- **D.** Si los objetivos del sistema responden a los del negocio

<details><summary>Solución</summary>

**B.** PRR y SIR son revisiones distintas: la SIR asegura que los sistemas están listos para integrarse, con planes y procedimientos.

</details>

### 80. ¿Qué asegura la TRR (Test Readiness Review)?

- **A.** Que la arquitectura asigna todos los requisitos a funciones
- **B.** Que el comprador acepta el producto y comienza la garantía
- **C.** Que el diseño está maduro para fabricar a escala real
- **D.** Que elementos, instalaciones, procedimientos y personal de prueba están listos

<details><summary>Solución</summary>

**D.** También verifica los procedimientos de captura y evaluación de datos; superarla permite empezar las pruebas de validación.

</details>

### 81. ¿Por qué la SAR (System Acceptance Review) es especialmente importante?

- **A.** Porque conlleva la transferencia de propiedad al comprador
- **B.** Porque autoriza a cortar acero y comenzar la construcción
- **C.** Porque es la primera revisión y define la necesidad de negocio
- **D.** Porque congela los requisitos antes de diseñar la arquitectura

<details><summary>Solución</summary>

**A.** Implica pagos, comienzo de la garantía, liberación de avales, etc. Revisa que se hayan superado todas las pruebas de validación acordadas.

</details>

### 82. ¿Qué enseña el caso de la F-110 en el bloque?

- **A.** Que la CDR debe hacerse siempre antes de la SRR
- **B.** Que los hitos son niveles de madurez, no simples fechas
- **C.** Que la CDR puede omitirse en buques de guerra
- **D.** Que retrasar una revisión elimina los riesgos del programa

<details><summary>Solución</summary>

**B.** La CDR, prevista para finales de 2020, pasó a 2022 y se completó entonces: se avanza cuando hay madurez.

</details>

### 83. ¿Qué es un PLM (Product Lifecycle Management)?

- **A.** Un programa de cálculo estructural por elementos finitos del buque
- **B.** Gestión de la evolución y madurez de toda la información del producto en su ciclo
- **C.** Un método multicriterio para seleccionar el concepto de diseño
- **D.** El plan de mantenimiento preventivo que se entrega con el buque

<details><summary>Solución</summary>

**B.** Da acceso controlado a la información y su configuración, controla quién accede y mantiene la trazabilidad. Ejemplos: TeamCenter, Windchill, Enovia.

</details>

### 84. Según el bloque, ¿cuál es el verdadero problema que resuelve un PLM?

- **A.** Sustituir a las herramientas CAD/CAE por un solo programa
- **B.** Generar más información técnica en menos tiempo
- **C.** Eliminar la necesidad de revisiones formales del diseño
- **D.** Mantener la información coherente y controlada en todo el ciclo

<details><summary>Solución</summary>

**D.** Hay muchos sistemas, proveedores, miles de requisitos y versiones: el problema no es generar información sino mantenerla coherente.

</details>

### 85. ¿Qué es el hilo digital?

- **A.** La firma electrónica con la que se aprueba la SAR
- **B.** El cableado de datos que une los equipos de a bordo
- **C.** La conexión trazable de la información del sistema a lo largo de su ciclo
- **D.** El registro de llamadas entre astillero y suministradores

<details><summary>Solución</summary>

**C.** El PLM mantiene ese hilo, enlazando requisitos, modelos, configuración y cambios.

</details>

### 86. Según el bloque, ¿qué ocurre si los datos del PLM son incorrectos?

- **A.** Que solo afecta a la documentación, no al diseño
- **B.** Que el PLM los corrige automáticamente
- **C.** Que se toman decisiones incorrectas
- **D.** Que la herramienta impide aprobar cualquier cambio

<details><summary>Solución</summary>

**C.** El reto del PLM no es solo tecnológico: requiere información de calidad, disciplina, responsabilidades claras e integración con CAD/CAE, ERP y producción.

</details>


---

## B11 · Adaptación de la ingeniería de sistemas (tailoring)

### 87. ¿Qué es el tailoring en ingeniería de sistemas?

- **A.** Adaptar procesos, actividades y documentación al proyecto manteniendo el rigor
- **B.** Copiar el proceso de un proyecto anterior de tamaño parecido
- **C.** Aplicar todos los procesos de la norma en todos los proyectos por igual
- **D.** Eliminar los procesos de ingeniería de sistemas que retrasan el proyecto

<details><summary>Solución</summary>

**A.** Adaptar no significa eliminar rigor, sino aplicar el rigor adecuado al contexto.

</details>

### 88. ¿Qué norma de ingeniería de sistemas cubre procesos y etapas del ciclo de vida y sirve de marco para el tailoring?

- **A.** ISO 9001
- **B.** IEC 61508
- **C.** ISO 14001
- **D.** ISO/IEC/IEEE 15288

<details><summary>Solución</summary>

**D.** La ISO/IEC/IEEE 15288 es el estándar de procesos del ciclo de vida de sistemas citado en el bloque.

</details>

### 89. ¿Qué diferencia hay entre el tailoring a nivel de organización y a nivel de proyecto?

- **A.** Solo existe el de proyecto; la organización siempre aplica la norma sin cambios
- **B.** La organización adapta cada proyecto; el proyecto adapta las normas internacionales
- **C.** El de organización lo decide el cliente; el de proyecto, cada subcontratista
- **D.** La organización adapta normas externas a sus procesos; el proyecto adapta esos procesos a sus necesidades

<details><summary>Solución</summary>

**D.** La organización define el marco común (estándares, procesos, plantillas); el proyecto lo adapta según complejidad, criticidad, riesgo, duración y recursos.

</details>

### 90. ¿Cuánta ingeniería de sistemas hay que aplicar según el bloque?

- **A.** La máxima posible en todos los casos, por seguridad
- **B.** Tanta como requieran el riesgo y la complejidad del proyecto
- **C.** La misma cantidad en todos los proyectos de la empresa
- **D.** La mínima que pida el contrato, para ahorrar coste

<details><summary>Solución</summary>

**B.** Muy poco rigor trae errores, retrabajos y problemas de integración; demasiado, burocracia, coste y tiempo.

</details>

### 91. ¿Qué consecuencia tiene aplicar demasiado rigor?

- **A.** Pérdida de trazabilidad de los requisitos del sistema
- **B.** Menos esfuerzo inicial y más retrabajos posteriores
- **C.** Más errores de integración y riesgos sin detectar
- **D.** Exceso de documentación, coste, tiempo y burocracia

<details><summary>Solución</summary>

**D.** Los errores, retrabajos y riesgos no detectados son consecuencia de aplicar muy poco rigor.

</details>

### 92. ¿Cuál de estos factores aumenta el rigor necesario?

- **A.** Que haya tecnologías nuevas y requisitos inmaduros
- **B.** Que las consecuencias de un fallo sean poco importantes
- **C.** Que intervenga una sola organización con pocos interfaces
- **D.** Que el proyecto repita un diseño ya probado y sencillo

<details><summary>Solución</summary>

**A.** Aumentan el rigor: complejidad, criticidad, riesgo e incertidumbre, número de stakeholders y requisitos regulatorios o contractuales.

</details>

### 93. ¿Cuál es un error habitual al hacer tailoring?

- **A.** Justificar cada adaptación y obtener su aprobación
- **B.** Confundir menos documentación con menos rigor
- **C.** Involucrar a los stakeholders en la decisión de adaptar
- **D.** Revisar la adaptación si cambian los riesgos del proyecto

<details><summary>Solución</summary>

**B.** Otros errores: copiar el tailoring de otro proyecto, aplicarlo todo «por si acaso», eliminar actividades solo para ahorrar tiempo o decidir sin los stakeholders.

</details>

### 94. Al hacer tailoring, ¿qué se hace con las adaptaciones?

- **A.** Aplicarlas sin documentar, porque son decisiones internas del equipo
- **B.** Justificarlas, aprobarlas y revisarlas si cambian las circunstancias
- **C.** Fijarlas al principio y no volver a revisarlas durante el proyecto
- **D.** Delegarlas en el suministrador principal sin aprobación del cliente

<details><summary>Solución</summary>

**B.** El tailoring no elimina actividades arbitrariamente: adapta el esfuerzo manteniendo los resultados necesarios.

</details>

### 95. ¿Qué elementos pueden adaptarse con el tailoring?

- **A.** Solo la documentación; los procesos y revisiones son fijos
- **B.** Los requisitos del cliente, para reducir el alcance del contrato
- **C.** Procesos, actividades, reviews, documentación, métodos y herramientas
- **D.** Solo las herramientas informáticas que usa el equipo

<details><summary>Solución</summary>

**C.** Se adapta cómo se hace la ingeniería, no lo que el sistema debe cumplir.

</details>

### 96. ¿Qué relación resume el bloque sobre el grado de tailoring?

- **A.** Más complejidad → menos rigor, para no retrasar el proyecto
- **B.** Más stakeholders → menos revisiones, para simplificar la gestión
- **C.** Más normativa aplicable → menos evidencias, porque ya está regulado
- **D.** Más complejidad, criticidad y riesgo → más rigor y formalidad

<details><summary>Solución</summary>

**D.** El marco de IS es común, pero debe adaptarse a la complejidad, criticidad y riesgo de cada proyecto (p. ej. una lancha frente a un submarino).

</details>
