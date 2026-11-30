# Resumen de ALI · Apoyo Logístico Integrado

Resumen para entender la asignatura desde cero, siguiendo los cuatro bloques de las presentaciones (curso 2026/27). Las páginas citadas son las del PDF, contando la portada como 1: «B3 p.25» es el bloque 3, página 25.

---

## La idea en 30 segundos

Un buque cuesta mucho al comprarlo, pero **cuesta mucho más mantenerlo funcionando 30 años**. El ALI es la disciplina que, **desde que se diseña el buque**, se pregunta: *¿cómo lo vamos a mantener, con qué repuestos, qué personal, qué herramientas, qué manuales y cuánto nos va a costar en toda su vida?*

El objetivo siempre es el mismo: **que el buque esté disponible cuando se necesita, con un coste razonable durante toda su vida.**

Todo lo demás de la asignatura es desarrollar esa idea:

| Bloque | De qué va, en una línea |
|---|---|
| B1 | Qué es el ALI y cómo se mide si funciona (RAMS) |
| B2 | Quién interviene, fases del ciclo de vida, los «elementos» del ALI y cómo se hace un plan de mantenimiento |
| B3 | Mantenimiento en serio: tipos, escalones, fiabilidad, tiempos de reparación y disponibilidad (con fórmulas) |
| B4 | Dinero (coste del ciclo de vida), normas y hacia dónde va el ALI |

---

## Bloque 1 · Qué es el ALI

### Definición (B1 pp.3–5)

- El ALI (en inglés **ILS**, *Integrated Logistics Support*) **no es «logística de almacén»**. Es una **disciplina de ingeniería de sistemas**.
- Abarca: mantenimiento, repuestos, documentación técnica, formación, personal, equipos de apoyo, instalaciones, transporte y coste del ciclo de vida.
- El resultado esperado **no es «tener repuestos»**, sino **disponibilidad operacional con coste aceptable**.
- El **plan de ALI** es el documento que reúne responsabilidades, hitos y entregables.
- La OTAN lo regula en la **ALP-10** (guía de ALI para programas multinacionales de armamento).
- Frase clave: **«Design for Support»** (diseñar pensando en cómo se va a mantener) en vez de **«Support the Design»** (apañarse luego con lo que se diseñó).

**Ejemplo que lo explica todo (B1 pp.6–7):** pones una bomba de refrigeración más barata pero en un sitio de difícil acceso. Ahorras un poco al comprar, pero **cada vez que haya que repararla** hará falta desmontar más cosas, tardar más y tener el buque parado más tiempo. Barato al principio, caro toda la vida.

**Caso del parque eólico (B1 pp.8–9):** convertidor A barato contra B un 8 % más caro pero modular y con autodiagnóstico. Compras prefiere A. El equipo de ALI prefiere B, porque en el mar cada avería exige técnicos, barco y buen tiempo, y mientras tanto el aerogenerador no produce. La Dirección pide decidir **mirando todo el ciclo de vida**.

### Ciclo de vida (B1 pp.10–13)

- Fases: **concepto → diseño → producción → operación → modernización → retirada**.
- El ALI **empieza cuando se definen los requisitos y la arquitectura**, no cuando el buque se rompe.
- **LSA** (*Logistic Support Analysis*): traduce los requisitos de la misión en requisitos de apoyo.
- Los **datos en servicio** (fallos reales, consumos, alarmas) **cierran el ciclo**: sirven para mejorar.
- Pregunta de clase: dos motores que cumplen la potencia. Si solo te encargas de entregar el buque, eliges el barato. Si tienes que operarlo 30 años, eliges el más fiable aunque cueste más. Es **coste de adquisición frente a coste del ciclo de vida**.

### Logística tradicional frente a ALI (B1 p.14)

| | Logística tradicional | ALI |
|---|---|---|
| Cuándo actúa | En la operación | Desde el concepto y el diseño |
| Qué le importa | Suministro, almacén, transporte | Disponibilidad, coste, seguridad |
| Qué mide | Entregas, stock | RAMS, LCC, tiempo de reparación |
| Ejemplo | Pedir el repuesto cuando falla | Prever acceso, repuesto, manual y formación antes de entregar |

### Tendencias (B1 pp.15–17)

Digitalización, **gemelo digital** (datos reales → simulación y predicción), mantenimiento predictivo, **MBSE + ILS** (modelos digitales desde el diseño), IA. Idea final: se pasa de **«mantener equipos»** a **«garantizar disponibilidad»**.

### RAMS: cómo se mide (B1 pp.18–20)

| Letra | Qué es | En cristiano | Ejemplo F110 |
|---|---|---|---|
| **R** · Reliability · Fiabilidad | Funcionar sin fallar en unas condiciones | ¿Cuánto aguanta sin romperse? | MTBF, misión de 30 días sin fallo |
| **A** · Availability · Disponibilidad | Estar disponible cuando se necesita | ¿Está listo cuando lo pido? | % del tiempo listo para zarpar, días al año operativos |
| **M** · Maintainability · Mantenibilidad | Facilidad y rapidez para repararlo | ¿Cuánto cuesta arreglarlo? | MTTR, % de tareas hechas a bordo |
| **S** · Safety · Seguridad | Sin daño inaceptable a personas o entorno | ¿Es peligroso? | Riesgo de incendio, de pérdida de propulsión |

**Lo importante es cómo se relacionan:**
- Más fiabilidad = menos fallos, **pero no necesariamente más disponibilidad** si cada reparación tarda mucho.
- **Disponibilidad = fiabilidad + mantenibilidad + apoyo logístico.**
- Un sistema **muy fiable pero difícil de reparar** puede estar **menos disponible** que otro que falla más pero se arregla en un momento.

---

## Bloque 2 · Contexto, ciclo de vida y elementos del ALI

### Militar frente a civil (B2 pp.3–12)

El objetivo es el mismo (**máxima disponibilidad optimizando recursos**), pero cambian las prioridades:

| Militar | Civil |
|---|---|
| Éxito de la misión | Rentabilidad del negocio |
| Capacidad de combate, supervivencia | Capacidad productiva, eficiencia |
| Seguridad nacional | Competitividad |
| El coste suele pasar a segundo plano | La disponibilidad se compara con lo que cuesta (coste-beneficio) |
| Fragata lista para salir en **48 h** | A una naviera le puede bastar un **97 %**: el 99,9 % no compensa |

Una naviera y una marina pueden pedir ambas un 95 %: **la cifra es la misma, pero no los motivos ni el riesgo que aceptan**.

### Stakeholders: los implicados (B2 pp.6–9)

Un stakeholder es **cualquiera que influye en el sistema o se ve afectado por él** durante su vida.

| Tipo | Quiénes | Qué les preocupa |
|---|---|---|
| Estratégicos | Ministerio, Armada, naviera | Capacidad, coste total, retorno de la inversión |
| Operativos | Tripulación, operadores | ¿Funciona cuando lo necesito? ¿Es seguro y fácil de usar? |
| De mantenimiento | Mantenedores | Accesibilidad, tiempo de reparación, herramientas, formación |
| Logísticos | Repuestos, almacenes, transporte | Menos esperas y menos coste de sostenimiento |
| Industriales | Astillero, fabricantes | Cumplir requisitos, coste, plazo |

Ejemplo del grupo electrógeno: el diseñador quiere el más potente, el financiero el más barato y el de mantenimiento el más fácil de mantener. **Todos tienen razón desde su punto de vista**; el ALI busca **lo mejor para el sistema completo y toda su vida**.

### Dónde está el dinero (B2 p.13)

- Diseño y construcción: **20-30 %** del coste total.
- Operación y mantenimiento: **70-80 %**.
- Por eso las decisiones del diseño condicionan casi todo el gasto posterior.

### Fases del ciclo de vida del buque (B2 p.14)

1. **Concepto:** necesidades operativas (alcance, velocidad, dotación, disponibilidad).
2. **Diseño:** donde el ALI **rinde más**. Se hacen los análisis de fiabilidad y mantenibilidad, FMECA, LORA y RCM.
3. **Construcción e integración:** se generan manuales, catálogos, datos logísticos y material de formación.
4. **Operación:** la fase **más larga** (30 o más de 50 años). Repuestos, formación, soporte técnico.
5. **Modernización:** nuevos radares, sensores, software…
6. **Retirada:** desmilitarización, gestión ambiental y reciclaje.

### Los elementos del ALI (TILS) (B2 p.15)

Son las «piezas» que hacen falta para sostener un sistema. **Apréndete la lista**:

| Elemento (nombre militar en español) | En inglés |
|---|---|
| Plan de mantenimiento | Maintenance Planning |
| Apoyo al **abastecimiento** (en civil: «al suministro») | Supply Support |
| Personal | Manpower and Personnel |
| Formación y adiestramiento | Training and Training Support |
| Documentación técnica | Technical Documentation |
| Equipos de apoyo y ensayo | Support and Test Equipment (S&TE) |
| Instalaciones | Facilities |
| Embalaje, manipulación, almacenamiento y transporte | **PHST** |
| Apoyo a los recursos informáticos | **CRS** (Computer Resources Support) |

Los nombres clásicos vienen de **MIL-STD-1388 y la OTAN**.

### Del diseño al plan de mantenimiento (B2 pp.16–23)

El plan de mantenimiento dice **qué hacer, cuándo, quién, con qué recursos y cómo se registra**. Se obtiene en cuatro pasos:

```
FMECA  →  RCM  →  Tareas  →  Plan de mantenimiento
¿qué puede fallar   ¿qué hacemos    ¿qué hay      ¿cuándo y
 y qué pasa?         con ese fallo?   que hacer?    quién?
```

- **FMECA** (*análisis de modos, efectos y criticidad de fallos*). Pregunta: **¿qué pasa si esto falla?** Para cada pieza anota:
  - **Modo de fallo:** *cómo* falla (desgaste excesivo).
  - **Causa:** *por qué* falla (lubricación insuficiente).
  - **Efecto:** *qué provoca* (vibraciones → parada de la bomba).
  - **Criticidad:** a partir de la severidad y la ocurrencia.
- **RCM** (*mantenimiento centrado en la fiabilidad*). Pregunta: **¿hay alguna acción que prevenga o detecte este fallo?** Puede decidir:
  - preventivo por tiempo;
  - por condición;
  - inspección funcional;
  - rediseño;
  - **run-to-failure** (dejar que falle).

| Fallo | Decisión RCM | Tarea | Plan |
|---|---|---|---|
| Desgaste del rodamiento | Sustituir cada X horas | Cambiar el rodamiento | Cada 5.000 h |
| Bomba que pierde rendimiento | Vigilar las vibraciones | Análisis de vibraciones | Cada 3 meses |
| Tarjeta electrónica (fallo aleatorio) | Run-to-failure | Sustituirla tras el fallo | **Tener un repuesto en el almacén** |

Ojo: run-to-failure **no es «no hacer nada»**: hay que tener el repuesto preparado.

---

## Bloque 3 · Mantenimiento, fiabilidad y disponibilidad

Es el bloque más largo y el que tiene **fórmulas**.

### Vocabulario (B3 pp.4–5)

- **Degradación → defecto (fault) → fallo (failure).** La degradación es el deterioro progresivo; el defecto, una condición anormal que *puede* acabar en fallo; el fallo, que ya no cumple su función.
- **Reparación:** quita un problema concreto. **Restauración:** devuelve el equipo a su nivel de prestaciones.
- **MTBF:** tiempo medio *entre* fallos (equipos **reparables**).
- **MTTF:** tiempo medio *hasta* el fallo (equipos **no reparables**: fusibles, bombillas, filtros).
- **MTTR:** tiempo medio de reparación.

### Tipos de mantenimiento (B3 pp.6–9)

| Tipo | Cuándo se actúa | A favor | En contra |
|---|---|---|---|
| **Correctivo** | Después de la avería | Sin planificar, barato al principio | Paradas inesperadas, daños secundarios |
| **Preventivo** | Por calendario, horas, km o ciclos | Menos averías, logística planificable | Cambias piezas que aún servían |
| **Predictivo** (por condición) | Cuando las mediciones indican degradación | Menos intervenciones inútiles, aprovecha la vida de las piezas | Necesita sensores y análisis de datos |
| **Run to failure** | Se deja fallar a propósito | Para cosas baratas y no críticas | — |

Técnicas predictivas: análisis de vibraciones, termografía, ultrasonidos y análisis de aceite.

**La trampa típica:** «cada seis meses se analiza el aceite del reductor» es **predictivo**, aunque sea periódico, porque se **mide el estado** del equipo. «Cada 1.000 h se cambia el filtro» es **preventivo**: se cambia sin mirar cómo está.

La tendencia es pasar del preventivo al **predictivo e incluso prescriptivo**, con sensores, IA y gemelo digital.

### Escalones de mantenimiento (B3 pp.10–14)

| Escalón | Dónde | Quién | Ejemplos |
|---|---|---|---|
| **1.º Organizativo** (O-Level) | A bordo | La dotación | Inspecciones, limpieza, lubricación, cambiar una lámpara o un filtro |
| **2.º Intermedio** (I-Level) | Talleres de base, unidades de apoyo, o **in situ** con técnicos especializados | Técnicos de la organización, del astillero o contratados | Diagnóstico, reparar una bomba, calibrar instrumentos, cambiar módulos |
| **3.º Depósito** (D-Level) | Arsenal, astillero o **fábrica** | Especialistas industriales | Grandes reparaciones, reconstrucción, modernización |

Ejemplos de los apuntes:
- Técnicos del fabricante que **vienen** a reparar donde está el equipo: **2.º escalón**.
- Aerolíneas que **mandan** los motores al fabricante: **3.er escalón**.
- En los controles de otros años: una avería en el estator del generador se repara en el **2.º o 3.er escalón, con personal y medios del fabricante**.

### Fiabilidad (B3 pp.15–21)

**Fiabilidad** es la **probabilidad** de que un equipo haga **su función** durante **un tiempo** y en **unas condiciones** concretas. Esos son sus cuatro elementos.

- Es una probabilidad, no una garantía: «un 95 % de que funcione».
- Depende de la función: una bomba contraincendios que gira pero no da el caudal **ha fallado** (fallo funcional).
- Depende de las condiciones: puede ser fiable en puerto y no con mar gruesa.

**Modo, causa y efecto de un fallo (B3 p.17):** el modo es *cómo* falla (no arranca); la causa, *por qué* (corrosión); el efecto, *qué consecuencia tiene*.

**Fallos aleatorios frente a sistemáticos (B3 p.18):**
- **Aleatorios:** impredecibles, como la rotura de un rodamiento o la fatiga. Se modelan con probabilidades.
- **Sistemáticos:** vienen de un error de diseño, de fabricación, de software o de procedimiento. **No dependen del tiempo**, sino del defecto.

**Curva de la bañera (B3 p.19):** la tasa de fallos a lo largo de la vida.
1. Al principio **baja**: van saliendo los defectos de fabricación y montaje.
2. Después se mantiene **constante**: vida útil, con fallos aleatorios.
3. Al final **sube**: desgaste, corrosión, fatiga, obsolescencia.

**Fórmulas (B3 p.20):**

| Fórmula | Ejemplo |
|---|---|
| **MTBF = 1 / λ** (λ = tasa de fallos, fallos/hora) | λ = 0,0001 → MTBF = 10.000 h |
| **R(t) = e^(−λt) = e^(−t/MTBF)** | λ = 0,0001; t = 1.000 h → R = e^(−0,1) ≈ **0,905** (90,5 %) |
| **En serie: R = R₁ × R₂ × … × Rₙ** | 0,98 × 0,99 × 0,97 ≈ **0,941** |

En serie, **basta que falle uno** para que falle todo. Cuantos más elementos en serie, **menos fiable** es el sistema.

**Redundancia (B3 p.21):**
- **Activa:** los dos equipos funcionan a la vez, como dos bombas en paralelo. Respuesta inmediata, pero más desgaste.
- **En espera (standby):** uno parado hasta que falla el otro, como un generador de emergencia. Menos desgaste, pero **tiene que arrancar bien** cuando hace falta.

### Mantenibilidad y tiempos de parada (B3 pp.24–27)

**Mantenibilidad** es la probabilidad de **reparar** el sistema en un tiempo dado con los recursos previstos. La fiabilidad intenta **evitar** fallos; la mantenibilidad, **reparar rápido** cuando ocurren.

Los tres tiempos que hay que saber distinguir:

| Sigla | Qué es | Qué incluye |
|---|---|---|
| **MTTR** | Tiempo medio de reparación | Σ tiempos de reparación / nº de reparaciones |
| **MMT** | Tiempo de mantenimiento: el que **trabajan** realmente los mantenedores | Diagnóstico, desmontaje, reparación, montaje, ajustes, pruebas |
| **MDT** | Tiempo **total** fuera de servicio | **MDT = MMT + ADT + LDT** |

ADT = esperas administrativas (*Administrative Delay Time*). LDT = esperas logísticas (*Logistic Delay Time*), como esperar el repuesto o al técnico.

**Ejemplo de la bomba (B3 p.26):** diagnóstico 1 h, reparación 3 h, pruebas 1 h, esperar el repuesto 12 h y esperar al técnico 4 h.
- MMT = 1 + 3 + 1 = **5 h**: es lo que se trabajó.
- MDT = 5 + 12 + 4 = **21 h**: es lo que el buque estuvo parado.
- **Moraleja:** la bomba es fácil de reparar, pero pasa casi todo el tiempo parada **esperando**. La mantenibilidad mejora el MMT; **el apoyo logístico mejora el MDT**.

Ejemplo de MTTR: 20 reparaciones que suman 100 h dan **MTTR = 5 h**.

Qué mejora la mantenibilidad (B3 p.27):
- accesibilidad;
- modularidad (cambiar un módulo entero);
- autodiagnóstico y capacidad de detectar averías;
- estandarización (menos tipos de pieza: menos formación, menos repuestos, menos errores);
- buenas herramientas y documentación (**una mala documentación dispara el MTTR**);
- factores humanos (ergonomía, iluminación, espacio de trabajo, formación).

### Disponibilidad (B3 pp.28–31)

**Disponibilidad** es la probabilidad de que el equipo esté operativo **cuando se necesita**, o lo que es lo mismo, la fracción del tiempo en que está disponible.

```
A = MTBF / (MTBF + MDT)
```

Ejemplos:
- MTBF = 990 h y MDT = 10 h → A = 990/1.000 = **0,99**.
- Dos sistemas con el mismo MTBF (5.000 h), uno con MTTR de 5 h y otro de 25 h: está **más disponible el que se repara antes**.

Tres tipos de disponibilidad (B3 p.30):

| Tipo | Qué tiempos cuenta |
|---|---|
| **Inherente** | Solo el correctivo y el diseño. **Sin** preventivo ni esperas |
| **Alcanzada** (achieved) | Correctivo **+ preventivo**. Normalmente sin esperas |
| **Operacional** | **Todo**, esperas logísticas y administrativas incluidas: la realidad |

### Caso «Misión en 48 horas» (B3 pp.32–44)

Una bomba que se cambia en **4 horas de trabajo** acaba dejando el buque parado muchas más horas por culpa de la logística. **Cada evento corresponde a un elemento del ALI:**

| Evento | Qué pasa | Elemento ALI |
|---|---|---|
| 1 | ¿Se cambia la bomba a bordo (4 h) o se repara en el taller (20 h)? | Niveles de mantenimiento |
| 2 | No hay repuesto a bordo, pero sí en el almacén de la base | Repuestos |
| 3 | El GMAO dice que hay 1, pero en realidad hay 0 | Recursos informáticos y **calidad del dato** |
| 4 | Hay otra a 300 km: 12 h normal o 5 h urgente por 2.000 € | Transporte |
| 5 | Falta el equipo de alineación y vibraciones | Equipos de prueba y apoyo |
| 6 | Solo una persona está certificada y no estará en 10 h | Personal y formación |
| 7 | La bomba es de una versión nueva y el manual es de la vieja | Documentación y **gestión de configuración** |
| 8 | La grúa del muelle está averiada | Instalaciones |

**Moraleja:** la disponibilidad no depende solo de saber reparar. Hacen falta **los nueve factores** (B3 p.45):

1. niveles de mantenimiento;
2. tareas por nivel;
3. equipos de prueba;
4. repuestos;
5. personal y formación;
6. manuales;
7. transporte;
8. informática (GMAO);
9. instalaciones.

### Repuestos (B3 p.49)

- Sirven para **reducir el tiempo parado** (el LDT), **no para evitar fallos**.
- **Reparables**, como motores eléctricos o bombas, frente a **no reparables**, como fusibles o juntas.
- **Consumibles y pertrechos**, como lubricantes y grasas: se gastan y **no son repuestos reparables**.
- **Repuestos críticos** por misión (impiden operar), por coste (muy caros, como una turbina) o por logística (**difíciles de conseguir**).
- **Punto de reposición:** el nivel de stock que lanza un pedido nuevo para que llegue antes de quedarte a cero.
- Pocos repuestos te exponen a quedarte sin ellos; demasiados disparan los costes.

Otros conceptos del bloque:
- **IPB:** catálogo ilustrado de piezas.
- **GMAO:** el programa de gestión del mantenimiento, como SAP PM o Maximo.
- Un solo analizador para 20 sistemas puede crear un **cuello de botella**.

---

## Bloque 4 · Dinero, normas y futuro

### LCC: coste del ciclo de vida (B4 pp.3–11)

```
LCC = Adquisición + Operación + Apoyo + Modernización + Retirada
```

Es **todo** lo que cuesta el sistema desde que se compra hasta que se desguaza. El precio de compra es solo «la entrada».

**Ejemplo de la bomba A (B4 pp.5 y 11):** ¿cuesta 50.000 € o 405.000 €?
- **50.000 €** es lo que cuesta comprarla (adquisición).
- **≈ 320.000 €** es lo que cuesta usarla y mantenerla: operación y soporte, **O&S**.
- **405.000 €** es su **LCC**, el coste de toda su vida.

En el mismo ejemplo, la bomba B es 30.000 € más cara al comprarla, pero **125.000 € más barata** en toda su vida.

Conceptos relacionados:
- **SWBS** dice **dónde** está el coste dentro del buque: 100 casco, 200 propulsión, 300 planta eléctrica, 400 mando y vigilancia, 500 auxiliares, 600 habilitación.
- **CBS** dice **qué tipo** de coste es: adquisición, operación, mantenimiento, apoyo, modernización o retirada.
- **TCO** (*coste total de propiedad*) es como el LCC, pero añade **todos** los costes del propietario: infraestructuras, gestión de contratos e inventario, informática, personal indirecto…
- La norma del LCC es la **IEC 60300-3-3**.

### Inductores de coste (cost drivers) (B4 pp.12–13)

Un inductor de coste **no es un coste**: es una **variable que provoca costes**. Ejemplos: MTBF, MTTR, consumo, plazo de suministro, horas de uso, obsolescencia o dependencia de proveedores.

| Si… | …pasa esto | …y cuesta más en |
|---|---|---|
| El MTBF baja | Hay más fallos | Correctivos y repuestos |
| El MTTR sube | Las reparaciones son largas | Mano de obra e indisponibilidad |
| El repuesto tarda mucho (*long lead time*) | Hay más espera logística | Indisponibilidad |
| Hay obsolescencia | Hay que rediseñar | Modernización |

### Valor temporal del dinero (B4 pp.14–16)

Un euro hoy no vale lo mismo que un euro dentro de 10 años. Para comparar alternativas, todo se lleva **a dinero de hoy**:

```
PV = Cₜ / (1 + r)^t
```

Ejemplo: una revisión de 500.000 € dentro de 10 años, con r = 3 %, tiene un valor actual de 500.000 / 1,3439 ≈ **372.000 €**. **Se siguen pagando 500.000 €**; solo que hoy «equivalen» a 372.000 €.

### Ejercicio de las bombas (B4 pp.17–22)

Datos: 2.000 h/año durante 20 años = **40.000 h**; electricidad a 0,20 €/kWh; mantenedor a 60 €/h.

| | Bomba A | Bomba B | Cómo se calcula |
|---|---|---|---|
| Adquisición | 60.000 € | 90.000 € | Dato |
| Energía | 160.000 € | 120.000 € | kW × 40.000 h × 0,20 € |
| Nº de fallos | 8 | 4 | 40.000 / MTBF |
| Repuestos | 120.000 € | 80.000 € | Nº de fallos × precio del repuesto |
| Mano de obra | 4.800 € | 960 € | Nº de fallos × MTTR × 60 €/h |
| Grandes revisiones | 120.000 € (4 revisiones) | 80.000 € (2 revisiones) | Nº de revisiones × su coste |
| **LCC** | **464.800 €** | **370.960 €** | Suma |
| LCC en valor actual (3 %) | 355.922 € | 291.400 € | Actualizando cada coste |

B cuesta 30.000 € más al comprarla, pero ≈ 94.000 € menos en 20 años. Al actualizar al 3 %, la diferencia **baja** a ≈ 64.500 €, pero B sigue ganando.

### Incertidumbre (B4 pp.23–26)

- **Análisis de escenarios:** se cambian **varias** hipótesis a la vez, con un escenario optimista, uno probable y uno pesimista.
- **Análisis de sensibilidad:** se cambia **una variable cada vez** para ver cuál pesa más en el resultado. Por ejemplo: ¿y si el MTBF real es un 20 % menor?
- **El LCC no decide**: muestra las consecuencias económicas de cada opción para ayudar a decidir.

### Normas: «no existe una norma ALI» (B4 pp.27–49)

Hay **cuatro familias que se complementan**:

| Norma | Para qué sirve | Truco para recordarla |
|---|---|---|
| **SX000i** (de ASD y AIA) | **Organiza** todo: *define, tailor, coordinate, contract* | El «director de orquesta» |
| **S-Series** | **Procesos y datos** de cada parte del apoyo | Ver la tabla siguiente |
| **IEC 60300** | **Métodos** de dependabilidad: fiabilidad, LCC, RCM… | La «caja de métodos» |
| **ISO 55000 / 55001** | **Gestión de activos**: el punto de vista del propietario | Activo → flota → organización |

**S-Series**: la letra te da la pista.

| Especificación | Tema | Pregunta que responde |
|---|---|---|
| **S1000D** | **D**ocumentación (publicaciones técnicas) | ¿Qué información necesita el mantenedor? |
| **S2000M** | **M**aterial (repuestos) | ¿Qué piezas necesitamos? |
| **S3000L** | **L**SA (análisis de apoyo logístico) | ¿Qué necesita el sistema para poder ser apoyado? |
| **S4000P** | **P**reventivo | ¿Qué mantenimiento preventivo hacemos? |
| **S5000F** | **F**eedback (datos en servicio) | ¿Qué está pasando realmente? |
| **S6000T** | **T**raining (formación) | ¿Qué tiene que saber hacer el personal? |

**Hilo digital (B4 p.37):** S5000F detecta que la bomba falla cada 4.000 h en vez de cada 8.000 h → **S3000L** actualiza los datos de fiabilidad y de apoyo → S4000P revisa el preventivo → S2000M revisa los repuestos → S1000D actualiza los manuales.

**Partes de la IEC 60300 (B4 p.38):**

| Parte | Tema |
|---|---|
| -1 | Dependabilidad (documento cabecera de la familia) |
| **-3-3** | **LCC** |
| -3-10 | Mantenibilidad |
| **-3-11** | **RCM** |
| -3-12 | ILS |
| -3-14 | Soportabilidad |

**Del documento al dato (B4 p.36):** del manual completo se pasa a **módulos reutilizables**, y de la información duplicada a **una fuente común**.

### Tendencias (B4 pp.50–65)

- **De ILS a IPS** (*Integrated Product Support*): no es solo un cambio de nombre. Integra **el producto, su apoyo y todo su ciclo de vida**.
- **Hilo digital (digital thread):** conectar todos los datos del ciclo de vida. **Conectar aplicaciones no basta**: hacen falta identificadores comunes, configuración controlada, calidad del dato y gobernanza.
- **Del modelo al gemelo digital**:
  - **modelo digital:** una representación del sistema;
  - **sombra digital:** el modelo se actualiza con datos reales;
  - **gemelo digital:** datos reales + modelos + analítica para **decidir**.

  Un *dashboard* con datos de sensores **no es necesariamente** un gemelo digital.
- **IA:** sirve para **detectar** anomalías, **predecir** fallos, vida restante o demanda de repuestos, **optimizar** inventarios y planificación, y **asistir** en el diagnóstico y la búsqueda de documentación. Necesita datos, explicabilidad, trazabilidad y supervisión. **Una recomendación que no se puede rastrear no debe convertirse automáticamente en una decisión.**
- **Obsolescencia:** el buque dura 30-40 años y la electrónica mucho menos. Cuatro formas de responder:
  - **anticipar:** vigilar y tener un plan de obsolescencia;
  - **proteger:** compras de última oportunidad y stock estratégico;
  - **diversificar:** second sourcing y proveedores alternativos;
  - **diseñar:** arquitecturas abiertas y modularidad.
- **Soberanía logística:** no es fabricarlo todo uno mismo, sino **saber qué dependencias puedes aceptar**. ¿Eres autónomo si puedes comprar un equipo pero no repararlo?
- **Eficiencia frente a resiliencia:** stock mínimo y *just in time* (eficiente) frente a stock estratégico y proveedores alternativos (resiliente). Hay que equilibrar según la criticidad.
- **PBL** (*Performance-Based Logistics*): se paga por un **resultado**, por ejemplo una disponibilidad de al menos el 95 %, y no por horas ni por repuestos. Así al proveedor **le interesa que el equipo falle menos**. No consiste solo en pasarle el riesgo al proveedor.
- **El responsable de ALI** pasa de **medir actividades** a **medir resultados**.

---

## Chuleta final

**Fórmulas**

| Qué | Fórmula |
|---|---|
| MTBF | 1 / λ |
| Fiabilidad | R(t) = e^(−λt) = e^(−t/MTBF) |
| Serie | R = R₁ · R₂ · … · Rₙ |
| MTTR | Σ tiempos de reparación / nº de reparaciones |
| MDT | MMT + ADT + LDT |
| Disponibilidad | A = MTBF / (MTBF + MDT) |
| LCC | Adquisición + Operación + Apoyo + Modernización + Retirada |
| Valor actual | PV = Cₜ / (1 + r)^t |

**Lo que más se confunde**

- **MTBF** (reparables) frente a **MTTF** (no reparables).
- **MMT** (lo que se trabaja) frente a **MDT** (todo el tiempo parado, esperas incluidas).
- **Modo** (cómo falla) frente a **causa** (por qué) frente a **efecto** (qué provoca).
- **Predictivo** (mide el estado, aunque sea periódico) frente a **preventivo** (cambia por tiempo).
- Técnicos que **vienen** al equipo: **2.º escalón**. Equipo que **va** a fábrica: **3.er escalón**.
- **SWBS** (dónde) frente a **CBS** (qué coste).
- Inductor de coste (una variable) frente a coste (los euros).
- **Sensibilidad** (una variable cada vez) frente a **escenarios** (varias a la vez).
- **Apoyo al abastecimiento** (militar) frente a **apoyo al suministro** (civil).
- **Inherente** (sin preventivo ni esperas), **alcanzada** (con preventivo) y **operacional** (con todo).
- Más fiabilidad **no** significa automáticamente más disponibilidad.

Para practicar: el [test de la asignatura](../../test/test_interactivo.html), con 185 preguntas e historial de fallos.
