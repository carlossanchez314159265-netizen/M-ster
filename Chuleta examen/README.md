# Chuleta para el examen (Sección 2)

Cubre solo el **2.º parcial** (raíces, IVPs, BVPs y espectral). No incluye interpolación, cuadratura ni ajuste de datos (primer parcial); única excepción: Simpson en 2.8, que necesita el AE06 Ej. 2.

Explicación paso a paso de los cuatro tipos de ejercicio de la Sección 2 del control, a partir del ejemplo `Controles/Control2.ipynb`:

1. **Raíces**: bisección (y por qué converge), secante, Newton, `bisect`/`brentq`, `minimize_scalar`. Ejemplo: ejercicio 2.1 (cohete).
   - Ampliado con: `f(x)=0` a partir del enunciado y variantes de `bisect` (1.5), punto fijo (1.6), orden de convergencia (1.7), máximos con `minimize_scalar` y sistemas con `root` (1.8).
2. **EDOs con valor inicial**: `solve_ivp`, paso a sistema de primer orden, equilibrio y escala de tiempo, eventos. Ejemplo: ejercicio 2.2 (dron).
   - **2.5 Varias condiciones iniciales**: bucle con `y0 = [pos, 0]`, diagrama de fase (posición frente a velocidad), función de amplitud `A(pos)` y ajuste con polinomios de grado 1, 2 y 3 (`np.polyfit`/`np.polyval`). Es el tipo de apartado del ejercicio 1 del AE_06 (flotador cónico); el ejemplo resuelto usa otra ecuación, $\ddot y = -y + y^2$.
   - También: Euler mejorado y métodos implícitos (2.6); campo de direcciones, `args`, puntos del método adaptativo, fuerzas a trozos y parámetro con valor objetivo (2.7); posición a partir de la velocidad con Simpson, trayectoria y comparación con el sistema ampliado (2.8); qué devuelve `solve_ivp` según el orden (2.9).
3. **Problemas de contorno**: `solve_bvp`, condiciones de contorno como residuos, método del disparo. Ejemplo: ejercicio 2.3 (aleta).
   - Ampliado con: EDOs de orden 3 y 4, condiciones mixtas y no lineales (3.5) y qué hacer con la solución (3.6).
4. **Análisis espectral**: periodograma, Welch, FFT, Parseval. Ejemplo: ejercicio 2.4.
   - Ampliado con: bins, media y fuga espectral (4.4), transformada de Fourier continua (4.5), coeficientes de Fourier (4.6), periodograma a mano (4.7), Welch con segmentos y solape (4.8) y datos de un CSV (4.9).

Cada tema tiene receta, teoría para justificar en las celdas Markdown, plantilla de código y el ejemplo resuelto. Al final hay una lista de trampas típicas.

- `chuleta_definitiva_segunda_parte.ipynb`: notebook ejecutado; el código se puede copiar y pegar en el examen.
- `chuleta_definitiva_segunda_parte.pdf`: la misma chuleta en PDF para imprimir.
- `chuleta_definitiva_segunda_parte.py`: la misma chuleta como script de Python (se ejecuta de principio a fin sin errores).

Los ejemplos resueltos se han comprobado con las soluciones analíticas (r* = 2GM/v0², v = v_t·tanh(t/T), el perfil en cosh de la aleta, y las de los ejemplos de 2.6, 3.5 y 4.4 a 4.7).


Al final de la chuleta (sección 6) hay un **mapa de ejercicios**: qué secciones usar en cada ejercicio de los notebooks del repositorio. Incluye también `0.1 Python básico` (`if`, `for`, `while`).

- **0.0**: árbol de decisión (al principio): según el tipo de problema y el apartado, qué sección y qué código usar, más una tabla de pistas del enunciado.
- **1.10**: dibujar la función antes de buscar raíces (plantilla con ejes), por qué se resta el valor objetivo y el caso del alcance $f(\theta)=R$ (AE05 Ej. 2).
- **1.11**: AE05 Ej. 2 (proyectil) resuelto entero y explicado paso a paso: reescribir, dibujar, por qué se resta el 80, cuándo no se puede usar bisección, $v_0 = 40$ y $\theta(v_0)$.
- **2.10**: AE06 Ej. 4 (paracaidista con $\dot y^2$) resuelto entero: primer orden con término no lineal, velocidad terminal, figuras separadas y evento «llega al suelo».
- **2.11**: depósito que se vacía y «¿qué valor del parámetro hace que…?»: función `g(c) = tiempo(c) - objetivo` + `bisect`.
- **3.7**: BVP con parámetro: tabla de condiciones de contorno (enunciado → residuo → índice) y varios valores del parámetro en un bucle (viga del AE07 Ej. 1).

## Añadido de la chuleta de un compañero (`chuleta_ALZE.ipynb`)

- `chuleta_ALZE.ipynb` es la chuleta que me pasó un compañero, tal cual (sin ejecutar de nuevo).
- Lo que le faltaba a la mía se ha incorporado como: 1.9 (secante y Newton con todas las aproximaciones, iteraciones y error estimado; `newton` de SciPy como secante), 2.9 (qué devuelve `solve_ivp` según el orden y errores típicos), 4.10 (amplitud de un lado, `irfft` con `n=N`, ruido blanco) y 4.11 (ejercicios 8–14: exponencial, oscilación amortiguada, gaussiana, onda cuadrada, suavidad, fuga espectral con Hann y chirp). Todo el código nuevo está ejecutado y comprobado.
