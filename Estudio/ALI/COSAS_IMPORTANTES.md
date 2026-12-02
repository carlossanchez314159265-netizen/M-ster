# Cosas importantes de ALI

Lo esencial de los cuatro temas para repasar antes del examen. Las páginas citadas son las del PDF de cada bloque, contando la portada como 1. Para la explicación completa, ver `RESUMEN.pdf`.

**La idea de toda la asignatura:** un buque cuesta mucho al comprarlo, pero mucho más mantenerlo funcionando 30 años. El ALI se ocupa, **desde el diseño**, de cómo se va a mantener (repuestos, personal, herramientas, manuales) y de cuánto costará en toda su vida. Su objetivo es **que el buque esté disponible cuando se necesita, con un coste razonable.**

---

## Tema 1 · Qué es el ALI y RAMS

**1. Definición**
- El ALI (ILS en inglés) **no es logística de almacén**: es una **disciplina de ingeniería de sistemas**.
- Su resultado no es «tener repuestos», sino **disponibilidad operacional con coste aceptable**.
- El **plan de ALI** reúne responsabilidades, hitos y entregables.
- La OTAN lo regula en la **ALP-10**.
- Frase clave: **«Design for Support»** (diseñar pensando en el mantenimiento), no «Support the Design».

**2. Cuándo empieza**
- El ALI empieza **cuando se definen los requisitos y la arquitectura**, no cuando el buque se rompe.
- Fases del ciclo de vida: **concepto → diseño → producción → operación → modernización → retirada**.
- El **LSA** traduce los requisitos de la misión en requisitos de apoyo.
- Los **datos en servicio** (fallos reales, consumos, alarmas) **cierran el ciclo** y sirven para mejorar.

**3. Barato al comprar, caro de mantener**
- Ejemplo: una bomba más barata en un sitio de difícil acceso. Cada reparación cuesta más horas y más tiempo parado.
- Ejemplo del parque eólico: Compras prefiere el convertidor barato; el equipo de ALI, el modular con autodiagnóstico; la Dirección pide decidir mirando el **ciclo de vida**.
- Ejemplo de los dos motores: si solo entregas el buque, eliges el barato; si lo operas 30 años, el fiable.

**4. Logística tradicional frente a ALI**
- La tradicional actúa en la operación, mide stock y entregas, y **pide el repuesto cuando falla**.
- El ALI actúa desde el diseño y mide **RAMS, LCC, disponibilidad y tiempo de reparación**.

**5. RAMS**

| | Qué es | Ejemplo F110 |
|---|---|---|
| **R** · Fiabilidad | Funcionar sin fallar | MTBF, misión de 30 días sin fallo |
| **A** · Disponibilidad | Estar listo cuando se necesita | % del tiempo listo para zarpar |
| **M** · Mantenibilidad | Facilidad y rapidez para reparar | MTTR, % de tareas hechas a bordo |
| **S** · Seguridad | Sin daño inaceptable | Riesgo de incendio o de pérdida de propulsión |

- Más fiabilidad **no** garantiza más disponibilidad si cada reparación es lenta.
- **Disponibilidad = fiabilidad + mantenibilidad + apoyo logístico.**
- Un equipo muy fiable pero difícil de reparar puede estar **menos disponible** que otro que falla más pero se arregla rápido.

**6. Tendencias:** digitalización, gemelo digital, mantenimiento predictivo, MBSE + ILS e IA. Se pasa de «mantener equipos» a **«garantizar disponibilidad»**.

---

## Tema 2 · Contexto, ciclo de vida y elementos del ALI

**1. Militar frente a civil**
- El objetivo es el mismo: **máxima disponibilidad optimizando recursos**.
- **Militar:** prima la misión, la capacidad de combate y la seguridad nacional, y el coste pasa a segundo plano. Fragata lista en **48 h**.
- **Civil:** prima la rentabilidad. A una naviera le puede bastar un **97 %**, porque el 99,9 % no compensa. Métricas como el **ROI**.
- Que una naviera y una marina pidan ambas un 95 % no significa que busquen lo mismo: **cambian los motivos y el riesgo que aceptan.**

**2. Stakeholders:** cualquiera que **influye en el sistema o se ve afectado** por él.

| Tipo | Quiénes | Qué les preocupa |
|---|---|---|
| Estratégicos | Ministerio, Armada, naviera | Capacidad, coste total, ROI |
| Operativos | Tripulación | ¿Funciona cuando lo necesito? ¿Es seguro? |
| De mantenimiento | Mantenedores | Acceso, tiempo de reparación, herramientas |
| Logísticos | Almacén y transporte | Menos esperas y menos coste |
| Industriales | Astillero, fabricantes | Requisitos, coste, plazo |

Cada uno optimiza su parte; **el ALI optimiza el sistema completo durante toda su vida.**

**3. Dónde está el dinero:** diseño y construcción suponen el **20-30 %**; operación y mantenimiento, el **70-80 %**.

**4. Fases del buque**
1. **Concepto:** necesidades operativas.
2. **Diseño:** donde el ALI **rinde más**. Se hacen FMECA, LORA, RCM y los análisis de fiabilidad y mantenibilidad.
3. **Construcción:** se generan manuales, catálogos y material de formación.
4. **Operación:** la fase **más larga** (30-50 años).
5. **Modernización:** nuevos sensores, radares y software.
6. **Retirada:** desmilitarización y reciclaje.

**5. Elementos del ALI (TILS)**
- Plan de mantenimiento.
- **Apoyo al abastecimiento** (en civil, «al suministro»).
- Personal.
- Formación y adiestramiento.
- Documentación técnica.
- Equipos de apoyo y ensayo.
- Instalaciones.
- **PHST:** embalaje, manipulación, almacenamiento y transporte.
- **CRS:** apoyo a los recursos informáticos.

Los nombres vienen de **MIL-STD-1388 y la OTAN**.

**6. Cómo se llega al plan de mantenimiento: FMECA → RCM → tareas → plan**
- **FMECA:** *¿qué pasa si esto falla?* Recoge el **modo** (cómo falla), la **causa** (por qué), el **efecto** (qué provoca) y la **criticidad** (gravedad × frecuencia).
- **RCM:** *¿hay alguna acción que prevenga o detecte el fallo?* Puede decidir preventivo por tiempo, por condición, inspección, rediseño o **run-to-failure**.
- **Plan:** qué se hace, cuándo, quién, con qué recursos y cómo se registra.
- Run-to-failure **no es «no hacer nada»**: hay que tener el repuesto preparado.

---

## Tema 3 · Mantenimiento, fiabilidad y disponibilidad

**1. Los tiempos (lo que más se confunde)**

| Sigla | Qué es |
|---|---|
| **MTBF** | Tiempo medio **entre** fallos de un equipo **reparable**. Cuanto más alto, menos falla |
| **MTTF** | Tiempo medio **hasta** el fallo de un equipo **no reparable** (fusibles, bombillas) |
| **MTTR** | Tiempo medio de **reparación**: Σ tiempos / nº de reparaciones |
| **MMT** | El tiempo que se **trabaja** de verdad en el equipo |
| **MDT** | Todo el tiempo **parado**: MMT + esperas administrativas + esperas logísticas |

- Ejemplo de la bomba: 1 h de diagnóstico, 3 h de reparación, 1 h de pruebas, 12 h esperando el repuesto y 4 h esperando al técnico. **MMT = 5 h y MDT = 21 h.**
- La mantenibilidad acorta el MMT; **el apoyo logístico acorta el MDT**.
- «El MTBF siempre es menor que el MTTR» es **falso**.

**2. Fórmulas**
- **MTBF = 1/λ** (con λ = 0,0001 → 10.000 h).
- **R(t) = e^(−λt) = e^(−t/MTBF)** (con λ = 0,0001 y t = 1.000 h → R ≈ 0,905).
- **Serie:** R = R₁·R₂·R₃ (0,98 · 0,99 · 0,97 ≈ 0,941). Más elementos en serie significa menos fiabilidad.

**3. Disponibilidad:** qué parte del tiempo está el equipo listo cuando se necesita.
- **A = MTBF / (MTBF + MDT)**, es decir, tiempo funcionando entre tiempo total. Con 990 h funcionando y 10 h parado, A = 0,99.
- Sube si el equipo **falla menos** (MTBF más alto) o si **está menos tiempo parado** (MDT más bajo).
- Con el mismo MTBF, está más disponible **el que se repara antes**.
- Tipos:
  - **inherente:** solo cuentan las reparaciones;
  - **alcanzada:** reparaciones + preventivo;
  - **operacional:** todo, esperas incluidas. Es la real.

**4. Tipos de mantenimiento**
- **Correctivo:** se repara tras la avería.
- **Preventivo:** se cambia por tiempo u horas sin mirar el estado. Puede cambiar piezas que aún sirven.
- **Predictivo:** se mide el estado (vibraciones, termografía, aceite). Analizar el aceite cada 6 meses es **predictivo**.
- **Run to failure:** se deja fallar a propósito, como la bombilla del pasillo.

**5. Escalones**
- **1.º:** a bordo, lo hace la dotación (limpiar, lubricar, cambiar un filtro).
- **2.º:** base, talleres o **técnicos que vienen al equipo** (reparar una bomba, calibrar).
- **3.º:** arsenal, astillero o **fábrica** (grandes reparaciones, motores enviados al fabricante).

**6. Fiabilidad**
- Es una **probabilidad** de cumplir **su función**, durante un **tiempo** y en unas **condiciones**.
- Fallos **aleatorios** (rotura, fatiga) frente a **sistemáticos** (error de diseño o de software, que no dependen del tiempo).
- **Curva de la bañera:** al principio los fallos bajan, luego se mantienen constantes y al final suben por desgaste.
- **Redundancia activa:** los dos equipos trabajan a la vez y se desgastan más. **Standby:** el de reserva tiene que arrancar bien.

**7. Caso «Misión en 48 h»:** una bomba que se cambia en 4 h deja el buque parado mucho más tiempo por la logística:
- el GMAO decía que había repuesto y no lo había (**calidad del dato**);
- el repuesto estaba lejos (transporte);
- faltaba un equipo de prueba;
- solo había una persona certificada (personal y formación);
- el manual era de otra versión (documentación y configuración);
- la grúa del muelle estaba averiada (instalaciones).

**Repuestos:** reducen el tiempo parado, **no evitan fallos**. Los lubricantes y las grasas son **consumibles**, no repuestos.

---

## Tema 4 · Coste del ciclo de vida, normas y tendencias

**1. LCC (coste del ciclo de vida)**
- **LCC = adquisición + operación + apoyo + modernización + retirada.**
- Bomba A: **50.000 €** al comprarla, unos **320.000 €** en operación y soporte (O&S) y **405.000 €** de LCC.
- **TCO:** como el LCC, pero con todos los costes del propietario, incluidos los indirectos.
- **SWBS** dice **dónde** está el coste (100 casco, 200 propulsión, 300 planta eléctrica, 400 mando y vigilancia). **CBS** dice **qué tipo** de coste es.
- **Inductor de coste (cost driver):** una variable que provoca costes (MTBF, MTTR, consumo, plazo de entrega). **No es un coste.**
- La norma del LCC es la **IEC 60300-3-3**.

**2. Valor actual: PV = C / (1 + r)^t**
- 500.000 € dentro de 10 años al 3 % equivalen hoy a unos **372.000 €**. Se siguen pagando 500.000 €.

**3. Ejercicio de las bombas**
- Horas totales = 2.000 h/año × 20 años = 40.000 h.
- Nº de fallos = horas / MTBF.
- Energía = kW × horas × €/kWh.
- Repuestos = fallos × precio del repuesto.
- Mano de obra = fallos × MTTR × €/h.
- Grandes revisiones = nº de revisiones × su coste.
- Resultado: **A 464.800 € y B 370.960 €. La B es más cara al comprarla y más barata en toda su vida.**

**4. Incertidumbre**
- **Sensibilidad:** se cambia **una** variable cada vez.
- **Escenarios:** se cambian **varias** a la vez.
- El LCC **no decide**: muestra las consecuencias económicas para ayudar a decidir.

**5. Normas: «no existe una norma ALI»**

| Norma | Para qué sirve |
|---|---|
| **SX000i** (ASD y AIA) | **Organiza**: *define, tailor, coordinate, contract*. Es el «director de orquesta» |
| **S-Series** | Procesos y datos de cada parte del apoyo |
| **IEC 60300** | Métodos (-1 dependabilidad, **-3-3 LCC**, -3-10 mantenibilidad, **-3-11 RCM**, -3-12 ILS) |
| **ISO 55000/55001** | Gestión de activos: el punto de vista del propietario |

**S-Series, con el truco de la letra:**
- **S1000D:** **D**ocumentación.
- **S2000M:** **M**aterial y repuestos.
- **S3000L:** **L**SA.
- **S4000P:** **P**reventivo.
- **S5000F:** **F**eedback (datos en servicio).
- **S6000T:** **T**raining (formación).

**Hilo digital:** S5000F detecta que la bomba falla antes de lo previsto → **S3000L** actualiza los datos → después se revisan el preventivo (S4000P), los repuestos (S2000M) y los manuales (S1000D).

**6. IPS (Integrated Product Support)**
- **No es solo un cambio de nombre.** El ILS integra el **apoyo**; el IPS integra **el producto, su apoyo y todo su ciclo de vida**.
- Añade integración con la ingeniería de sistemas, diseño orientado al soporte, configuración y datos, obsolescencia, información desde la operación y mejora continua.

**7. PBL (Performance-Based Logistics)**
- Se paga por un **resultado** (por ejemplo, disponibilidad ≥ 95 % y respuesta en menos de 24 h), no por horas de técnico ni por repuestos.
- **Cambia el incentivo:** en el contrato tradicional, más averías significan más facturación. Con el PBL, al proveedor le interesa que el equipo **falle poco**.
- Necesita KPI claros, datos fiables, configuración conocida y un buen reparto de riesgos.
- **Trampa:** el PBL **no** consiste simplemente en transferir el riesgo al proveedor, sino en **alinear los incentivos con resultados**.

**8. Otras tendencias**
- **Modelo, sombra y gemelo digital:**
  - modelo: una representación del sistema;
  - sombra: el modelo se actualiza con datos reales;
  - gemelo: datos + modelos + analítica para **decidir**.

  **Un dashboard no es necesariamente un gemelo digital.**
- **Hilo digital:** conectar aplicaciones no basta; hacen falta datos comunes, controlados y de calidad.
- **IA:** sirve para detectar, predecir, optimizar y asistir. Una recomendación que no se puede rastrear no debe convertirse automáticamente en una decisión.
- **Obsolescencia:**
  - anticipar: vigilar y tener un plan;
  - proteger: compras de última oportunidad y stock estratégico;
  - diversificar: second sourcing;
  - diseñar: arquitecturas abiertas y modularidad.
- **Soberanía logística:** saber qué dependencias puedes aceptar, no fabricarlo todo uno mismo.
- **Eficiencia frente a resiliencia:** stock mínimo y *just in time*, frente a stock estratégico y proveedores alternativos.
- **El responsable de ALI** pasa de medir actividades a **medir resultados**.

---

## Chuleta de fórmulas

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

**Consejo para el examen:** en los controles de otros años muchas preguntas eran de **marcar varias respuestas correctas**. Lee cada opción como un verdadero/falso independiente.
