# Parte práctica de DEN: sacar resultados de Femap y pasarlos a Excel

Material de esta carpeta:

| Fichero | Qué es |
|---|---|
| `Examen_25-11-2024_enunciado.pdf` / `_solucion.pdf` | Control 1: depósito cilíndrico con **tapas planas** |
| `examen_2024_deposito_tapas_planas.modfem` | Su modelo Femap (mm, eje del cilindro = **Z**, tapa en Z = 0) |
| `Examen_ordinario_10-01-2025_y_solucion.pdf` | Ordinario: depósito con **cabezas semiesféricas**, e = 25 mm |
| `examen_2025_cascara_cuarto.modfem` / `_360.modfem` | Sus modelos: un cuarto y completo (eje = **X**) |
| `Examen_control_12-12-2025_y_solucion.pdf` | Control: viga en voladizo de tubo cuadrado con modelos **1D, 2D y 3D** |
| `Examen_extraordinario_03-07-2026_enunciado.pdf` / `_y_solucion.pdf` | Extraordinario: recipiente de sección **elíptica** con cabezas paraboloides |
| `practica_femap_DEN.xlsx` | Hoja Excel de apoyo (la genera `generar_excel_femap.py`) |

Los modelos Femap de 2025-12 y 2026-07 no están aquí: súbelos si los tienes.

Todo va en **mm, N y MPa** (1 MPa = 1 N/mm²). El material de los modelos es *AISI Carbon Steel 1022 Hot Rolled* de la biblioteca de Femap (el «A24»). Míralo en **Model → Material → Edit** y pon su E y su μ en el Excel (el modelo de 2024 trae μ = 0,29).

> No he podido abrir Femap aquí. Los menús de los apartados **A** y **1** están confirmados con las capturas del profesor (`../femap_profesor/`, Femap 2412 Student). Los del Data Table, Query y Transform salen de la guía de Femap de la rama y no aparecen en esas capturas: si algún nombre no coincide, busca el equivalente en el mismo menú. Los números que doy son **teóricos** (calculados en el Excel), no leídos del modelo.

## A. Antes del examen: licencia y prueba (guías del profesor)

**Licencia** (`../femap_profesor/Femap_licencia.pdf`). Si al abrir Femap no te pide el `license.dat`:

1. **Help → Manage Licensing…**
2. License Type: **FlexLM License Server**.
3. En **License Location** pulsa los **tres puntos (…)**, aunque el círculo ya esté en verde.
4. Se abre la carpeta `C:\Program Files\Siemens\Femap 2412 Student`: elige **license.dat** → **Abrir**.
5. **Connect** → **OK**. Debe salir «Successful Connection».

**Prueba de que calcula** (`../femap_profesor/Prueba_femap.pdf`, con una viga en voladizo de 1000 N):

1. **Model → Analysis…** → en el Analysis Set Manager, **New…**
2. Ponle un **título que reconozcas** (lo recomienda el profe, para no confundir Output Sets), Analysis Program **Simcenter Nastran**, Analysis Type **1..Static** → **OK**.
3. **Analyze**. Se abre el Nastran Analysis Monitor y debe terminar en «Completed Successfully».
4. Sigue con el apartado 1 para ver la deformada. Si la viga se mueve en la animación, todo funciona.

Hazlo en casa con el modelo de un examen anterior antes del día del examen.

---

## 0. Lo primero: elegir el Output Set correcto

Los modelos de 2025 guardan **dos tipos** de resultados:

- **NX NASTRAN Case 1** (en los modelos que calcules tú con Femap 2412 se llama **Simcenter NASTRAN Case 1**): análisis **estático**. Es el que vale para tensiones y cambios de dimensiones.
- **Eigenvalue 1 −10,78…** (o −7,69 / −7,90): un modo de **pandeo**. Sus desplazamientos están **normalizados** (el máximo vale 1), así que **no son milímetros**. Solo sirven para ver la forma de pandeo y el factor de carga.

**F5 (View → Select) → Deformed and Contour Data… → Output Set → NX NASTRAN Case 1.**

> Las capturas de la solución de enero de 2025 ponen *Output Set: Eigenvalue 1 −10.78063*. Por eso dan ΔL = −0,00644 mm y ΔR = +0,000643 mm, que no se parecen a la teoría (ΔD ≈ +0,34 mm). En tu examen usa el caso estático y compáralo con la teoría.

## 1. Ver los resultados en colores (para la captura)

Ruta de las capturas del profesor: **View → Select…** (F5) → **Deformed and Contour Data…** → **Output Set** (el de tu análisis) → **Output Vectors → Deform: Total Translation** → **OK**. En la ventana View Select marca **Deformed Style: Animate** (o *Deform*) y **Contour Style: Contour** → **OK**.

En **Deformed and Contour Data…**:

1. **Deform**: `Total Translation` o una componente (`T1`, `T2`, `T3` = desplazamiento en X, Y, Z).
2. **Contour**: la magnitud que pidan:
   - `Plate Top VonMises Stress` y `Plate Bot VonMises Stress`: von Mises en las dos caras de la chapa. Mira **las dos**: si son muy distintas, hay flexión.
   - `Plate Top X Normal Stress`, `Y Normal`, `XY Shear`: componentes de la matriz de tensiones en los ejes del elemento.
   - `Plate Top MajorPrn Stress` / `MinorPrn`: principales.
3. La leyenda de la derecha da el máximo (arriba) y el mínimo (abajo).
4. Para la captura que se entrega en Moodle: **File → Picture → Copy**, pégala en el Word con un texto que diga qué es.

## 2. Pasar los valores a Excel (lo de «sacar un Excel»)

La leyenda de colores no dice **dónde** está el máximo ni si es un pico falso. Para eso se usa una tabla:

1. **Tools → Data Table** (abre el panel Data Table).
2. **List → Output → Results to Data Table…** (o el botón *Add Output Results* del panel).
   - Output Set: `NX NASTRAN Case 1`.
   - Output Vectors: elige los que quieras (p. ej. `Plate Top VonMises Stress`, `Plate Bot VonMises Stress`, `T1`, `T2`, `T3`).
   - Selecciona **todos** los elementos (para tensiones) o nodos (para desplazamientos).
3. En el Data Table, **pincha en la cabecera de una columna** para ordenarla: el primero/último es el máximo/mínimo, con su ID.
4. Selecciona todo (Ctrl+A), **cópialo** (Ctrl+C o el botón *Copy*) y pégalo en la hoja **`Pegar_Femap`** del Excel desde la fila 12: ID en A, valor en B (y X, Y, Z en C:E si las tienes).
   - También puedes usar el botón *Save to File* del Data Table y abrir el fichero con Excel.
5. El Excel te da máximo, mínimo, su ID y su posición. Con el **filtro** de arriba te quedas solo con una zona: por ejemplo, X entre 300 y 1700 mm para el centro del cilindro, **lejos de bordes y apoyos**.
6. Para ver dónde está ese ID en el modelo: **View → Show Entities** (o el botón *Show When Selected* del Data Table), con ese elemento o nodo.

**Para un solo punto:** **List → Output → Query…** y pincha el elemento o nodo. Salen todos sus resultados juntos (σx, σy, τxy, von Mises Top/Bot…). Es lo más rápido para escribir la **matriz de tensiones** en el papel.

## 3. Cómo contestar cada tipo de pregunta

### a) «Máximas tensiones von Mises»

1. Contorno `Plate Top VonMises` y luego `Plate Bot VonMises`: apunta el máximo de cada uno.
2. Mira dónde está. Si cae **justo en un apoyo o en un borde de simetría**, es un **punto singular** («punto duro») y no se tiene en cuenta (lo dicen las dos soluciones). Da el máximo de la zona «sana» con el filtro del Excel.
3. Compara con la teoría (hoja `Teoria_depositos`).

### b) «Matriz de tensiones en el punto de mayor tensión»

1. Localiza el elemento con más von Mises (Data Table ordenado, sin puntos singulares).
2. **Query** de ese elemento: copia `X Normal`, `Y Normal`, `XY Shear` de la cara (Top o Bot) que dé el máximo.
3. Escríbelos en la hoja `Tension_punto`. Te da σ1, σ2, τmax y von Mises. En el papel se escribe:

$$[T] = \begin{bmatrix}\sigma_x & \tau_{xy}\\ \tau_{xy} & \sigma_y\end{bmatrix}\ \text{(MPa)},\qquad \sigma_{VM} = \sqrt{\sigma_x^2+\sigma_y^2-\sigma_x\sigma_y+3\tau_{xy}^2}$$

> En la solución de enero de 2025 sale [64,38 −29,7; −29,7 64,34] y escriben σVM = √(½(λ1−λ2)²) = 42 MPa. Con esos números la fórmula correcta de von Mises en tensión plana da **≈ 82 MPa** (el Excel lo trae como ejemplo). La «comprobación» que piden en el 1.4 se hace con la fórmula de arriba.

### c) «Cambio de longitud y de diámetro»

1. Deform `T1`, `T2`, `T3` y **Query** de los nodos que interesan.
2. **Longitud**: desplazamiento axial del extremo (polo de la cabeza o centro de la tapa) menos el del otro extremo. Si el modelo es medio depósito con simetría, **multiplica por 2**.
   - 2024: eje Z, así que se usa **T3**. 2025: eje X, así que se usa **T1**.
3. **Radio**:
   - En un nodo del cilindro situado sobre un eje (p. ej. y = 0 si el eje es X, o x = 0 si es Z), la componente perpendicular al eje del depósito ya es la radial.
   - O crea un sistema **cilíndrico** con eje el del depósito (**Model → Coord Sys…**) y saca los desplazamientos en él (**Model → Output → Transform…**): T1 pasa a ser el radial.
4. ΔD = 2·ΔR. Escríbelo en la hoja `Desplazamientos`.

### d) «Cambio de espesor»

Con elementos lámina 2D (placa o membrana) el espesor **no cambia**: Femap no lo calcula. Teóricamente es Δe = −μ·e·(σt + σl)/E ≈ −0,002 mm (hoja `Teoria_depositos`).

### e) «Distorsión» en la unión tapa–cilindro (2024)

El cilindro y la tapa se deforman distinto (el cilindro «se infla» y la tapa plana flecta mucho). En la unión eso obliga a que aparezcan momento y flexión local: se ve como un pico de T1/T2 y de tensiones justo en el borde. Enséñalo con un contorno de `T1` o `T2` en la unión y compara el radial del cilindro lejos y cerca del borde.

## 4. Valores teóricos para comprobar (del Excel)

E = 200 000 MPa, μ = 0,29, R = 1000 mm, P = 1 MPa.

| | 2024 (e = 12, tapas planas) | 2025 (e = 25, semiesferas) |
|---|---|---|
| σ tangencial cilindro = PR/e | 83,3 MPa | 40,0 MPa |
| σ longitudinal cilindro = PR/2e | 41,7 MPa | 20,0 MPa |
| von Mises cilindro (lejos de bordes) | 72,2 MPa | 34,6 MPa |
| ΔR / ΔD cilindro | +0,36 / +0,71 mm | +0,17 / +0,34 mm |
| ΔL del cilindro (L = 2000) | +0,18 mm | +0,08 mm |
| σ en la semiesfera = PR/2e | — | 20 MPa (vM 20 MPa) |
| ΔR de la semiesfera | — | +0,07 mm (menos que el cilindro: flexión local en la unión) |
| Tapa plana: σ en el borde (empotrada) / centro (apoyada) | 5 208 / 8 568 MPa | — |
| Tapa plana: flecha centro (empotrada / apoyada) | 497 / 2 038 mm | — |

- 2024: la solución da ΔR ≈ 0,36 mm (coincide), σ del cilindro lejos del borde «del orden de 100 MPa» y en la tapa unos 4 000 MPa, que cae entre empotrada y apoyada. La flecha de la tapa (930 mm) es enorme frente a 12 mm: la tapa plana es **mala solución** a esa presión, y esa es la conclusión que piden.
- 2025: lejos de los bordes Femap debería dar ≈ 35–40 MPa de von Mises en el cilindro. Si sale algo muy distinto, revisa el Output Set y las unidades.

## 5. Controles 2025-12 y 2026-07: preguntas nuevas

### Viga en voladizo 1D / 2D / 3D (control 12-12-2025)

Tubo cuadrado 200 × 200 × 20 mm, L = 2000 mm, 1000 N de flexión y 1000 N de compresión en la punta. La hoja **`Viga_voladizo`** da la teoría:

| | Teoría (Excel) | Solución, modelo 1D |
|---|---|---|
| Acortamiento N·L/(EA) | 6,94·10⁻⁴ mm | 6,84·10⁻⁴ |
| Flecha F·L³/(3EI) | 0,169 mm | 0,1707 |
| Giro F·L²/(2EI) | 1,27·10⁻⁴ rad | 1,522·10⁻⁴ |
| σx en A (canto, empotramiento) = M·c/I − N/A | 2,471 MPa | 2,4712 |
| τ en A (canto) | 0 | 0 |

Cómo se contesta cada apartado con Femap:

- **Vector desplazamiento en un punto:** **Query** del nodo y apunta las 6 componentes [T1, T2, T3, R1, R2, R3].
  - En 1D toda la sección es un nodo.
  - En 2D y 3D busca el nodo del punto A. Si no hay nodo justo ahí, se interpola con las funciones de forma.
  - Los sólidos 3D no tienen giros: salen 0.
- **Distribución de flectores:**
  - En 1D Femap la da directamente: `Beam End A/B Plane1 Moment` en el contorno o el Data Table.
  - En 2D y 3D no hay «momento» como resultado. Se reconstruye a partir de las tensiones (σ = M·y/I) o de la elástica v(x) de los nodos de la línea media.
- **Matriz de tensiones en un punto:** **Query** del elemento.
  - 2D: Plate X/Y Normal y XY Shear.
  - 3D: Solid X/Y/Z Normal y XY/YZ/ZX Shear.
  - Escríbela en la hoja **`Tension_3D`** (en 2D pon σz = τxz = τyz = 0). Te da principales y von Mises.
- **Matriz de deformación:** en la misma hoja, con Hooke: εx = (σx − μ(σy+σz))/E… y γ = τ/G. Femap también la da directamente (`Solid X Normal Strain`…): sirve para comprobarlo.

> En esa solución el von Mises del modelo 2D se da igual a σ1 = 2,0169. Con σ1 = 2,0169 y σ2 = 0,4788 la fórmula da **≈ 1,83 MPa**. El del 3D (1,6766) sí está bien.

### Recipiente elíptico con cabezas paraboloides (extraordinario 03-07-2026)

- Sección elíptica 1200 × 600, e = 20 mm, y cabezas de 18, 20 o 22 mm. Hay que comparar los tres modelos.
- **Al no ser circular, la presión flecta la pared**: Femap da unos 200 MPa, muy por encima de P·R/e (≈ 30 MPa). Las fórmulas de pared delgada solo sirven para la «distorsión» (cociente de deformaciones circunferenciales cilindro/cabeza en la unión).
- Para elegir espesor: lee von Mises en los extremos de los dos diámetros de la elipse, en el cilindro (C) y en la cabeza (P), para cada modelo. Usa el Data Table o Query. Con 22/20 mm sale el menor máximo (≈ 203–214 MPa).
- **Matrices de tensión:** las dos de la solución se comprueban con la hoja `Tension_punto`. [47,4 65,9; 65,9 −139,3] da 68,3 / −160,2 y von Mises 203 MPa. [78,03 0,29; 0,29 −74,5] da von Mises 132 MPa.
- **Cambios de dimensiones:** el eje del recipiente es **X** y el origen está en el centro, así que hay simetría.
  - Ejes de la elipse: 2 × desplazamiento de los extremos de cada diámetro en la sección media (en la solución 2 × 19,3 = 38,6 y 2 × (−11,4) ≈ −22,6 mm).
  - Longitud: 2 × desplazamiento axial de la nariz de la cabeza.
  - En la solución la nariz da 0,394 y escriben ΔL = 0,908. 2 × 0,394 = 0,788: revisa en el modelo qué nodo usaron.

## 6. Qué cae siempre (4 exámenes)

**Teoría** (casi todos los años, a veces con otro número de nodos):

1. Cómo se llega a [F] = [K][u] desde W_ext = W_int (derivación de `teoria_MEF_desde_cero.md`, apartado 7).
2. Construir un término K_ij: K_ij = ∫ ᵗ([∂]N_i)[D]([∂]N_j) dv. En globales, [K]_G = ᵗ[G][K]_L[G].
3. Orden de las funciones de forma.
   - Viga de 2 nodos: cúbicas, M lineal, V constante.
   - Viga de 3 nodos: quínticas, M cúbico, V cuadrático.
   - Axil con n nodos: grado n−1.
   - Flexión con n nodos: grado 2n−1.
   - Triángulo de 3 nodos: lineal, con tensión constante.
   - Triángulo de 6 nodos: cuadrático completo.
4. Por qué [K] es singular (movimiento de sólido rígido) y cómo se arregla (apoyos: quitar filas y columnas).
5. Fuerzas nodales equivalentes: F_k = ∫ q(x) N_k dx.
6. Ensamblado: los bloques K_ii, K_ij, K_ji, K_jj de cada elemento se suman en la posición de sus nodos.

**Práctica** (siempre un depósito o una viga con Femap):

1. Cambios de longitud y diámetro (desplazamientos nodales, ×2 si hay simetría).
2. Matriz de tensiones en el punto más cargado y comprobar von Mises.
3. Máximo von Mises sin contar puntos singulares.
4. Comparar con la teoría o entre variantes (espesores, modelos 1D/2D/3D) y comentar.

## 7. Lista rápida para el día del examen

1. Abrir el modelo → F5 → Output Set **estático** (`NX NASTRAN Case 1`).
2. Mirar ejes: ¿el eje del depósito es X o Z? ¿Es un cuarto, la mitad o completo?
3. Contorno von Mises Top y Bot → captura.
4. Data Table → copiar a Excel → máximo sin puntos singulares.
5. Query del elemento crítico → matriz [σx τxy; τxy σy] → von Mises con la fórmula.
6. Desplazamientos de los nodos extremos → ΔL y ΔD (×2 si hay simetría).
7. Comparar con la teoría y comentar: si coincide, el modelo vale; los picos en bordes son flexión local o singularidades.
