# Chuleta para el examen (Sección 2)

Explicación paso a paso de los cuatro tipos de ejercicio de la Sección 2 del control, a partir del ejemplo `Controles/Control2.ipynb`:

1. **Raíces**: bisección (y por qué converge), secante, Newton, `bisect`/`brentq`, `minimize_scalar`. Ejemplo: ejercicio 2.1 (cohete).
2. **EDOs con valor inicial**: `solve_ivp`, paso a sistema de primer orden, equilibrio y escala de tiempo, eventos. Ejemplo: ejercicio 2.2 (dron).
3. **Problemas de contorno**: `solve_bvp`, condiciones de contorno como residuos, método del disparo. Ejemplo: ejercicio 2.3 (aleta).
4. **Análisis espectral**: periodograma, Welch, FFT, Parseval. Ejemplo: ejercicio 2.4.

Cada tema tiene receta, teoría para justificar en las celdas Markdown, plantilla de código y el ejemplo resuelto. Al final hay una lista de trampas típicas.

- `chuleta_seccion2.ipynb`: notebook ejecutado; el código se puede copiar y pegar en el examen.
- `chuleta_seccion2.pdf`: la misma chuleta en PDF para imprimir.

Los ejemplos resueltos se han comprobado con las soluciones analíticas (r* = 2GM/v0², v = v_t·tanh(t/T) y el perfil en cosh de la aleta).
