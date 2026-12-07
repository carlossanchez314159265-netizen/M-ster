"""Respuestas de la Segunda Prueba de PICB en media cara cada una (dos por hoja A4).

Uso:
    python3 Parcial_02/generar_respuestas_media_cara.py "Parcial_02/Respuestas parcial 2 media cara.pdf"

Cada respuesta va en su propio marco de media página. Si alguna no cabe, el script falla
(el PDF tendría más de 7 páginas).
"""
import re
import sys
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_JUSTIFY
from reportlab.lib.units import cm
from reportlab.lib import colors
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, FrameBreak, Paragraph)
from pypdf import PdfReader

OUT = sys.argv[1]

base = ParagraphStyle('b', fontName='Helvetica', fontSize=9.6, leading=11.8,
                      alignment=TA_JUSTIFY, spaceAfter=3)
bul = ParagraphStyle('l', parent=base, leftIndent=10, bulletIndent=0, spaceAfter=1.5)
q = ParagraphStyle('q', fontName='Helvetica-Bold', fontSize=10.8, leading=13, spaceAfter=5)

R = [
("1. Describe las Fases Comerciales: RFI, RFP, RFQ y RFT.", [
 "Son las fases del proceso de selección del contratista principal y adjudicación del contrato de "
 "proyecto y construcción del buque, iguales a las de las licitaciones internacionales. En cada paso hay "
 "menos ofertantes y más compromiso: RFI &gt; RFP &gt; RFQ &gt; RFT.",
 "- <b>RFI (Request for Information):</b> primer paso. El Cliente recoge información general del mercado "
 "y de los suministradores porque aún no puede detallar su petición; le sirve sobre todo para definir sus "
 "requisitos. Se envía a muchos suministradores. <b>No es vinculante.</b>",
 "- <b>RFP (Request for Proposal):</b> invitación formal, en competencia, a presentar ofertas preliminares. "
 "Sin especificación detallada: el Astillero propone soluciones y demuestra capacidad técnica y financiera. "
 "Precio orientativo <b>ROM</b>; puede pedirse la <b>BAFO</b>. Se evalúan calidad y precio. Vinculante pero flexible.",
 "- <b>RFQ (Request for Quotation):</b> solicitud de precio para productos ya definidos, con "
 "especificaciones detalladas para que las ofertas sean comparables. El <b>precio</b> es el criterio principal. Vinculante.",
 "- <b>RFT (Request for Tender):</b> a los mejores preseleccionados se les envía una especificación técnica "
 "detallada con requisitos claramente definidos. Estructura rígida (transparencia y objetividad) y "
 "<b>precio firme</b>.",
 "Nivel de definición: la respuesta a RFP/RFQ equivale a una <b>Fase de Viabilidad</b> (ROM, plan preliminar); "
 "la de RFT, a una <b>Fase de Definición</b>, que fija coste y plazo con riesgo conocido y controlado.",
]),
("2. Indica y describe los factores que influyen en el precio de las Nuevas Construcciones.", [
 "El precio de un buque es «lo que alguien está dispuesto a pagar por él»: depende de su escasez y de su "
 "utilidad para el armador, que espera ganar dinero explotándolo. Lo fija el equilibrio entre la oferta "
 "(astilleros) y la demanda (armadores): con mucha demanda y astilleros saturados sube; con poca, baja.",
 "<b>Lado de los armadores (demanda):</b>",
 "- <b>Flete:</b> si sube, aumentan los beneficios y interesa ampliar la flota.",
 "- <b>Precio de segunda mano:</b> si es alto, la nueva construcción resulta más atractiva aunque tarde.",
 "- <b>Crédito:</b> la facilidad de crédito y la liquidez favorecen la compra.",
 "- <b>Previsión:</b> si las expectativas del mercado son optimistas, el precio es más alto.",
 "<b>Lado de los astilleros (oferta):</b>",
 "- <b>Costes de producción:</b> límite inferior del precio, aunque a veces se baja de él para entrar en "
 "un sector o conseguir carga de trabajo.",
 "- <b>Capacidad:</b> instalaciones disponibles; gradas y diques limitan la producción.",
 "- <b>Divisas:</b> valor de la moneda local frente a la del contrato.",
 "- <b>Carga de trabajo:</b> la inactividad empuja el precio a la baja y la saturación al alza.",
 "Además, el contrato fija el precio y su divisa, los pagos por hitos y si es fijo o revisable; y las "
 "primas estatales ayudan a la difícil financiación de la construcción naval.",
]),
("3. Indica y describe los factores determinantes del Coste.", [
 "Según Stopford, los materiales y equipos suponen entre el <b>50 y el 70 %</b> del coste de construcción; "
 "el resto son costes laborales y costes propios del astillero (financieros, seguros y otros directos). "
 "Los factores determinantes son cuatro:",
 "- <b>Coste de los materiales:</b> según la complejidad del buque puede llegar al 70 % del coste total "
 "(acero, equipos, sistemas, suministros llave en mano).",
 "- <b>Costes laborales y competencia:</b> la mano de obra puede alcanzar el 50 % del coste. El coste por "
 "hora de cada país marca su competitividad frente a otros astilleros.",
 "- <b>Productividad:</b> exige buena gestión y control del proceso. Se mide en <b>horas-hombre por "
 "unidad de trabajo</b> (p. ej., h/t de acero). A más productividad, menos horas y menos coste.",
 "- <b>Cambios de divisas:</b> los costes son directamente proporcionales a los tipos de cambio; sus "
 "fluctuaciones repercuten directamente, sobre todo en equipos comprados en otra moneda.",
 "Conclusión: el astillero controla sobre todo la productividad; materiales y divisas dependen del "
 "mercado, y el coste laboral, del país.",
]),
("4. Citar qué factores condicionan el presupuesto.", [
 "Presupuestar es calcular y negociar por anticipado los ingresos y gastos de diseñar, comprar, construir, "
 "probar y entregar el buque, desde el diseño hasta el fin de la garantía. Incluye mano de obra (en horas), "
 "materiales y otros costes (garantía, seguro de construcción, pruebas, gastos comerciales y garantías bancarias).",
 "<b>Del cliente y del mercado:</b> requisitos del cliente; precios de mercado; tipo de oferta; competencia "
 "en esa oferta; plazo disponible; conocimiento del producto; diseño disponible.",
 "<b>Del producto y de la industria:</b> precios de equipos y materiales; coste de producción; industria "
 "auxiliar y suministros llave en mano; necesidad de socios tecnológicos; dependencia de sistemistas; "
 "influencias políticas.",
 "<b>Planificación (calendario):</b> plazo requerido (duración, carga de trabajo, interferencias con otros "
 "proyectos), variación de precios de materiales y mano de obra en el periodo, y fecha de recepción de los equipos clave.",
 "<b>Incertidumbres y riesgos:</b> imprecisión de la estimación, riesgos del cliente, riesgo país, oferta poco "
 "analizada, producto nuevo, riesgo técnico. Se valoran y se dotan en el <b>margen de contingencias</b>.",
 "Precio = coste del presupuesto + recuperación de gastos generales + margen de contingencias "
 "(primero ROM y luego precio firme).",
]),
("5. Describir los Costes de Gestión de las Existencias.", [
 "Mantener existencias evita roturas de stock y aprovecha descuentos, pero cuesta dinero. La gestión de "
 "inventarios busca minimizar estos costes sin empeorar el servicio a producción:",
 "- <b>Costes de adquisición:</b> el precio de los productos comprados.",
 "- <b>Costes de pedido:</b> costes administrativos de gestionar y realizar los pedidos.",
 "- <b>Costes de ruptura de stock:</b> los que causa la falta de materiales necesarios para producir "
 "(paradas, retrasos).",
 "- <b>Costes de mantenimiento del inventario:</b> los de tener un volumen de existencias en almacén:",
 "&nbsp;&nbsp;· <i>Operativos:</i> personal de almacén, equipos de manipulación y seguros de las existencias.",
 "&nbsp;&nbsp;· <i>De espacio físico:</i> alquiler, amortizaciones, impuestos, seguro del edificio, "
 "calefacción, ventilación, frío.",
 "&nbsp;&nbsp;· <i>Económicos:</i> obsolescencia y depreciación de las existencias.",
 "&nbsp;&nbsp;· <i>Financieros:</i> intereses del capital invertido en existencias.",
 "&nbsp;&nbsp;· <i>Administrativos:</i> personal administrativo y sistema de gestión.",
 "Objetivo: inventario suficiente para que no falte nada a producción, con la mínima inversión y los "
 "mínimos costes de almacenamiento (pérdidas, daños, obsolescencia) y un buen sistema de control.",
]),
("6. Explicar los Indicadores de Inventario: Stock máximo, Mínimo y punto de pedido.", [
 "Sirven para decidir <b>cuándo y cuánto pedir</b> y acercarse al stock óptimo (el de mínimo coste de gestión).",
 "- <b>Stock máximo:</b> la mayor cantidad que conviene tener en almacén según los costes de almacenamiento. "
 "Interesa un inventario alto si almacenar es barato, pedir es caro, hay descuentos por volumen (rappels) o "
 "se esperan subidas de demanda o de precios.",
 "- <b>Stock mínimo o de seguridad:</b> la menor cantidad que se puede mantener; por debajo el riesgo de "
 "ruptura de stock es muy alto. Interesa un inventario bajo si almacenar es caro, pedir es barato, la demanda "
 "es estable, los proveedores son fiables o se esperan bajadas de precio.",
 "- <b>Punto de pedido:</b> nivel de existencias al que se lanza el pedido. Tiene en cuenta el "
 "<b>plazo de aprovisionamiento</b> para que, mientras llega, no se baje del stock de seguridad: "
 "<b>punto de pedido = stock de seguridad + consumo durante el plazo de aprovisionamiento</b>.",
 "<i>Dibujo:</i> diente de sierra de existencias frente al tiempo, con tres líneas horizontales (máximo, "
 "punto de pedido y seguridad): al cruzar el punto de pedido se pide; el stock baja durante el plazo de "
 "aprovisionamiento sin pasar del de seguridad y vuelve al máximo al recibirlo.",
 "Modelos de gestión: Wilson (pedido óptimo), ABC (control según valor) y JIT (stock mínimo).",
]),
("7. Explicar qué es, en qué consiste y cuáles son las funciones principales de la Estrategia Constructiva.", [
 "<b>Qué es:</b> el plan preestablecido con el que el astillero construye el buque. Es la base para "
 "planificar y dirigir todas las actividades de producción e influye en el diseño, los materiales y equipos, "
 "la planificación y la calidad.",
 "<b>En qué consiste:</b> un conjunto de documentos que definen cómo diseñar y construir el buque. Se "
 "elaboran en paralelo al proyecto, desde el diseño conceptual, partiendo de un borrador basado en buques "
 "anteriores. Define cuanto antes la división en <b>productos intermedios</b> y en <b>zonas y etapas</b>. La "
 "desarrolla <b>Ingeniería de Producción</b> (enlace entre diseño y producción) con Oficina Técnica, "
 "Planificación, Producción y Aprovisionamientos, a partir de la documentación contractual, la cuaderna "
 "maestra, la disposición de cámara de máquinas y las rutas principales.",
 "<b>Funciones principales:</b>",
 "- Plan de despiece en bloques (el mayor tamaño posible) y plan de montaje.",
 "- División modular y estrategia de armamento (qué se monta en cada etapa: taller, bloque, grada, a flote).",
 "- Procedimientos de fabricación y soldadura, tolerancias y estudio de maniobras.",
 "- Zonas y áreas, material paramétrico, familias de tubos y módulos, prueba de tanques.",
 "- Estrategias de pintura, andamiado y acomodación; paletización (paquetes de trabajo).",
 "- Planificación, indicadores de producción, calidad y órdenes de trabajo.",
]),
("8. Indicar cuáles son los objetivos que se persiguen con la Estrategia Constructiva.", [
 "La Estrategia Constructiva condiciona el trabajo de todos los departamentos: influye en el diseño y marca "
 "el proceso de construcción y de compras. Persigue cuatro objetivos:",
 "1. <b>Minimizar el contenido de trabajo</b>, reduciendo el número de elementos que hay que fabricar e "
 "instalar.",
 "2. <b>Simplificar los productos intermedios</b>, reduciendo tanto sus contenidos de trabajo como sus "
 "procesos.",
 "3. <b>Incrementar la estandarización</b>, identificando productos intermedios, procesos y procedimientos "
 "de trabajo repetibles.",
 "4. <b>Especializar</b>, estableciendo estaciones de trabajo especializadas en determinados productos "
 "intermedios.",
 "Con ellos se consigue además:",
 "- Llevar el máximo trabajo a las <b>primeras etapas y a taller</b> (armamento adelantado), donde se "
 "trabaja mejor y más barato que a bordo.",
 "- Simplificar la fabricación y el montaje de bloques y reducir el andamiaje.",
 "- Reducir sobrantes de acero gracias al control dimensional.",
 "- Prever la carga de trabajo de cada unidad productiva.",
 "En definitiva, <b>reducir el plazo y el coste de construcción</b> del buque.",
]),
("9. Exponer las Técnicas de Planificación: Gantt, CPM y Pert.", [
 "Planificar es proyectar en el tiempo actividades y recursos: lista de tareas, red de tareas "
 "(secuencia) y asignación de recursos y tiempos.",
 "<b>Gantt (diagrama de barras):</b> filas = actividades, columnas = tiempo; cada barra mide lo que dura. "
 "Planifica y programa a la vez y es muy fácil de entender. Sirve para el control visual del avance. "
 "Inconveniente: <b>no muestra las dependencias</b> entre actividades y ante un retraso no indica dónde actuar.",
 "<b>CPM (Critical Path Method):</b> Du Pont, 1957, plantas químicas. <b>Determinista</b>: duraciones "
 "conocidas que se acortan con más recursos. Red orientada a actividades. Parámetro clave: el "
 "<b>coste</b> (óptimo duración-coste). Adecuado para construcción.",
 "<b>PERT:</b> US Navy, 1958, submarino Polaris. <b>Probabilista</b>: tres estimaciones (optimista, más "
 "probable y pesimista); te = (to + 4tm + tp)/6 y σ² = ((tp − to)/6)². Red orientada a sucesos. "
 "Parámetro clave: el <b>tiempo</b>. Adecuado para I+D sin antecedentes.",
 "PERT y CPM separan planificación y programación y calculan el <b>camino crítico</b>: el más largo, "
 "sin holguras (10-20 % de las actividades). Índice de criticidad normal: 5-25 %; por encima, red rígida.",
]),
("10. Explicar en qué consisten las Curvas de Producción Acumulada, Curvas «S».", [
 "Representan el <b>avance acumulado</b> de un proyecto o actividad: en el eje Y los recursos o unidades de "
 "producción acumulados (% de horas, planos, toneladas de acero, metros de soldadura) y en el eje X el tiempo.",
 "Tienen <b>forma de S</b>: poca pendiente al principio y al final y mucha en la parte central, porque el "
 "ritmo de trabajo es menor al arrancar y al terminar.",
 "Se compara la curva <b>real</b> con la <b>planificada</b> (línea base) para detectar desviaciones y "
 "tomar acciones correctivas:",
 "- <b>Desviación en plazo:</b> segmento <b>horizontal</b> entre el avance real y el planificado.",
 "- <b>Desviación en coste:</b> segmento <b>vertical</b> entre el avance real (presupuesto realizado) y el "
 "coste real incurrido.",
 "Dan información <b>cuantitativa</b> (cuántos recursos se han aplicado, p. ej. planos circulados) y "
 "<b>cualitativa</b> (si son los previstos en la Estrategia Constructiva). Se hacen por oficios (acero, "
 "armamento, acomodación, electricidad) y la línea base puede replanificarse.",
 "<i>Dibujo:</i> dos curvas S, la planificada y la real por debajo, marcando el retraso en horizontal.",
 "Son la base del <b>Valor Ganado (EVMS)</b>, que integra plazo y coste en una línea base monetaria.",
]),
("11. Exponer la secuencia que se sigue en el Protocolo de la Entrega.", [
 "La <b>entrega</b> es el traspaso de la propiedad del buque del astillero al armador, tras las pruebas a "
 "satisfacción de ambos y la entrega de la documentación. El contrato fija el plazo para hacerla desde que el "
 "buque cumple los requisitos (normalmente <b>5 a 15 días</b>).",
 "<b>Antecedentes:</b> el inicio de las pruebas oficiales de mar, decisión soberana del constructor, "
 "desencadena la entrega o el rechazo. El astillero entrega el libro-protocolo de pruebas y se reúnen los "
 "certificados de la sociedad de clasificación, pero eso no equivale a buque terminado: el armador debe "
 "aceptar o rechazar <b>por escrito</b> en el plazo del contrato.",
 "<b>Secuencia del protocolo:</b>",
 "1. Traspaso y aceptación de toda la <b>documentación</b> debidamente legalizada.",
 "2. <b>Cambio de bandera</b> astillero/armador, o del país de abanderamiento si es distinto.",
 "3. <b>Cancelación del seguro</b> que el astillero contrató para la construcción.",
 "4. Envío de la documentación avalada del <b>abono de los pagos pendientes</b>.",
 "Documentos clave: protocolo de aceptación y entrega, certificados de clasificación, certificado de "
 "construcción, certificado de libre de cargas, protocolo de pruebas, inventario de repuestos, planos, "
 "<i>bill of sale</i> y baja en el registro de buques en construcción.",
 "Tras la firma pasa la titularidad al armador y empieza la <b>garantía</b> (normalmente 12 meses).",
]),
("12. Describir las fases del Expediente de Construcción de un buque.", [
 "Es la tramitación administrativa que lleva el buque desde la solicitud de construcción hasta su "
 "matrícula definitiva en la Marina Mercante (DGMM). Tiene cinco fases:",
 "1. <b>Tramitación:</b> la inicia el astillero. Admitido el anteproyecto, el buque se clasifica en su grupo "
 "SOLAS (SEVIMAR) y se inscribe en el registro de buques en construcción.",
 "2. <b>Botadura:</b> el permiso se pide al Comandante de Marina con al menos <b>15 días</b> de antelación, "
 "con informe de la Inspección de Buques. Ya a flote recibe su distintivo y la lista de inscripción.",
 "3. <b>Pruebas oficiales:</b> se piden a la Comandancia de Marina con al menos <b>10 días</b> de "
 "antelación, tras aprobarse los cálculos de estabilidad para las condiciones de prueba.",
 "4. <b>Rol Provisional:</b> si las pruebas son satisfactorias, lo pide el armador con el acta notarial de "
 "inicio de matriculación, las actas de pruebas y estabilidad y los certificados (arqueo, francobordo, "
 "navegabilidad, SEVIMAR, radio, sanitario...). Vale <b>3 meses</b>.",
 "5. <b>Matrícula y Rol Definitivo:</b> a los <b>dos meses</b> del rol provisional el armador pide la "
 "matrícula definitiva con la escritura de entrega y el certificado de valoración. Se inscribe en el "
 "Registro Mercantil y se entregan el Rol Definitivo y la <b>Patente de Navegación</b>.",
]),
("13. Explica cuáles son y en qué consisten los Procedimientos y Metodologías para reducir la pérdida de capacidades durante el ciclo de vida de los buques.", [
 "Los buques son caros, complejos y de vida muy larga (~30 años), y pierden prestaciones por degradación y "
 "por <b>obsolescencias</b>: los componentes COTS duran mucho menos que el buque, los suministradores "
 "desaparecen, cambian los requisitos y se pierde personal. El <b>Apoyo al Ciclo de Vida (ACV)</b> busca "
 "maximizar la disponibilidad, mantener capacidades y optimizar coste/eficacia mediante tres procedimientos:",
 "1. <b>Ingeniería de apoyo al ciclo de vida:</b> ingeniería de sistemas desde el diseño conceptual hasta "
 "la baja, equilibrando factores operativos, económicos y logísticos. En el diseño considera fiabilidad, "
 "mantenibilidad, apoyo logístico y coste del ciclo de vida. Objetivos: realimentar con datos reales, "
 "mantenimiento estructurado (<b>RCM</b>), gestión de obsolescencias y control de la configuración.",
 "2. <b>Logística basada en las prestaciones (PBL):</b> el usuario <b>paga por resultados, no por "
 "recursos</b>; el contratista mantiene los sistemas operativos y cobra según la operatividad lograda. "
 "Tiene barreras técnicas, contractuales y culturales, por lo que se usan contratos de transición.",
 "3. <b>Programas de refresco de tecnología (TRP):</b> reemplazo continuo de elementos, sobre todo COTS, "
 "para mantener las prestaciones al día.",
 "Ventajas: carga estable para el astillero, se evitan modernizaciones de media vida y baja el coste del "
 "ciclo de vida.",
]),
("14. Explica en qué consisten los Programas de Refresco de Tecnología (TRP) e indica ejemplos de posibles acciones.", [
 "Los TRP responden a la evolución de las necesidades y a las obsolescencias tecnológicas. Consisten en el "
 "<b>reemplazo continuo de elementos</b> de un sistema, sobre todo los <b>COTS</b>, para mantener sus "
 "prestaciones al día según lo que necesite el usuario, dentro de lo técnica y económicamente posible. "
 "Hay cuatro tipos de acción:",
 "1. <b>Actualización de tecnología:</b> productos nuevos para evitar la obsolescencia, sin mejorar "
 "apenas las prestaciones. <i>Ej.:</i> nueva versión de software o sustituir un equipo descatalogado por "
 "el compatible de la siguiente generación.",
 "2. <b>Mejora de tecnología:</b> nueva generación de un producto que mejora la efectividad. <i>Ej.:</i> "
 "cambiar displays analógicos por displays digitales integrados.",
 "3. <b>Inserción de tecnología:</b> un producto nuevo que aporta una <b>capacidad nueva</b>. <i>Ej.:</i> "
 "añadir un encriptador de datos a las comunicaciones o un sistema de visión nocturna.",
 "4. <b>Mejora del diseño:</b> modificar un producto existente para reducir su coste de ciclo de vida. "
 "<i>Ej.:</i> cambiar las formas del casco para reducir la resistencia y ahorrar combustible.",
 "Reducen el coste del ciclo de vida, pero pueden ser caros si obligan a recertificar el sistema, por lo "
 "que se decide con una metodología de máxima relación efectividad/coste.",
]),
]

W, H = A4
M = 1.6 * cm
half = (H - 2 * M) / 2
frames = [Frame(M, M + half + 0.15 * cm, W - 2 * M, half - 0.15 * cm, id='arriba', showBoundary=0),
          Frame(M, M, W - 2 * M, half - 0.15 * cm, id='abajo', showBoundary=0)]


def deco(c, d):
    c.saveState()
    c.setStrokeColor(colors.grey); c.setDash(3, 3)
    c.line(M, M + half, W - M, M + half)
    c.setFont('Helvetica', 7.5); c.setFillColor(colors.grey)
    c.drawString(M, H - M + 0.45 * cm, 'PICB · Segunda Prueba · respuestas en media cara (T4-2 a T7-2)')
    c.drawRightString(W - M, M - 0.6 * cm, f'{d.page}')
    c.restoreState()


doc = BaseDocTemplate(OUT, pagesize=A4, leftMargin=M, rightMargin=M, topMargin=M, bottomMargin=M,
                      title='PICB Segunda Prueba - Respuestas en media cara')
doc.addPageTemplates([PageTemplate(id='media', frames=frames, onPage=deco)])

story = []
for i, (pregunta, parrafos) in enumerate(R):
    story.append(Paragraph(pregunta, q))
    for t in parrafos:
        story.append(Paragraph(t, bul if re.match(r'^(- |\d\. |&nbsp;)', t) else base))
    if i < len(R) - 1:
        story.append(FrameBreak())
doc.build(story)

paginas = len(PdfReader(OUT).pages)
for pregunta, parrafos in R:
    palabras = len(re.sub(r'<[^>]+>|&\w+;', ' ', ' '.join(parrafos)).split())
    print(f'{palabras:4d} palabras · {pregunta[:70]}')
print(f'{paginas} páginas')
if paginas != (len(R) + 1) // 2:
    sys.exit('Alguna respuesta no cabe en media cara')
