"""Genera la hoja Excel de apoyo para la parte Femap del examen de DEN.

Uso:  python3 generar_excel_femap.py  ->  crea practica_femap_DEN.xlsx al lado.
Todo en mm, N y MPa. Las celdas amarillas son datos que puedes cambiar.
"""
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill

AMARILLO = PatternFill("solid", fgColor="FFF2CC")
VERDE = PatternFill("solid", fgColor="E2EFDA")
GRIS = PatternFill("solid", fgColor="D9D9D9")
NEGRITA = Font(bold=True)


def titulo(ws, celda, texto):
    ws[celda] = texto
    ws[celda].font = Font(bold=True, size=13)


def cabecera(ws, fila, textos, col=1):
    for i, t in enumerate(textos):
        c = ws.cell(row=fila, column=col + i, value=t)
        c.font = NEGRITA
        c.fill = GRIS
        c.alignment = Alignment(wrap_text=True, vertical="center")


wb = Workbook()

# ---------------------------------------------------------------- Instrucciones
ws = wb.active
ws.title = "Instrucciones"
lineas = [
    "Hoja de apoyo para la parte Femap del examen de DEN (mm, N, MPa)",
    "",
    "1. 'Teoria_depositos': valores teóricos de pared delgada para comparar con Femap. Cambia las celdas amarillas.",
    "2. 'Pegar_Femap': pega aquí la tabla copiada del Data Table de Femap (ID en A, valor en B; X, Y, Z opcionales en C:E).",
    "   Arriba salen solos el máximo, el mínimo, su ID y su posición. Cambia la zona con el filtro de radio/X si quieres.",
    "3. 'Tension_punto': escribe σx, σy, τxy de un elemento (Top y Bottom) y te da principales, τmax y von Mises.",
    "4. 'Desplazamientos': escribe los desplazamientos de los nodos extremos y te da ΔL, ΔR y ΔD.",
    "5. 'Tension_3D': matriz 3D (o 2D con σz=τxz=τyz=0) → principales, von Mises y deformaciones por Hooke.",
    "6. 'Viga_voladizo': teoría de la viga en voladizo de tubo cuadrado (control 12-12-2025).",
    "",
    "OJO: usa el Output Set estático 'NX NASTRAN Case 1'. Los 'Eigenvalue' son modos de pandeo:",
    "sus desplazamientos están normalizados (máximo = 1) y NO son milímetros.",
]
for i, t in enumerate(lineas, start=1):
    ws.cell(row=i, column=1, value=t)
ws["A1"].font = Font(bold=True, size=13)
ws.column_dimensions["A"].width = 120

# ------------------------------------------------------------ Teoria_depositos
ws = wb.create_sheet("Teoria_depositos")
titulo(ws, "A1", "Depósitos a presión: teoría de pared delgada (comparar con Femap)")
cabecera(ws, 3, ["Dato", "Examen 25-11-2024\n(tapas planas)", "Examen 10-01-2025\n(cabezas semiesféricas)", "Unidad", "Nota"])
datos = [
    ("R  radio", 1000, 1000, "mm", ""),
    ("e  espesor", 12, 25, "mm", ""),
    ("P  presión", 1, 1, "MPa", ""),
    ("L  longitud del cilindro", 2000, 2000, "mm", "Comprueba en el modelo si es la del cilindro o la total"),
    ("E  módulo de Young", 200000, 200000, "MPa", "AISI 1022 de la biblioteca de Femap ≈ 2,0e5 MPa: míralo en Model → Material"),
    ("μ  Poisson", 0.29, 0.29, "-", "Femap AISI 1022 ≈ 0,29 (A24 en clase: 0,3)"),
]
for i, (n, a, b, u, nota) in enumerate(datos, start=4):
    ws.cell(row=i, column=1, value=n)
    for col, v in ((2, a), (3, b)):
        c = ws.cell(row=i, column=col, value=v)
        c.fill = AMARILLO
    ws.cell(row=i, column=4, value=u)
    ws.cell(row=i, column=5, value=nota)
# R=4 e=5 P=6 L=7 E=8 mu=9
res = [
    ("CILINDRO lejos de los bordes", None, "", ""),
    ("σ tangencial (circunferencial) = P·R/e", "={c}6*{c}4/{c}5", "MPa", "La mayor del cilindro"),
    ("σ longitudinal = P·R/(2e)", "={c}6*{c}4/(2*{c}5)", "MPa", "La mitad de la tangencial"),
    ("σ radial", "=0", "MPa", "Tensión plana: despreciable"),
    ("von Mises membrana", "=SQRT({c}12^2+{c}13^2-{c}12*{c}13)", "MPa", "= (√3/2)·σt"),
    ("ΔR = R/E·(σt − μ·σl)", "={c}4/{c}8*({c}12-{c}9*{c}13)", "mm", "Crece"),
    ("ΔD = 2·ΔR", "=2*{c}16", "mm", ""),
    ("ΔL cilindro = L/E·(σl − μ·σt)", "={c}7/{c}8*({c}13-{c}9*{c}12)", "mm", "Crece si σl > μ·σt"),
    ("Δe = e/E·(−μ·(σt+σl))", "={c}5/{c}8*(-{c}9*({c}12+{c}13))", "mm", "Femap (lámina 2D) no lo calcula: el espesor no cambia"),
    ("SEMIESFERA (cabeza)", None, "", ""),
    ("σ = P·R/(2e) en las dos direcciones", "={c}6*{c}4/(2*{c}5)", "MPa", "Mitad que la tangencial del cilindro"),
    ("ΔR esfera = R/E·σ·(1−μ)", "={c}4/{c}8*{c}21*(1-{c}9)", "mm", "Crece menos que el cilindro → flexión local en la unión"),
    ("TAPA PLANA circular (solo examen 2024)", None, "", ""),
    ("D = E·e³/(12(1−μ²))", "={c}8*{c}5^3/(12*(1-{c}9^2))", "N·mm", "Rigidez de placa"),
    ("Empotrada: σ radial en el borde = 6·(P·R²/8)/e²", "=6*({c}6*{c}4^2/8)/{c}5^2", "MPa", "Cota de la tensión en la unión tapa-cilindro"),
    ("Empotrada: σ en el centro = 6·((1+μ)P·R²/16)/e²", "=6*((1+{c}9)*{c}6*{c}4^2/16)/{c}5^2", "MPa", ""),
    ("Apoyada: σ en el centro = 6·((3+μ)P·R²/16)/e²", "=6*((3+{c}9)*{c}6*{c}4^2/16)/{c}5^2", "MPa", "Femap debe quedar entre empotrada y apoyada"),
    ("Empotrada: flecha centro = P·R⁴/(64·D)", "={c}6*{c}4^4/(64*{c}24)", "mm", ""),
    ("Apoyada: flecha centro = (5+μ)/(1+μ)·P·R⁴/(64·D)", "=(5+{c}9)/(1+{c}9)*{c}6*{c}4^4/(64*{c}24)", "mm", "Flecha >> e: la teoría lineal ya no vale"),
]
fila = 11
for n, f, u, nota in res:
    ws.cell(row=fila, column=1, value=n)
    if f is None:
        ws.cell(row=fila, column=1).font = NEGRITA
    else:
        for col, letra in ((2, "B"), (3, "C")):
            c = ws.cell(row=fila, column=col, value=f.format(c=letra))
            c.fill = VERDE
            c.number_format = "0.0000"
        ws.cell(row=fila, column=4, value=u)
        ws.cell(row=fila, column=5, value=nota)
    fila += 1
ws.column_dimensions["A"].width = 52
ws.column_dimensions["B"].width = 20
ws.column_dimensions["C"].width = 22
ws.column_dimensions["D"].width = 8
ws.column_dimensions["E"].width = 70
ws.row_dimensions[3].height = 32

# ----------------------------------------------------------------- Pegar_Femap
ws = wb.create_sheet("Pegar_Femap")
titulo(ws, "A1", "Pega aquí la tabla de Femap (desde la fila 12)")
ws["A2"] = "Magnitud pegada:"
ws["B2"] = "Plate Top VonMises Stress"
ws["B2"].fill = AMARILLO
ws["A3"] = "Filtro opcional: solo filas con columna"
ws["B3"] = "C"
ws["B3"].fill = AMARILLO
ws["C3"] = "entre"
ws["D3"] = -1e9
ws["D3"].fill = AMARILLO
ws["E3"] = "y"
ws["F3"] = 1e9
ws["F3"].fill = AMARILLO
ws["G3"] = "(ej.: X entre 300 y 1700 para quedarte con el centro del cilindro, lejos de bordes y apoyos)"

cabecera(ws, 5, ["Resultado", "Valor", "ID", "X", "Y", "Z"])
rng = "B12:B20000"
ws["A6"] = "Máximo (todo)"
ws["B6"] = f"=MAX({rng})"
ws["A7"] = "Mínimo (todo)"
ws["B7"] = f"=MIN({rng})"
ws["A8"] = "Máximo (filtrado)"
ws["B8"] = f'=_xlfn.MAXIFS({rng},INDIRECT($B$3&"12:"&$B$3&"20000"),">="&$D$3,INDIRECT($B$3&"12:"&$B$3&"20000"),"<="&$F$3)'
ws["A9"] = "Mínimo (filtrado)"
ws["B9"] = f'=_xlfn.MINIFS({rng},INDIRECT($B$3&"12:"&$B$3&"20000"),">="&$D$3,INDIRECT($B$3&"12:"&$B$3&"20000"),"<="&$F$3)'
for r in range(6, 10):
    ws.cell(row=r, column=2).fill = VERDE
    for col, letra in ((3, "A"), (4, "C"), (5, "D"), (6, "E")):
        ws.cell(row=r, column=col, value=f'=IFERROR(INDEX({letra}12:{letra}20000,MATCH(B{r},{rng},0)),"")').fill = VERDE
ws["A10"] = "Nº de filas pegadas"
ws["B10"] = "=COUNT(B12:B20000)"
cabecera(ws, 11, ["ID (nodo/elemento)", "Valor", "X", "Y", "Z"])
ws.column_dimensions["A"].width = 26
for col in "BCDEF":
    ws.column_dimensions[col].width = 16
ws.freeze_panes = "A12"

# --------------------------------------------------------------- Tension_punto
ws = wb.create_sheet("Tension_punto")
titulo(ws, "A1", "Matriz de tensiones en un punto (tensión plana) → principales y von Mises")
ws["A2"] = "Lee en Femap, para el MISMO elemento y la MISMA cara: Plate Top X Normal, Y Normal y XY Shear (y lo mismo en Bot)."
cabecera(ws, 4, ["", "Top", "Bottom", "Unidad"])
ent = [("σx", 64.38, 64.38), ("σy", 64.34, 64.34), ("τxy", -29.7, -29.7)]
for i, (n, a, b) in enumerate(ent, start=5):
    ws.cell(row=i, column=1, value=n)
    for col, v in ((2, a), (3, b)):
        ws.cell(row=i, column=col, value=v).fill = AMARILLO
    ws.cell(row=i, column=4, value="MPa")
sal = [
    ("σ media = (σx+σy)/2", "=({c}5+{c}6)/2"),
    ("Radio de Mohr = √(((σx−σy)/2)²+τxy²)", "=SQRT((({c}5-{c}6)/2)^2+{c}7^2)"),
    ("σ1 = media + radio", "={c}9+{c}10"),
    ("σ2 = media − radio", "={c}9-{c}10"),
    ("τ max en el plano = radio", "={c}10"),
    ("von Mises = √(σx²+σy²−σx·σy+3τxy²)", "=SQRT({c}5^2+{c}6^2-{c}5*{c}6+3*{c}7^2)"),
    ("Comprobación: √(σ1²+σ2²−σ1·σ2)", "=SQRT({c}11^2+{c}12^2-{c}11*{c}12)"),
    ("Ángulo principal θp (grados)", "=DEGREES(0.5*ATAN2({c}5-{c}6,2*{c}7))"),
]
for i, (n, f) in enumerate(sal, start=9):
    ws.cell(row=i, column=1, value=n)
    for col, letra in ((2, "B"), (3, "C")):
        c = ws.cell(row=i, column=col, value=f.format(c=letra))
        c.fill = VERDE
        c.number_format = "0.00"
    ws.cell(row=i, column=4, value="MPa" if "θ" not in n else "°")
ws["A18"] = "Matriz que se escribe en el examen:  [T] = [[σx, τxy], [τxy, σy]]  (MPa)"
ws["A19"] = ("Ejemplo precargado: valores de la solución de enero 2025. Con ellos von Mises sale ≈ 82 MPa; "
             "la solución escribe 42 MPa porque usa √(½(σ1−σ2)²), que no es von Mises en tensión plana.")
ws.column_dimensions["A"].width = 48
ws.column_dimensions["B"].width = 14
ws.column_dimensions["C"].width = 14

# ------------------------------------------------------------ Desplazamientos
ws = wb.create_sheet("Desplazamientos")
titulo(ws, "A1", "Cambios dimensionales a partir de desplazamientos nodales (Output Set estático)")
ws["A2"] = "Escribe el desplazamiento de los nodos indicados en la dirección del eje del depósito y en la radial."
cabecera(ws, 4, ["Dato", "Valor", "Unidad", "Cómo leerlo en Femap"])
d = [
    ("Desplazamiento axial extremo A", 0.0, "mm", "T1 (si el eje es X) o T3 (si es Z) del nodo del polo/tapa en un extremo"),
    ("Desplazamiento axial extremo B", 0.0, "mm", "Igual en el otro extremo. Si el modelo tiene simetría, B = plano de simetría (0)"),
    ("¿Modelo con simetría a mitad de longitud? (1 = sí, 0 = no)", 1, "-", "Si sí, el depósito real se alarga el doble"),
    ("Desplazamiento radial de un nodo del cilindro", 0.0, "mm", "Con un CSys cilíndrico: T1 = radial. Sin él: √(T1²+T2²) en un nodo a 45°, o T1 en un nodo sobre el eje X"),
]
for i, (n, v, u, como) in enumerate(d, start=5):
    ws.cell(row=i, column=1, value=n)
    ws.cell(row=i, column=2, value=v).fill = AMARILLO
    ws.cell(row=i, column=3, value=u)
    ws.cell(row=i, column=4, value=como)
calc = [
    ("ΔL del depósito", "=IF(B7=1,2,1)*(B5-B6)", "mm"),
    ("ΔR", "=B8", "mm"),
    ("ΔD = 2·ΔR", "=2*B8", "mm"),
]
for i, (n, f, u) in enumerate(calc, start=10):
    ws.cell(row=i, column=1, value=n).font = NEGRITA
    c = ws.cell(row=i, column=2, value=f)
    c.fill = VERDE
    c.number_format = "0.00000"
    ws.cell(row=i, column=3, value=u)
ws["A14"] = "Compara con 'Teoria_depositos' (filas ΔR, ΔD y ΔL). Si salen órdenes de magnitud distintos, revisa unidades y Output Set."
ws.column_dimensions["A"].width = 58
ws.column_dimensions["B"].width = 14
ws.column_dimensions["D"].width = 100

# ----------------------------------------------------------------- Tension_3D
ws = wb.create_sheet("Tension_3D")
titulo(ws, "A1", "Matriz de tensiones 3D → principales, von Mises y matriz de deformación (Hooke)")
ws["A2"] = ("Modelo 3D (sólidos): Femap da Solid X/Y/Z Normal y XY/YZ/ZX Shear. "
            "Para 2D pon σz = τxz = τyz = 0. Precargado: punto A del modelo 3D, control 12-12-2025.")
cabecera(ws, 4, ["Dato", "Valor", "Unidad"])
ent3 = [("σx", 2.2501), ("σy", 0.455), ("σz", 0.7485), ("τxy", -3.48e-4), ("τxz", 0.03906), ("τyz", -0.09082),
        ("E", 200000), ("μ", 0.29)]
for i, (n, v) in enumerate(ent3, start=5):
    ws.cell(row=i, column=1, value=n)
    ws.cell(row=i, column=2, value=v).fill = AMARILLO
    ws.cell(row=i, column=3, value="-" if n == "μ" else "MPa")
# B5 sx, B6 sy, B7 sz, B8 txy, B9 txz, B10 tyz, B11 E, B12 mu
calc3 = [
    ("I1 = σx+σy+σz", "=B5+B6+B7", "MPa"),                                                    # 14
    ("I2", "=B5*B6+B6*B7+B7*B5-B8^2-B9^2-B10^2", "MPa²"),                                   # 15
    ("I3 = det[T]", "=B5*B6*B7+2*B8*B9*B10-B5*B10^2-B6*B9^2-B7*B8^2", "MPa³"),             # 16
    ("p (auxiliar)", "=B14^2/9-B15/3", ""),                                                  # 17
    ("q (auxiliar)", "=B14^3/27-B14*B15/6+B16/2", ""),                                       # 18
    ("φ (auxiliar)", "=IF(B17<=0,0,ACOS(MAX(-1,MIN(1,B18/B17^1.5)))/3)", "rad"),            # 19
    ("σ1", "=B14/3+2*SQRT(MAX(B17,0))*COS(B19)", "MPa"),                                    # 20
    ("σ2", "=B14/3+2*SQRT(MAX(B17,0))*COS(B19-2*PI()/3)", "MPa"),                           # 21
    ("σ3", "=B14/3+2*SQRT(MAX(B17,0))*COS(B19+2*PI()/3)", "MPa"),                           # 22
    ("von Mises (componentes)", "=SQRT(0.5*((B5-B6)^2+(B6-B7)^2+(B7-B5)^2)+3*(B8^2+B9^2+B10^2))", "MPa"),  # 23
    ("von Mises (principales, comprobación)", "=SQRT(0.5*((B20-B21)^2+(B21-B22)^2+(B22-B20)^2))", "MPa"),  # 24
    ("τ max = (σ1−σ3)/2", "=(MAX(B20:B22)-MIN(B20:B22))/2", "MPa"),                          # 25
    ("G = E/(2(1+μ))", "=B11/(2*(1+B12))", "MPa"),                                           # 26
    ("εx = (σx − μ(σy+σz))/E", "=(B5-B12*(B6+B7))/B11", "-"),                                # 27
    ("εy = (σy − μ(σx+σz))/E", "=(B6-B12*(B5+B7))/B11", "-"),
    ("εz = (σz − μ(σx+σy))/E", "=(B7-B12*(B5+B6))/B11", "-"),
    ("γxy = τxy/G   (εxy del tensor = γxy/2)", "=B8/B26", "-"),
    ("γxz = τxz/G", "=B9/B26", "-"),
    ("γyz = τyz/G", "=B10/B26", "-"),
]
for i, (n, f, u) in enumerate(calc3, start=14):
    ws.cell(row=i, column=1, value=n)
    c = ws.cell(row=i, column=2, value=f)
    c.fill = VERDE
    c.number_format = "0.0000" if i < 27 else "0.000E+00"
    ws.cell(row=i, column=3, value=u)
ws["A35"] = ("Matriz de deformación (tensor) = [[εx, γxy/2, γxz/2], [·, εy, γyz/2], [·, ·, εz]]. "
             "En vector de Voigt se escribe con γ completo.")
ws["A36"] = ("Ojo: en el control 12-12-2025 la solución da para el modelo 2D σVM = σ1 = 2,0169; "
             "con σ1 = 2,0169 y σ2 = 0,4788 la fórmula da ≈ 1,83 MPa (pon σz = τxz = τyz = 0 aquí y compruébalo).")
ws.column_dimensions["A"].width = 46
ws.column_dimensions["B"].width = 16

# --------------------------------------------------------------- Viga_voladizo
ws = wb.create_sheet("Viga_voladizo")
titulo(ws, "A1", "Viga en voladizo de tubo cuadrado (control 12-12-2025): teoría para comparar con 1D, 2D y 3D")
cabecera(ws, 3, ["Dato", "Valor", "Unidad"])
entv = [("Lado exterior b", 200, "mm"), ("Espesor t", 20, "mm"), ("Longitud L", 2000, "mm"),
        ("Carga transversal en la punta F", 1000, "N"), ("Compresión en la punta N", 1000, "N"),
        ("E", 200000, "MPa"), ("μ", 0.29, "-")]
for i, (n, v, u) in enumerate(entv, start=4):
    ws.cell(row=i, column=1, value=n)
    ws.cell(row=i, column=2, value=v).fill = AMARILLO
    ws.cell(row=i, column=3, value=u)
# B4 b, B5 t, B6 L, B7 F, B8 N, B9 E, B10 mu
calcv = [
    ("Área A = b² − (b−2t)²", "=B4^2-(B4-2*B5)^2", "mm²"),                                   # 12
    ("Inercia I = (b⁴ − (b−2t)⁴)/12", "=(B4^4-(B4-2*B5)^4)/12", "mm⁴"),                       # 13
    ("Momento en el empotramiento M = F·L", "=B7*B6", "N·mm"),                                 # 14
    ("σ Navier en el canto = M·(b/2)/I", "=B14*(B4/2)/B13", "MPa"),                            # 15
    ("σ axil = N/A (compresión)", "=-B8/B12", "MPa"),                                         # 16
    ("σx canto traccionado (punto A si la carga es hacia abajo)", "=B15+B16", "MPa"),         # 17
    ("σx canto comprimido", "=-B15+B16", "MPa"),                                              # 18
    ("Flecha en la punta = F·L³/(3EI)", "=B7*B6^3/(3*B9*B13)", "mm"),                         # 19
    ("Giro en la punta = F·L²/(2EI)", "=B7*B6^2/(2*B9*B13)", "rad"),                         # 20
    ("Acortamiento = N·L/(EA)", "=B8*B6/(B9*B12)", "mm"),                                    # 21
    ("Q (momento estático de media sección)", "=B4*B4/2*B4/4-(B4-2*B5)*(B4/2-B5)*(B4/2-B5)/2", "mm³"),  # 22
    ("τ max en el eje neutro = F·Q/(I·2t)", "=B7*B22/(B13*2*B5)", "MPa"),                     # 23
    ("τ en el punto A (canto, Jourawski)", "=0", "MPa"),
]
for i, (n, f, u) in enumerate(calcv, start=12):
    ws.cell(row=i, column=1, value=n)
    c = ws.cell(row=i, column=2, value=f)
    c.fill = VERDE
    c.number_format = "0.0000E+00" if u in ("mm⁴", "N·mm", "mm³", "rad") else "0.0000"
    ws.cell(row=i, column=3, value=u)
ws["A26"] = ("Solución del control: 1D → δ = [−6,84e−4; 0,1707; 0; 0; 0; 1,522e−4], σx(A) = 2,4712 MPa. "
             "Comparar con acortamiento, flecha, giro y σx de arriba.")
ws.column_dimensions["A"].width = 58
ws.column_dimensions["B"].width = 16

salida = Path(__file__).with_name("practica_femap_DEN.xlsx")
wb.save(salida)
print("Creado", salida)
