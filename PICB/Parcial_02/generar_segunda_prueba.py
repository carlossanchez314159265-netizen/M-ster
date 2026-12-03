import sys
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_JUSTIFY, TA_CENTER
from reportlab.lib.units import cm
from reportlab.lib import colors
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, ListFlowable,
                                ListItem, Table, TableStyle, KeepTogether)
from reportlab.graphics.shapes import Drawing, Line, String, PolyLine

OUT = sys.argv[1]

base = ParagraphStyle('b', fontName='Helvetica', fontSize=10, leading=13.2,
                      alignment=TA_JUSTIFY, spaceAfter=5)
title = ParagraphStyle('t', fontName='Helvetica-Bold', fontSize=16, leading=20,
                       alignment=TA_CENTER, spaceAfter=4)
sub = ParagraphStyle('s', fontName='Helvetica', fontSize=10, leading=13,
                     alignment=TA_CENTER, spaceAfter=14)
q = ParagraphStyle('q', fontName='Helvetica-Bold', fontSize=11.5, leading=14.5,
                   spaceBefore=10, spaceAfter=6)
small = ParagraphStyle('sm', parent=base, fontSize=9, leading=11.5, alignment=0)
note = ParagraphStyle('n', parent=base, fontName='Helvetica-Oblique', fontSize=9.5,
                      leading=12.5)

story = []


def P(t, st=base):
    story.append(Paragraph(t, st))


def Q(t):
    story.append(Paragraph(t, q))


def L(items, numbered=False):
    lf = ListFlowable(
        [ListItem(Paragraph(i, base), leftIndent=14) for i in items],
        bulletType='1' if numbered else 'bullet',
        start='1' if numbered else '-',
        bulletFontName='Helvetica', bulletFontSize=10, leftIndent=14, bulletFormat='%s.' if numbered else None,
        bulletOffsetY=0)
    story.append(lf)
    story.append(Spacer(1, 3))


def T(rows, widths, head=True):
    data = [[Paragraph(c, small) for c in r] for r in rows]
    t = Table(data, colWidths=widths, hAlign='CENTER')
    st = [('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
          ('VALIGN', (0, 0), (-1, -1), 'TOP'),
          ('LEFTPADDING', (0, 0), (-1, -1), 4), ('RIGHTPADDING', (0, 0), (-1, -1), 4)]
    if head:
        st.append(('BACKGROUND', (0, 0), (-1, 0), colors.Color(0.9, 0.9, 0.9)))
    t.setStyle(TableStyle(st))
    story.append(t)
    story.append(Spacer(1, 6))


def stock_diagram():
    d = Drawing(420, 150)
    x0, y0 = 40, 20
    d.add(Line(x0, y0, x0, 140))
    d.add(Line(x0, y0, 335, y0))
    d.add(String(x0 - 35, 142, 'Existencias', fontName='Helvetica', fontSize=8))
    d.add(String(305, y0 - 12, 'Tiempo', fontName='Helvetica', fontSize=8))
    smax, spp, smin = 125, 70, 40
    for y, lab in ((smax, 'Stock máximo'), (spp, 'Punto de pedido'), (smin, 'Stock mínimo / seguridad')):
        ln = Line(x0, y, 330, y, strokeDasharray=[3, 2], strokeColor=colors.grey)
        d.add(ln)
        d.add(String(334, y - 3, lab, fontName='Helvetica', fontSize=7.5))
    pts = []
    x = x0
    for _ in range(3):
        pts += [x, smax, x + 95, smin + 2]
        x += 95
    pts += [x, smax]
    d.add(PolyLine(pts, strokeColor=colors.Color(0.1, 0.3, 0.7), strokeWidth=1.4))
    # plazo de aprovisionamiento en el primer ciclo
    xp = x0 + 95 * (smax - spp) / (smax - smin - 2)
    d.add(Line(xp, y0, xp, spp, strokeColor=colors.red, strokeWidth=0.6))
    d.add(Line(xp, y0 + 8, x0 + 95, y0 + 8, strokeColor=colors.red, strokeWidth=0.6))
    d.add(String(xp - 10, y0 + 11, 'plazo aprov.', fontName='Helvetica', fontSize=7, fillColor=colors.red))
    story.append(d)
    P('Figura: evolución del nivel de existencias. Al llegar al punto de pedido se lanza el pedido; '
      'durante el plazo de aprovisionamiento el stock sigue bajando sin pasar del de seguridad y, al '
      'recibirlo, vuelve al máximo.', small)


def s_curve():
    import math
    d = Drawing(420, 150)
    x0, y0, w, h = 40, 20, 340, 110
    d.add(Line(x0, y0, x0, y0 + h + 10))
    d.add(Line(x0, y0, x0 + w + 10, y0))
    d.add(String(x0 - 35, y0 + h + 14, '% avance (horas, planos, t...)', fontName='Helvetica', fontSize=7.5))
    d.add(String(x0 + w - 20, y0 - 12, 'Tiempo', fontName='Helvetica', fontSize=8))

    def curve(shift, scale=1.0, stop=1.0):
        pts = []
        for i in range(0, 101):
            t = i / 100
            if t > stop:
                break
            v = 1 / (1 + math.exp(-10 * (t - 0.5 - shift)))
            v0 = 1 / (1 + math.exp(5 + 10 * shift))
            v1 = 1 / (1 + math.exp(-10 * (0.5 - shift)))
            v = (v - v0) / (v1 - v0) * scale
            pts += [x0 + w * t, y0 + h * v]
        return pts
    d.add(PolyLine(curve(0), strokeColor=colors.Color(0.1, 0.3, 0.7), strokeWidth=1.4))
    d.add(PolyLine(curve(0.08, stop=0.62), strokeColor=colors.red, strokeWidth=1.4))
    d.add(String(x0 + 60, y0 + h - 5, 'Avance planificado (línea base)', fontName='Helvetica', fontSize=7.5,
                 fillColor=colors.Color(0.1, 0.3, 0.7)))
    d.add(String(x0 + w * 0.62 + 5, y0 + 30, 'Avance real', fontName='Helvetica', fontSize=7.5,
                 fillColor=colors.red))
    story.append(d)
    P('Figura: curva S planificada frente a la real. La separación horizontal entre ambas es el retraso '
      '(desviación en plazo).', small)


# ---------------------------------------------------------------------------
P('Proceso Integral de Construcción de Buques (PICB)', title)
P('Segunda Prueba - Preguntas y respuestas (según las presentaciones T4-2 a T7-2)', sub)

# 1 ------------------------------------------------------------------------
Q('1. Describe las Fases Comerciales: RFI, RFP, RFQ y RFT.')
P('Las <b>Fases Comerciales</b> del proyecto son las que se desarrollan durante el proceso de selección '
  'del contratista principal y de adjudicación del Contrato para el desarrollo del proyecto y la '
  'construcción del buque. Se corresponden con las habituales en las licitaciones internacionales de '
  'infraestructuras o servicios. La secuencia típica es RFI (a veces con EOI/ROI, <i>Expression / '
  'Registration of Interest</i>) &gt; RFP/RFO &gt; RFQ &gt; RFT, y en cada paso se reduce el número de '
  'ofertantes y aumenta el compromiso.')
P('<b>RFI (Request for Information).</b> Es el primer paso de un proceso estándar de adquisición. Su '
  'objetivo es recopilar información general sobre el mercado de los productos demandados y los '
  'suministradores que pueden ofrecerlos. El Cliente todavía no tiene información suficiente para '
  'detallar una solicitud. La respuesta suele seguir un formato fijado por el Cliente para poder '
  'comparar. Le ayuda a decidir los siguientes pasos y, sobre todo, a definir y ajustar sus requisitos. '
  'Se envía a una base amplia de suministradores (para conocer opiniones, desarrollar una estrategia, '
  'crear una base de datos o preparar la RFP/RFQ/RFT). <b>No es vinculante</b> y no hay compromiso de compra.')
P('<b>RFP (Request for Proposal).</b> Invitación formal, en entorno competitivo, a enviar <b>ofertas '
  'preliminares</b>. Se usa cuando se exige al proveedor capacidad técnica y financiera; el Cliente pide '
  'soluciones propuestas por el Astillero que cumplan sus necesidades, sin especificación detallada. Las '
  'respuestas incluyen información de la compañía y de los recursos materiales y humanos, y un '
  '<b>precio orientativo ROM</b> (<i>Rough Order of Magnitude</i>). Se envía a una lista de '
  'suministradores aprobados o preseleccionados, fijando documentos, fecha y hora de entrega. Después '
  'puede pedirse a algunos la mejor oferta técnica y económica (<b>BAFO</b>, <i>Best and Final Offer</i>). '
  'En material militar responde a unos <i>Operational Requirements</i> (OR). Se evalúan factores '
  'cualitativos y de precio. Es vinculante, aunque más flexible que una RFT.')
P('<b>RFQ (Request for Quotation).</b> Solicitud de precio: invita a los proveedores a comunicar el '
  'precio al que suministrarían un producto o servicio concreto. Se usa cuando los productos y servicios '
  'ya están definidos y por tanto <b>el precio es el principal criterio</b> de adjudicación. Para que los '
  'precios sean comparables suele incluir especificaciones detalladas; puede haber aclaraciones técnicas. '
  'Es vinculante y en general tiene las mismas características que una RFP.')
P('<b>RFT (Request for Tender).</b> Proceso estructurado para ofertar un <b>precio firme</b> por '
  'productos o servicios con requisitos específicos y claramente definidos. Puede iniciarse tras RFI, '
  'RFP/RFQ, <i>Industry Briefings</i> o <i>Invitations to Register</i>. Se remite una especificación '
  'técnica detallada a los mejores ofertantes preseleccionados, que presentan ofertas revisadas. Al ser '
  'más restringida tiene una estructura más rígida, que facilita comparar ofertas y garantiza '
  'transparencia y objetividad. El precio ofertado es <b>firme</b>.')
P('<b>Nivel de definición.</b> La respuesta a una RFP/RFQ debe estar soportada por la ingeniería '
  'necesaria y equivale a una <b>Fase de Viabilidad</b> (precio ROM y planificación preliminar, con '
  'incertidumbre). La respuesta a una RFT equivale a una <b>Fase de Definición</b>: el mínimo que '
  'permite fijar coste y plazo con confianza suficiente para contratar con un riesgo conocido y controlado.')
T([['', 'RFI', 'RFP', 'RFQ', 'RFT'],
   ['Finalidad', 'Información de mercado', 'Oferta preliminar / solución', 'Precio', 'Precio firme'],
   ['Requisitos', 'Por definir', 'Sin especificación detallada', 'Definidos', 'Claramente definidos'],
   ['Se evalúa', '-', 'Calidad y precio (ROM)', 'Principalmente precio', 'Oferta completa'],
   ['Compromiso', 'No vinculante', 'Vinculante (flexible)', 'Vinculante', 'Precio firme, estructura rígida']],
  [2.4 * cm, 3.3 * cm, 3.8 * cm, 3.3 * cm, 3.3 * cm])

# 2 ------------------------------------------------------------------------
Q('2. Indica y describe los factores que influyen en el precio de las Nuevas Construcciones.')
P('«El precio de un bien, y de un buque en particular, es lo que alguien está dispuesto a pagar por él». '
  'Depende de la escasez del bien y, sobre todo, de su utilidad para el comprador. El <b>armador</b> paga '
  'porque espera ganar dinero con la explotación del buque; el <b>astillero</b> quiere vender a un precio '
  'que le deje un beneficio industrial razonable. El equilibrio entre oferta (astilleros) y demanda '
  '(armadores) fija el precio: con mucha demanda y astilleros saturados sube, y con poca demanda y poca '
  'carga de trabajo baja. Los factores se agrupan en dos lados:')
P('<b>Del lado de los Armadores (demanda):</b>')
L(['<b>Flete:</b> si sube, crecen los beneficios y al armador le interesa ampliar la flota, por el '
   'mercado de segunda mano o de nueva construcción.',
   '<b>Precio en el mercado de segunda mano:</b> si es alto, la nueva construcción resulta más atractiva '
   'aunque la entrega no sea inmediata.',
   '<b>Crédito:</b> la facilidad de crédito y la liquidez facilitan la compra de buques.',
   '<b>Previsión (expectativas):</b> si el sentimiento del mercado es optimista, el precio será más alto.'])
P('<b>Del lado de los Astilleros (oferta):</b>')
L(['<b>Costes de producción:</b> son el límite inferior del precio, aunque a veces no se respeta (interés '
   'por entrar en un sector, necesidad de carga de trabajo...).',
   '<b>Capacidad del astillero:</b> instalaciones y disponibilidad; las gradas y diques limitan la producción.',
   '<b>Divisas:</b> situación de la moneda local frente a la de contratación.',
   '<b>Carga de trabajo:</b> trabajo en un periodo; la inactividad empuja el precio a la baja y la '
   'saturación al alza.'])
P('Además influyen las condiciones del contrato: el <b>precio contractual</b> y su divisa se fijan en el '
  'contrato (con opción de seguro de cambio), los pagos se asocian a <b>hitos</b>, el precio puede ser '
  '<b>fijo o revisable</b> (por materiales y mano de obra, con revisión directa en equipos de alto valor o '
  'por fórmula ponderada) y las <b>primas o bonificaciones</b> estatales ayudan a compensar la difícil '
  'financiación de la construcción naval.')

# 3 ------------------------------------------------------------------------
Q('3. Indica y describe los factores determinantes del Coste.')
P('Según el desglose generalmente aceptado (Stopford, <i>Maritime Economics</i>), los materiales y '
  'equipos suponen entre el 50 y el 70 % del coste de construcción; el resto son costes laborales y '
  'costes propios del astillero (financieros, seguros y otros directos). Los factores determinantes son:')
L(['<b>Coste de los materiales:</b> según la complejidad del buque puede llegar al 70 % del coste total.',
   '<b>Costes laborales y competencia:</b> la mano de obra puede alcanzar el 50 % del coste total del buque; '
   'el coste por hora en cada país condiciona la competitividad.',
   '<b>Productividad:</b> exige buena gestión y control del proceso de construcción. Se mide en '
   '<b>horas-hombre por unidad de trabajo</b> (p. ej., h/t de acero). A más productividad, menos horas y menos coste.',
   '<b>Cambios de divisas:</b> los costes son directamente proporcionales a los tipos de cambio; las '
   'fluctuaciones repercuten directamente (equipos comprados en otra moneda).'])

# 4 ------------------------------------------------------------------------
Q('4. Citar qué factores condicionan el presupuesto.')
P('<b>Presupuestar</b> es calcular y negociar por anticipado los ingresos y gastos de una actividad (diseño, '
  'compras, construcción, pruebas y entrega) durante un periodo (del diseño al fin de la garantía). '
  'Consta de mano de obra (en horas), materiales y otros costes (garantía, seguro de construcción, periodo '
  'de pruebas, gastos comerciales, resultado financiero y garantías bancarias). Lo condicionan:')
T([['Del cliente y del mercado', 'Del producto y de la industria'],
   ['- Requisitos del cliente<br/>- Precios de mercado<br/>- Tipo de oferta<br/>'
    '- Competencia específica de una oferta<br/>- Plazo disponible<br/>- Conocimiento del producto<br/>'
    '- Diseño disponible',
    '- Precios de equipos y materiales<br/>- Coste de producción<br/>'
    '- Industria auxiliar / suministros llave en mano<br/>- Necesidad de socios tecnológicos<br/>'
    '- Dependencia de sistemistas<br/>- Influencias políticas']],
  [8 * cm, 8 * cm])
P('<b>Planificación (calendario).</b> Tiene gran influencia: el plazo requerido (duración de la '
  'construcción, carga de trabajo, interferencias con otros proyectos), la variación de precios de '
  'equipos, materiales y mano de obra durante el periodo, y la fecha de recepción de los equipos clave.')
P('<b>Incertidumbres y riesgos.</b> Se identifican y valoran las posibles desviaciones y se dota una '
  'provisión en el <b>margen de contingencias</b>: imprecisión en la estimación de costes, riesgos del '
  'cliente, riesgo país, oferta insuficientemente analizada, producto nuevo, riesgo técnico...')
P('El precio final se forma sumando al coste del presupuesto la recuperación de <b>gastos generales</b> del '
  'astillero y el margen de contingencias; se oferta primero un <b>precio ROM</b> y después un <b>precio firme</b>.')

# 5 ------------------------------------------------------------------------
Q('5. Describir los Costes de Gestión de las Existencias.')
P('Mantener existencias es necesario (evitar roturas de stock, aprovechar descuentos por volumen, protegerse '
  'de la inflación o de retrasos de entrega), pero genera costes importantes que la gestión de inventarios '
  'debe minimizar sin reducir el servicio. Son:')
L(['<b>Costes de adquisición:</b> el precio de los productos comprados.',
   '<b>Costes de pedido:</b> costes administrativos de gestionar y realizar los pedidos.',
   '<b>Costes de ruptura de stock:</b> los que provoca la falta de materias primas u otros productos '
   'necesarios para la producción (paradas, retrasos).',
   '<b>Costes de mantenimiento del inventario:</b> los que soporta la empresa por mantener un volumen de '
   'existencias en sus almacenes. Se dividen en:'])
L(['<b>Operativos:</b> personal del almacén, equipos de manipulación y seguros de las existencias.',
   '<b>De espacio físico:</b> alquiler de locales, amortizaciones, impuestos, seguros del edificio, '
   'calefacción, ventilación, equipos frigoríficos...',
   '<b>Económicos:</b> obsolescencia y depreciación de las existencias.',
   '<b>Financieros:</b> intereses pagados por financiar el capital invertido en existencias.',
   '<b>Administrativos:</b> personal administrativo y sistema de gestión y administración.'])
P('Objetivo: tener inventario suficiente para que no falte nada a producción, con la mínima inversión y los '
  'mínimos costes de almacenamiento (pérdidas, daños, obsolescencia), y un sistema de información y control eficiente.')

# 6 ------------------------------------------------------------------------
Q('6. Explicar los Indicadores de Inventario: Stock máximo, Mínimo y punto de pedido.')
P('La gestión de inventarios debe fijar el stock máximo, el de seguridad y el punto de pedido para decidir '
  '<b>cuándo y cuánto pedir</b>, acercándose al <b>stock óptimo</b> (el de mínimo coste de gestión).')
P('<b>Stock máximo.</b> Mayor cantidad de un material que se puede tener en el almacén en relación con los '
  'costes de almacén que se deben soportar. Interesa un inventario grande cuando el almacenamiento es '
  'barato, los pedidos son caros, hay descuentos por volumen (<i>rappels</i>), se espera que crezca la '
  'demanda o que suban mucho los precios.')
P('<b>Stock mínimo o de seguridad.</b> Menor cantidad que se puede mantener; por debajo de ella el riesgo '
  'de ruptura de stock es muy alto. Interesa un inventario bajo cuando mantenerlo es caro, los pedidos son '
  'baratos, la demanda es estable, los proveedores son de confianza o se espera que bajen los precios.')
P('<b>Punto de pedido.</b> Nivel de existencias al que hay que lanzar el pedido para reponer el almacén. '
  'Se calcula teniendo en cuenta el <b>plazo de aprovisionamiento</b> (lo que tarda el proveedor en servir), '
  'de forma que durante ese tiempo el stock no baje del de seguridad: '
  '<i>punto de pedido = stock de seguridad + consumo durante el plazo de aprovisionamiento</i>.')
stock_diagram()
P('Modelos de gestión más usados: <b>Wilson</b> (pedido óptimo con demanda y costes conocidos y constantes), '
  '<b>ABC</b> (A: ~20 % de artículos y 60-80 % del valor, control estricto; B: ~30 % y 10-20 %; C: ~50 % '
  'y menos del 5-10 %) y <b>JIT</b> (existencias mínimas, no se procesa nada hasta que se necesita).')

# 7 ------------------------------------------------------------------------
Q('7. Explicar qué es, en qué consiste y cuáles son las funciones principales de la Estrategia Constructiva.')
P('<b>Qué es.</b> El plan preestablecido con el que el astillero desarrolla la construcción del buque. Es '
  'la base para planificar y dirigir de forma organizada todas las actividades que afectan a la '
  'producción, e influye en el diseño, los materiales y equipos, la planificación y la calidad.')
P('<b>En qué consiste.</b> En un conjunto de actividades recogidas en documentos que definen cómo se va a '
  'diseñar y construir el buque. Se elaboran en paralelo a las fases del proyecto: empiezan en el diseño '
  'conceptual y se van desarrollando según avanza (EC básica, preliminar y definitiva). Define lo antes '
  'posible la <b>división del buque en productos intermedios</b> y la clasificación de los trabajos en '
  '<b>zonas y etapas</b>. Se parte de un borrador basado en buques anteriores que después se analiza. La '
  'desarrolla <b>Ingeniería de Producción</b>, enlace entre diseño y producción, con Oficina Técnica, '
  'Planificación, Producción y Aprovisionamientos (y Calidad, RR. HH., Económico-Financiero y Servicios '
  'Industriales). Necesita la documentación contractual (contrato, especificación, disposición general, '
  'hitos y reglamentos), la cuaderna maestra, la disposición de cámara de máquinas y las rutas principales.')
P('<b>Funciones principales (qué desarrolla):</b>')
L(['<b>Plan de despiece en bloques</b> (el mayor tamaño posible según los medios del astillero) y '
   '<b>plan de montaje</b> de bloques y módulos, documento clave para Ingeniería, Aprovisionamientos y Producción.',
   '<b>División modular</b> y <b>estrategia de armamento</b>: qué se monta en cada etapa (taller, '
   'prefabricación, bloque, grada, a flote...) para adelantar el trabajo a las primeras etapas.',
   '<b>Procedimientos</b> de fabricación y de soldadura, <b>tolerancias</b> y control dimensional, '
   '<b>estudio de maniobras</b> (grúas, pórticos), pesos y dimensiones de bloques.',
   '<b>Disposición de zonas, subzonas y áreas</b>; material paramétrico por tipo y zona; familias de tubos, '
   'válvulas y módulos; disposición y prueba de tanques.',
   'Estrategias de <b>pintura, andamiado y acomodación</b>.',
   '<b>Paletización</b>: paquetes de trabajo con documentación técnica, calidad, planificación y materiales.',
   'División en productos intermedios y su asignación a <b>unidades productivas</b>; <b>planificación</b>, '
   '<b>indicadores de producción</b>, procedimientos de calidad y <b>órdenes de trabajo</b>.'])

# 8 ------------------------------------------------------------------------
Q('8. Indicar cuáles son los objetivos que se persiguen con la Estrategia Constructiva.')
P('La Estrategia Constructiva condiciona el trabajo de todos los departamentos (influye en el diseño y marca '
  'el proceso de construcción y de compras) con cuatro objetivos:')
L(['<b>Minimizar el contenido de trabajo</b>, reduciendo el número de elementos que hay que fabricar e instalar.',
   '<b>Simplificar los productos intermedios</b>, reduciendo tanto sus contenidos de trabajo como sus procesos.',
   '<b>Incrementar la estandarización</b>, identificando productos intermedios, procesos y procedimientos de trabajo.',
   '<b>Especializar</b>, estableciendo estaciones de trabajo especializadas en determinados productos intermedios.'], numbered=True)
P('Con ello se persigue también llevar el máximo trabajo a etapas tempranas y a taller (armamento '
  'adelantado), simplificar fabricación y montaje, reducir andamiaje y sobrantes de acero y, en definitiva, '
  'reducir el plazo y el coste de construcción.')

# 9 ------------------------------------------------------------------------
Q('9. Exponer las Técnicas de Planificación: Gantt, CPM y Pert.')
P('Planificar es proyectar en el tiempo las actividades y recursos necesarios para un objetivo. Los pasos son: '
  'lista de tareas, red de tareas (secuencia y restricciones) y asignación de recursos y tiempos. En el '
  '<b>Gantt</b> se planifica y programa a la vez; <b>PERT y CPM</b> separan la planificación de la programación.')
P('<b>Diagrama de barras o de Gantt.</b> Las filas son las actividades y las columnas el tiempo; cada '
  'actividad es una barra de longitud proporcional a su duración, situada en el periodo en que se hará. Es '
  'muy fácil de entender y permite ajustar recursos (tablas de recursos). Su utilidad principal es el '
  '<b>control visual del grado de ejecución</b>. Inconvenientes: <b>no muestra las interdependencias</b> '
  'entre actividades, si los tiempos están mal estimados no refleja la realidad y, ante un retraso, cuesta '
  'saber sobre qué actividades actuar.')
P('<b>CPM (Critical Path Method).</b> Desarrollado por Du Pont en 1957 para plantas químicas (con el '
  'ordenador UNIVAC I). Es <b>determinista</b>: la duración de cada actividad es conocida y se puede '
  'modificar cambiando los recursos (tiempos normales y acelerados). Red orientada a las actividades. El '
  'parámetro clave es el <b>coste</b>: se busca la combinación duración-coste óptima. Adecuado para '
  'proyectos de construcción, donde es fácil estimar duraciones y costes.')
P('<b>PERT (Program Evaluation and Review Technique).</b> Desarrollado por la US Navy en 1958 para el '
  'submarino Polaris (250 contratistas y más de 9.000 subcontratistas; 3 años en vez de 5). Es '
  '<b>probabilista</b>: la duración es una variable aleatoria (distribución beta) con tres estimaciones: '
  'optimista t<sub>o</sub>, más probable t<sub>m</sub> y pesimista t<sub>p</sub>. '
  'Duración esperada t<sub>e</sub> = (t<sub>o</sub> + 4t<sub>m</sub> + t<sub>p</sub>)/6 y varianza '
  '= ((t<sub>p</sub> - t<sub>o</sub>)/6)². La duración del proyecto es la suma de las t<sub>e</sub> del '
  'camino crítico y su varianza la suma de las varianzas. Red orientada a sucesos; el parámetro clave es '
  'el <b>tiempo</b>. Indicado para I+D sin antecedentes.')
P('<b>Pasos comunes:</b> definir actividades, establecer precedencias, dibujar la red (diagrama de flechas '
  'o red de precedencias), asignar duraciones y costes, calcular el <b>camino crítico</b> (el más largo, '
  'sin holguras; suele incluir el 10-20 % de las actividades) y usar la red para programar y controlar. Con '
  'tiempos tempranos (ES, EF) y tardíos (LS, LF) se obtienen las holguras. El <b>índice de criticidad</b> '
  '(actividades críticas / totales) suele estar entre el 5 y el 25 %: por encima la red es muy rígida '
  '(conviene replanificar). La combinación <b>PERT/CPM</b> asigna recursos con más precisión y facilita el seguimiento.')

# 10 -----------------------------------------------------------------------
Q('10. Explicar en qué consisten las Curvas de Producción Acumulada, Curvas «S».')
P('Son la representación gráfica del <b>avance acumulado</b> del proyecto o de una actividad. En el eje Y se '
  'ponen los recursos o unidades de producción acumulados (% de horas, número de planos, metros de '
  'soldadura, toneladas de acero...) y en el eje X el tiempo (días, semanas o meses, según la duración). '
  'Tienen forma de <b>S</b>: poca pendiente al principio y al final y mucha en las fases intermedias, '
  'porque el ritmo de avance es menor al arrancar y al terminar.')
s_curve()
P('Se comparan el <b>avance real</b> con el <b>planificado</b> (línea base) para detectar desviaciones y '
  'tomar acciones correctivas:')
L(['<b>Desviación en plazo:</b> segmento horizontal entre el presupuesto «realizado» (avance real) y la curva '
   'de presupuesto (avance planificado).',
   '<b>Desviación en coste:</b> segmento vertical entre el presupuesto «realizado» (avance real) y la '
   'inversión real (coste incurrido).'])
P('Dan información <b>cuantitativa</b> (cantidad de recursos aplicados en la fecha de control, p. ej. planos '
  'circulados) y <b>cualitativa</b> (si esos recursos son los previstos en la Estrategia Constructiva, p. ej. '
  'si los planos circulados son los que se necesitan). Se hacen curvas de acero, armamento, acomodación y '
  'electricidad, y la línea base puede replanificarse (ejemplo del Suezmax de los apuntes). Son la base del '
  '<b>sistema de gestión del Valor Ganado (EVMS)</b>, que integra plazo y coste en una línea base monetaria.')

# 11 -----------------------------------------------------------------------
Q('11. Exponer la secuencia que se sigue en el Protocolo de la Entrega.')
P('La <b>entrega</b> es el traspaso de la propiedad del buque del astillero al armador, después de las '
  'pruebas, inspecciones y comprobaciones a satisfacción de ambas partes y de la entrega de la documentación '
  'necesaria. El contrato fija el plazo para realizarla desde que, cumplidos los requisitos, el buque deja '
  'el astillero (normalmente <b>entre 5 y 15 días</b>).')
P('<b>Antecedentes.</b> El inicio de las <b>pruebas oficiales de mar</b> (decisión soberana del constructor) '
  'desencadena el procedimiento de entrega o rechazo. Tras ellas el astillero entrega el libro-protocolo de '
  'resultados y se reúnen los certificados de la sociedad de clasificación. Ninguna de las dos cosas equivale '
  'a buque terminado: el <b>armador debe notificar por escrito</b>, en el plazo del contrato, su aceptación o rechazo.')
P('<b>Secuencia del protocolo de entrega:</b>')
L(['<b>Traspaso y aceptación</b> por las partes de toda la documentación debidamente legalizada.',
   '<b>Cambio de bandera</b> astillero/armador, o del país de abanderamiento si es distinto del del constructor.',
   '<b>Cancelación del seguro</b> contratado por el astillero para cubrir el proceso constructivo.',
   '<b>Envío de la documentación avalada del abono de los pagos pendientes</b> que pudieran quedar.'], numbered=True)
P('Documentos principales: protocolo de aceptación y entrega; certificados de la sociedad de clasificación y '
  'de los demás organismos; certificado de construcción; certificación registral de que el buque está libre '
  'de cargas; protocolo oficial de pruebas; inventario de repuestos a bordo; planos y documentos según la '
  'especificación; <i>bill of sale</i> y factura comercial; baja del registro de buques en construcción; y '
  'documentos para inscribirlo en el registro de bandera elegido. Firmado el Protocolo de Entrega y '
  'Aceptación se cede la titularidad al armador, se inscribe en el registro definitivo y empieza la '
  '<b>garantía</b> (normalmente 12 meses).')

# 12 -----------------------------------------------------------------------
Q('12. Describir las fases del Expediente de Construcción de un buque.')
P('El Expediente de Construcción es la tramitación administrativa que lleva el buque desde la solicitud de '
  'construcción hasta su matrícula definitiva en la Marina Mercante (DGMM). Consta de cinco fases:')
L(['<b>Tramitación.</b> Se inicia a solicitud del astillero constructor. Admitido el anteproyecto, el buque se '
   'clasifica en el grupo que le corresponde del SOLAS (SEVIMAR) y se inscribe en el registro de buques en construcción.',
   '<b>Botadura.</b> El permiso se pide al Comandante de Marina con al menos <b>15 días</b> de antelación y '
   'requiere informe de la Inspección de Buques. Ya a flote, el buque recibe su distintivo y la lista en que '
   'se hará la inscripción definitiva.',
   '<b>Pruebas oficiales.</b> Se solicitan a través de la Comandancia de Marina con un mínimo de <b>10 días</b> '
   'de antelación, tras aprobar la Inspección General de Buques los cálculos de estabilidad para las '
   'condiciones de prueba.',
   '<b>Entrega del Rol Provisional.</b> Con resultado satisfactorio, el armador lo solicita aportando el acta '
   'notarial de inicio de la matriculación definitiva, el acta de pruebas oficiales y de estabilidad y los '
   'certificados de arqueo, francobordo, navegabilidad, medios de carga, SEVIMAR, reconocimiento sanitario, '
   'material náutico (y equipo de pesca) e instalación radioeléctrica. Tiene <b>3 meses</b> de vigencia y debe '
   'constar la lista y folio del buque.',
   '<b>Matriculación y Rol Definitivo.</b> A los <b>dos meses</b> de expedido el rol provisional el armador '
   'debe pedir la matrícula definitiva con la escritura pública de entrega otorgada por el constructor, el '
   'certificado de valoración y el asiento definitivo en la lista que proceda. Cotejados los datos, se '
   'inscribe en el Registro Mercantil, la inscripción pasa a definitiva y se entregan el Rol Definitivo y la '
   'Patente de Navegación.'], numbered=True)

# 13 -----------------------------------------------------------------------
Q('13. Explica cuáles son y en qué consisten los Procedimientos y Metodologías para reducir la pérdida '
  'de capacidades durante el ciclo de vida de los buques.')
P('Los buques son sistemas muy caros y complejos, de larga construcción y vida operativa muy larga (unos '
  '30 años en los militares). Con los años <b>pierden prestaciones</b> por la degradación de sus sistemas y '
  'por las obsolescencias tecnológicas y funcionales: el ciclo de vida de muchos componentes (sobre todo COTS) '
  'es mucho más corto que el del buque, los suministradores abandonan líneas o desaparecen, los requisitos '
  'cambian, se pierde personal con experiencia y se registran mal las modificaciones. El <b>Apoyo al Ciclo '
  'de Vida (ACV)</b> busca maximizar la disponibilidad, mantener y extender capacidades y optimizar la '
  'relación coste/eficacia. Para ello hay tres procedimientos:')
P('<b>1. Ingeniería de apoyo al ciclo de vida</b> (focalizada en la fase operativa). Aplica la ingeniería de '
  'sistemas desde el diseño conceptual hasta la baja, buscando el equilibrio entre factores operativos, '
  'económicos y logísticos. En el diseño se consideran factores de sostenibilidad: fiabilidad, '
  'mantenibilidad, factores humanos, apoyo logístico, manufacturabilidad, calidad, desechabilidad y coste del '
  'ciclo de vida. Sus actividades: criterios de mantenibilidad, análisis de coste de ciclo de vida, modelos de '
  'disponibilidad y fiabilidad, apoyo en tierra y análisis de apoyo logístico. Objetivos: realimentar el '
  'sistema con datos reales, seguir un mantenimiento estructurado (<b>RCM</b>), gestionar obsolescencias, '
  'asegurar el <b>control de la configuración</b> y controlar el coste con diseñador, constructor, operador y suministradores.')
P('<b>2. Logística basada en las prestaciones (PBL, <i>Performance-Based Logistics</i>).</b> Cambio de '
  'paradigma: el usuario <b>paga por resultados y no por recursos</b>. Se transfiere al contratista la '
  'responsabilidad de mantener los sistemas operativos al nivel requerido, y su retribución depende de la '
  'operatividad real alcanzada (acuerdos basados normalmente en datos históricos). Tiene barreras técnicas, '
  'contractuales, de financiación, culturales y organizativas, y requiere conocer bien el estado de los '
  'sistemas y confianza mutua; por eso se proponen <b>contratos de transición</b> en los que la parte a '
  'riesgo se aplica gradualmente.')
P('<b>3. Programas de refresco de tecnología (TRP).</b> Reemplazo continuo de elementos, sobre todo COTS, '
  'para mantener actualizadas las prestaciones según evolucione la necesidad (actualizaciones, mejoras e '
  'inserciones de tecnología y mejoras del diseño; ver pregunta 14).')
P('Ventajas conjuntas: la actividad continua de ACV estabiliza la carga del astillero, el refresco '
  'tecnológico puede suprimir las costosas modernizaciones de media vida, el PBL da financiación constante y '
  'los costes de actualización se reparten entre las unidades de la flota, lo que reduce el coste del ciclo '
  'de vida (CCV = CI + N·(CO + CM + CP)). Requiere una legislación que lo permita (la Ley de Contratos del '
  'Sector Público ya admite contratos largos ligados a prestaciones).')

# 14 -----------------------------------------------------------------------
Q('14. Explica en qué consisten los Programas de Refresco de Tecnología (TRP) e indica ejemplos de '
  'posibles acciones.')
P('Los <b>TRP (Technology Refreshment Programs)</b> surgen como respuesta a la evolución de las necesidades '
  'y a las obsolescencias tecnológicas. Permiten mantener actualizadas las prestaciones de los sistemas, '
  'haciéndolas evolucionar según la necesidad del usuario dentro de lo técnica y económicamente posible. El '
  'refresco de tecnología es el <b>reemplazo continuo de elementos de un sistema, en especial los COTS</b>, '
  'para asegurar una sostenibilidad eficaz y eficiente durante la vida operativa. Hay cuatro tipos de actuación:')
L(['<b>Actualizaciones de tecnología:</b> incorporan productos nuevos para mantener capacidades y evitar la '
   'obsolescencia por fin de vida, sin aumento sensible de prestaciones. <i>Ej.: nueva versión del software '
   'de un subsistema, o sustituir un elemento descatalogado por el de la siguiente generación, compatible.</i>',
   '<b>Mejoras de tecnología:</b> incorporan la nueva generación de un producto y mejoran la efectividad del '
   'sistema. <i>Ej.: sustituir displays analógicos por displays digitales integrados.</i>',
   '<b>Inserciones de tecnología:</b> incorporan un producto nuevo y con él una <b>nueva capacidad</b>. '
   '<i>Ej.: añadir un encriptador de datos a un sistema de comunicaciones, o un sistema de visión nocturna '
   '(amplificadores de luz residual o cámaras térmicas) a una plataforma existente.</i>',
   '<b>Mejoras del diseño:</b> modificaciones de un producto existente para reducir su coste de ciclo de '
   'vida y mejorar su efectividad. <i>Ej.: modificar las formas del buque para reducir la resistencia al '
   'avance y ahorrar combustible.</i>'], numbered=True)
P('Requieren mucha visibilidad sobre la evolución de prestaciones, requisitos y tecnologías. Reducen '
  'ineficacias e ineficiencias y el coste del ciclo de vida, pero pueden ser caros si obligan a una '
  '<b>recertificación</b> parcial o total del sistema, por lo que hace falta una metodología que identifique '
  'la información necesaria para decidir, buscando cerrar la brecha de capacidades con la mayor relación '
  'efectividad/coste.')


def footer(c, d):
    c.saveState()
    c.setFont('Helvetica', 8)
    c.drawCentredString(A4[0] / 2, 1.2 * cm, 'PICB - Segunda Prueba - %d' % d.page)
    c.restoreState()


doc = SimpleDocTemplate(OUT, pagesize=A4, leftMargin=2.2 * cm, rightMargin=2.2 * cm,
                        topMargin=2 * cm, bottomMargin=2 * cm,
                        title='PICB - Segunda Prueba', author='Carlos Sánchez Campos')
doc.build(story, onFirstPage=footer, onLaterPages=footer)
print('ok')
