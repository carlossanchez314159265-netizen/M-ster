# DEN — Teoría del Método de Elementos Finitos (MEF) desde cero

Explicación de las dos hojas de apuntes de clase (`fotos/apuntes_mef_pag1.jpg` y `fotos/apuntes_mef_pag2.jpg`), en el mismo orden en que están escritas.

---

## 0. La idea en una frase

Una estructura real (un casco, un mamparo, un submarino) tiene infinitos puntos y no se puede resolver a mano. El MEF la **trocea en elementos** unidos por **nodos**, calcula solo los desplazamientos de esos nodos y acaba en un sistema lineal:

$$[F] = [K]\,[u]$$

con fuerzas en los nodos, matriz de rigidez y desplazamientos de los nodos. Todo lo de las hojas es el camino para llegar a esa ecuación.

---

## 1. Punto de partida: trabajo interno = trabajo externo

$$W_{int} = W_{ext}$$

- **W_ext**: trabajo que hacen las cargas (fuerzas y momentos) al moverse sus puntos de aplicación.
- **W_int**: energía de deformación que almacena el material (como un muelle comprimido).

Las incógnitas son los **desplazamientos δ**. Como no se pueden calcular en infinitos puntos, se **discretiza**.

## 2. Discretización: tipos de elemento

| Tipo | Ejemplo en los apuntes | Qué modela |
|---|---|---|
| **1D** (viga/barra) | Viga empotrada en el nodo 1, nodos 1–6, elementos i–v, cargas F1, F2 y momento M1 en el extremo | Refuerzos, longitudinales, cuadernas, pórticos |
| **2D** (placa/lámina) | Placa con nodos 1–15 y elementos i–viii | Chapas del casco, cubiertas, mamparos |
| 3D (sólido) | — | Piezas macizas |

Cada elemento solo «habla» con los demás a través de sus nodos.

### Tensiones en una viga (1D)

$$[T] = \begin{bmatrix} \sigma_N + \sigma_F & \tau_{xy}^{t} + \tau_{xy}^{c} & \tau_{xz}^{t} \\ & \cdot & \cdot \\ & & \cdot \end{bmatrix}$$

- σ_N: normal por **axil** (N/A).
- σ_F: normal por **flexión** (M·y/I).
- τ^t: tangencial por **torsión**; τ^c: tangencial por **cortante**.
- El resto del tensor es prácticamente nulo: en una viga solo importa la cara perpendicular al eje.

### Tensiones en un elemento plano a flexión (2D)

$$[T] = \begin{bmatrix} \sigma_x & \tau_{xy} & \tau_{xz} \\ & \sigma_y & \tau_{yz} \\ & & 0 \end{bmatrix}$$

σ_z = 0 porque la chapa es delgada y no hay tensión a través del espesor (**tensión plana**). El tensor es **simétrico** (τ_xy = τ_yx), por eso solo se escribe la mitad.

## 3. Trabajo externo

$$W_{ext} = \tfrac{1}{2}\int {}^{t}\vec F\,\vec\delta \; dv$$

$$\vec\delta = \begin{bmatrix}u_x\\u_y\\u_z\\\theta_x\\\theta_y\\\theta_z\end{bmatrix}\qquad
\vec F = \begin{bmatrix}F_x\\F_y\\F_z\\M_x\\M_y\\M_z\end{bmatrix}$$

- Cada nodo tiene **6 grados de libertad**: 3 desplazamientos y 3 giros.
- A cada desplazamiento le corresponde una fuerza y a cada giro un **momento** (en la hoja aparece escrito como θ, pero son momentos).
- El **½** sale de que la carga se aplica poco a poco, de 0 a su valor final, en régimen elástico lineal (área del triángulo fuerza-desplazamiento).

## 4. Trabajo interno (energía de deformación)

$$W_{int} = \tfrac12\int \mathrm{Tr}\big([T][D]\big)\,dv = \tfrac12\int {}^{t}\vec\varepsilon\;\vec\sigma\;dv$$

- [T]: tensor de **tensiones**; [D]: tensor de **deformaciones**.
- La traza del producto es «tensión × deformación» sumada en todas las direcciones.
- Como los tensores son simétricos, se guardan sus 6 componentes en vectores (**notación de Voigt**):

$$\vec\sigma = \begin{bmatrix}\sigma_x\\\sigma_y\\\sigma_z\\\tau_{xy}\\\tau_{xz}\\\tau_{yz}\end{bmatrix}\qquad
\vec\varepsilon = \begin{bmatrix}\varepsilon_x\\\varepsilon_y\\\varepsilon_z\\\gamma_{xy}\\\gamma_{xz}\\\gamma_{yz}\end{bmatrix}$$

> **Ojo con el ½γ de los apuntes.** El tensor [D] lleva ½γ fuera de la diagonal. Al pasar a vector, para que ᵗε·σ dé lo mismo que la traza hay que usar **γ completo** (en la traza cada término cortante aparece dos veces: 2·τ·½γ = τ·γ). Es también lo que da el operador [∂] de la página 2 (fila ∂/∂y, ∂/∂x, 0 → ∂u/∂y + ∂v/∂x = γ_xy).

## 5. Ley de comportamiento: Hooke generalizada

$$[D] = \frac{1+\mu}{E}[T] - \frac{\mu}{E}\,\mathrm{Tr}(T)\,[I_3]$$

E: módulo de Young; μ: coeficiente de Poisson. En forma vectorial:

$$\vec\varepsilon = [C]\,\vec\sigma \qquad (6\times1 = 6\times6 \cdot 6\times1)$$

$$[C] = \begin{bmatrix}
1/E & -\mu/E & -\mu/E & & & \\
-\mu/E & 1/E & -\mu/E & & 0 & \\
-\mu/E & -\mu/E & 1/E & & & \\
& & & 1/G & 0 & 0\\
& 0 & & 0 & 1/G & 0\\
& & & 0 & 0 & 1/G
\end{bmatrix}$$

- [C]: matriz de **flexibilidad**.
- Bloque de arriba: una tensión en x alarga en x (1/E) y encoge en y, z (−μ/E, efecto Poisson).
- Bloque de abajo: cortantes, con G = E / (2(1+μ)).
- Los ceros de fuera indican que, en un material isótropo, las tensiones normales no generan distorsión angular ni al revés.

Al invertirla:

$$\vec\sigma = [S]\,\vec\varepsilon,\qquad [S] = [C]^{-1}$$

[S] es la matriz de **rigidez del material**. Con ella:

$$W_{int} = \tfrac12\int {}^{t}\vec\varepsilon\,[S]\,\vec\varepsilon\;dv$$

## 6. De desplazamientos a deformaciones: el operador [∂]

Las deformaciones son derivadas de los desplazamientos δ = (u, v, w). [A] es el gradiente de δ (todas las ∂u/∂x, ∂u/∂y, …). Se ordena con el operador [∂] (6×3):

$$\vec\varepsilon = [\partial]\,\vec\delta,\qquad
[\partial] = \begin{bmatrix}
\partial/\partial x & 0 & 0\\
0 & \partial/\partial y & 0\\
0 & 0 & \partial/\partial z\\
\partial/\partial y & \partial/\partial x & 0\\
\partial/\partial z & 0 & \partial/\partial x\\
0 & \partial/\partial z & \partial/\partial y
\end{bmatrix}$$

Por ejemplo: ε_x = ∂u/∂x (alargamiento en x) y γ_xy = ∂u/∂y + ∂v/∂x (cambio del ángulo recto). Sustituyendo:

$$W_{int} = \tfrac12\int {}^{t}\big([\partial][\delta]\big)\,[S]\,\big([\partial][\delta]\big)\,dv$$

## 7. Discretización: el paso clave (lo que en la hoja queda en «Discretización»)

Dentro de cada elemento se supone que el desplazamiento de cualquier punto es una **interpolación** de los desplazamientos de sus nodos:

$$\vec\delta(x,y,z) = [N(x,y,z)]\;\vec u$$

- [N]: **funciones de forma** (polinomios sencillos; en una barra de 2 nodos son rectas).
- u: vector de desplazamientos **nodales** (las incógnitas, ya un número finito).

Entonces

$$\vec\varepsilon = [\partial][N]\,\vec u = [B]\,\vec u$$

y el trabajo interno queda:

$$W_{int} = \tfrac12\,{}^{t}\vec u\;\underbrace{\left(\int {}^{t}[B]\,[S]\,[B]\;dv\right)}_{[K]}\;\vec u = \tfrac12\,{}^{t}\vec u\,[K]\,\vec u$$

Y el externo, con las fuerzas llevadas a los nodos: W_ext = ½ ᵗu F.

Igualando (en rigor, por el principio de los trabajos virtuales o de mínima energía potencial, que se cumple para cualquier desplazamiento virtual de los nodos):

$$\boxed{[F] = [K]\,[u]}$$

> En el recuadro de la hoja está escrito [F] = [M][u]: esa matriz es la de **rigidez**, que se suele llamar **[K]**. No la confundas con la matriz de **masa [M]** que aparece en vibraciones (`analisis_vibraciones.txt`): allí se resuelve ([K] − ω²[M])·u = 0.

## 8. Cómo lo usa el programa (Femap/Nastran)

1. Malla: nodos y elementos (lo que hiciste en la tarea del submarino).
2. Para cada elemento calcula su [K]_e = ∫ ᵗB S B dv (con E y μ del material y el espesor o la sección).
3. **Ensambla**: suma cada [K]_e en la [K] global según los nodos que comparte.
4. Aplica **condiciones de contorno** (empotramiento: u = 0 en esos nodos) y cargas [F].
5. Resuelve [K][u] = [F] → desplazamientos nodales.
6. Va hacia atrás: ε = [B]u → σ = [S]ε → tensiones (von Mises, etc.).

## 9. Ejemplo mínimo: barra a tracción con 2 nodos

Barra de longitud L, área A y módulo E, con desplazamientos u₁, u₂ en sus extremos.

- Funciones de forma: N₁ = 1 − x/L, N₂ = x/L.
- B = dN/dx = [−1/L, 1/L].
- S = E (1D).

$$[K] = \int_0^L {}^{t}B\,E\,B\,A\,dx = \frac{EA}{L}\begin{bmatrix}1 & -1\\-1 & 1\end{bmatrix}$$

Empotrada en el nodo 1 (u₁ = 0) y con fuerza P en el 2: (EA/L)·u₂ = P → **u₂ = PL/(EA)**, la fórmula de toda la vida. El MEF reproduce la Resistencia de Materiales.

---

## 10. Preguntas típicas para comprobar que lo entiendes

1. ¿Qué principio es el punto de partida del MEF? → W_int = W_ext (trabajos virtuales / energía).
2. ¿Cuántos grados de libertad tiene un nodo de viga o lámina en 3D? → 6 (3 desplazamientos y 3 giros).
3. ¿Por qué σ_z = 0 en un elemento plano? → Tensión plana: chapa delgada.
4. ¿Qué es [C] y qué es [S]? → Flexibilidad (ε = Cσ) y rigidez del material (σ = Sε = C⁻¹ε).
5. ¿Qué dimensión tiene [∂]? → 6×3 (pasa de 3 desplazamientos a 6 deformaciones).
6. ¿Qué son las funciones de forma? → Interpolan el desplazamiento dentro del elemento a partir de los nodales.
7. ¿Cómo se obtiene la matriz de rigidez de un elemento? → K = ∫ ᵗB S B dv.
8. ¿Por qué aparece el ½ en la energía? → Carga aplicada gradualmente en régimen lineal.
9. ¿Qué se resuelve en estática y qué en vibraciones? → Ku = F; (K − ω²M)u = 0.
10. ¿Qué pasa si no pones apoyos? → K es singular (la estructura se mueve como sólido rígido) y no se puede resolver.
