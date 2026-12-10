#!/usr/bin/env python
# coding: utf-8

# # Chuleta para el examen · Ampliación de Matemáticas (Sección 2)
# 
# **Temas:** 0) Python básico · 1) Raíces · 2) EDOs con valor inicial (IVP, con diagrama de fase y ajuste de amplitud en 2.5) · 3) Problemas de contorno (BVP) · 4) Análisis espectral (PSD)
# 
# En cada tema hay cuatro partes:
# 
# 1. **Receta paso a paso**: lo que hay que hacer, en orden.
# 2. **Teoría para justificar**: frases y fórmulas para las celdas Markdown («explain your reasoning»).
# 3. **Plantilla de código**: lista para copiar y cambiar la función y los datos.
# 4. **Ejemplo resuelto**: el ejercicio del Control 2 (2025-26) correspondiente, hecho entero.
# 
# > Consejo general: antes de entregar, **Kernel → Restart & Run All** para comprobar que todo funciona de arriba abajo.
# 
# Al final (sección 6) hay un **mapa de ejercicios**: qué secciones usar en cada ejercicio del repositorio. **Empieza por la sección 0.0: árbol de decisión (qué código uso según el ejercicio y el apartado).** Esta chuleta cubre solo el **2.º parcial** (raíces, IVPs, BVPs y espectral); única excepción, Simpson en 2.8 (lo pide el AE06 Ej. 2).
# 

# ## 0. Imports (pégalos en la primera celda del examen)

# In[1]:


import numpy as np
import matplotlib.pyplot as plt
# integ: solve_ivp, solve_bvp, simpson, trapezoid
import scipy.integrate as integ
import scipy.signal as sig        # periodogram, welch
import scipy.fft as fft           # rfft, rfftfreq
from scipy.optimize import bisect, brentq, newton, root, minimize_scalar
from scipy.optimize import fixed_point
from scipy.special import airy    # solo si sale la función de Airy
import pandas as pd               # solo si leen datos de un CSV


# ---
# ## 0.0 ¿Qué código uso? Árbol de decisión (empieza aquí)
# 
# **Paso 1: ¿qué tipo de problema es?** Mira qué te dan y qué te piden:
# 
# ```
# ¿Qué te dan?
# │
# ├─ f(x) = 0, o «encuentra el x / ángulo tal que…»
# │     → RAÍCES (sección 1)
# │
# ├─ EDO con TODAS las condiciones en el MISMO punto
# │  (y(0), y'(0)): evolución en el tiempo
# │     → IVP, solve_ivp (sección 2)
# │
# ├─ EDO con condiciones en LOS DOS EXTREMOS
# │  (y(a) = …, y(b) = …)
# │     → BVP, solve_bvp (sección 3)
# │
# ├─ Señal MUESTREADA, frecuencias, PSD, Fourier
# │     → ESPECTRAL (sección 4)
# │
# └─ Interpolar, integrar o ajustar datos
#       → 1.º parcial: NO está en la chuleta
#         (excepción: Simpson, sección 2.8)
# ```
# 
# **Paso 2: ¿qué te piden exactamente (el apartado)?** Elige tu rama. A la derecha, la sección con el código:
# 
# ```
# RAÍCES (1)
# ├─ «Escribe el método», iteraciones, error → 1.3 (1.9)
# ├─ f(x) = valor dado (alcance, V(r) = c)
# │     → restar el valor (1.5) y dibujar antes (1.10)
# ├─ ¿Cuántas raíces? / varias
# │     → dibujar (1.10), un intervalo por cambio
# │       de signo (1.5)
# ├─ x = g(x), punto fijo → 1.6
# ├─ Orden de convergencia, cociente de errores → 1.7
# ├─ Máximo o mínimo → 1.8 (minimize_scalar)
# ├─ Sistema de ecuaciones → 1.8 (root)
# ├─ Depende de un parámetro (v0, c…)
# │     → bucle + args (1.5, 1.10, 1.11)
# └─ Ejemplos completos → 1.4 (cohete), 1.11 (alcance)
# 
# IVP (2)
# ├─ EDO de orden 2 o más
# │     → sistema de 1.er orden (2.1, 2.9)
# ├─ «¿Cuándo llega…?», «¿cuándo vale el 95 %?»
# │     → EVENTOS (2.4, 2.10)
# ├─ Posición a partir de la velocidad
# │     → variable añadida (2.4) o Simpson (2.8)
# ├─ Varias condiciones iniciales, diagrama de fase,
# │  amplitud A(pos), ajuste polinómico → 2.5
# ├─ «¿Qué valor de c, k, h… hace que dure / valga…?»
# │  (tiempo, máximo o valor final = objetivo)
# │     → g(p) = resultado(p) − objetivo,
# │       dibujar g y bisect (2.7, 1.5, 2.11)
# ├─ Fuerza a trozos, args, hacia atrás → 2.7
# ├─ «Programa Euler / Heun / implícito» → 2.6
# ├─ Equilibrios, unicidad, teoría → 2.2
# └─ Ejemplos completos → 2.4 (dron), 2.10 (paracaidista)
# 
# BVP (3)
# ├─ Orden 2 → 3.3 (plantilla), 3.4 (aleta)
# ├─ Orden 3 o 4, condiciones mixtas → 3.5
# ├─ No lineal, coeficiente pequeño → 3.5
# ├─ ¿Cómo escribo la condición de contorno?
# │     → 3.7 (tabla enunciado → residuo)
# ├─ Varios valores del parámetro
# │     → 3.7 (resolver(gamma) + bucle)
# ├─ Máximo del desplazamiento con un factor → 3.7
# └─ Método del disparo → 3.3
# 
# ESPECTRAL (4)
# ├─ fs, bins, media, amplitud → 4.4, 4.10
# ├─ PSD con periodograma → 4.3, 4.7
# ├─ PSD con Welch → 4.8
# ├─ Datos de un CSV → 4.9
# ├─ Transformada de Fourier continua → 4.5
# ├─ Coeficientes de Fourier → 4.6
# └─ Ruido, ventanas, fuga, chirp, saltos → 4.10, 4.11
# ```
# 
# **Paso 3: pistas de enunciado → qué hacer**
# 
# | El enunciado dice… | Haz |
# |---|---|
# | «¿cuántas soluciones?», «todas las raíces» | Dibuja primero; un `bisect` por cada cambio de signo |
# | «para los valores $v_0 = \dots$», «para $h = 10, 30, 80$» | Un **bucle** sobre el parámetro, **una sola figura** (`plt.show()` fuera del bucle) |
# | «segunda derivada», «orden 4» | Sistema de $n$ componentes: $n$ filas en `fun`, $n$ condiciones |
# | «¿cuánto tarda en…?», «¿cuándo alcanza…?» | **Evento** con `terminal = True` |
# | «¿qué valor de $c$ hace que tarde / dure / valga…?» | Función `g(p) = resultado(p) - objetivo` (resuelve la EDO dentro) + `bisect`; **no** es otra EDO (2.11) |
# | «condición en $x = 0$ y en $x = L$» | BVP; mira la tabla de condiciones (3.7) |
# | «aislada» / «sin flujo» | Neumann: derivada $= 0$ (`yb[1]`) |
# | «la distancia recorrida es la integral de la velocidad» | Simpson (2.8) o variable añadida (2.4) |
# | «compara con la solución exacta / analítica» | `np.max(np.abs(exacta - numérica))` en la malla fina |
# | «¿es posible usar bisección siempre?» | No: hace falta cambio de signo (3 casos: sin raíz, doble, varias) |
# | «hasta cinco minutos», «hasta 300 s» | `t_span = [0, 300]`: convierte las unidades a segundos |
# 
# **Reglas que siempre valen:** la incógnita es **una** variable (el resto son parámetros o datos); si tu función tiene más de un argumento y la función que llamas pasa solo uno, usa `args=(…)` o una `lambda`; **comprueba** el resultado con un valor que conozcas (solución exacta, un caso límite o la suma de las raíces).

# ## 0.1 Python básico: `if`, `for` y `while`
# 
# Los tres tienen la misma forma: una línea que acaba en `:` y debajo el bloque, **sangrado con 4 espacios**. Lo que deja de estar sangrado ya no pertenece al bloque (un `IndentationError` casi siempre viene de aquí).
# 
# - **Comparaciones**: `==` (igual; un solo `=` es asignar), `!=`, `<`, `<=`, `>`, `>=`. Se combinan con `and`, `or`, `not`.
# - **`for`** cuando sabes qué valores recorrer (`range(5)` da 0, 1, 2, 3, 4; también vale `np.linspace(...)`).
# - **`while`** cuando no sabes cuántas vueltas harán falta: **siempre con un tope** (`and n < maxiter`) para que no sea infinito.
# - Patrón para **guardar un resultado por vuelta** y dibujarlo después: lista vacía, `append` y `np.array`.

# In[2]:


# if / elif / else
x_demo = -3
if x_demo > 0:
    print("positivo")
elif x_demo == 0:                  # elif = "si no, y además..."
    print("cero")
else:
    print("negativo")

# for: guardar un resultado por vuelta
res_demo = []
for v_demo in np.linspace(30, 50, 5):
    res_demo.append(v_demo**2)
res_demo = np.array(res_demo)      # array para operar o dibujar
print(res_demo)
print([float(v**2) for v in np.linspace(30, 50, 5)])   # forma corta

# while con tope de vueltas
x_demo, n_demo = 100.0, 0
while x_demo > 1 and n_demo < 50:
    x_demo = x_demo / 2
    n_demo = n_demo + 1
print(x_demo, n_demo)              # 0.78125 7

# Fuerza a trozos (sirve dentro de f(t, y)): P(t) = 10 si t < 2, 0 si no
def P_demo(t):
    if t < 2:
        return 10.0
    return 0.0
print(P_demo(1), P_demo(3))


# ---
# # 1. RAÍCES DE ECUACIONES (`f(x) = 0`)
# 
# ## 1.1 Receta paso a paso
# 
# 1. **Pasar todo a un lado** para tener `g(x) = 0`.
#    - Si piden `f(x) = c`, define `g(x) = f(x) - c`.
#    - Si piden un **máximo o mínimo**, busca la raíz de `f'(x)` o usa `minimize_scalar`.
#    - En el ejercicio del cohete, «escapa si `E(r) ≥ 0`»: la frontera es la raíz de `E(r) = 0`.
# 2. **Dibujar `g`** en el intervalo que da el enunciado, con `plt.axhline(0, color="k")` (la línea `y = 0`).
# 3. **Leer en la gráfica un intervalo `[a, b]` donde `g` cambia de signo.**
# 4. **Comprobar** que `g(a)*g(b) < 0`. Si no, la bisección no se puede aplicar en ese intervalo.
# 5. **Aplicar el método** (bisección propia o `bisect` / `brentq` de SciPy).
# 6. **Verificar**: `g(raiz)` debe ser ≈ 0. Marca la raíz en la gráfica con `plt.axvline(raiz)`.
# 7. **Contestar lo que preguntan** con unidades (p. ej. altitud = radio − R).

# ## 1.2 Teoría para justificar
# 
# **Bisección.** Si `g` es **continua** en `[a, b]` y `g(a)·g(b) < 0`, por el **teorema de Bolzano** (valor intermedio) hay al menos una raíz en `(a, b)`. En cada paso se evalúa el punto medio `c = (a+b)/2` y se queda la mitad donde sigue habiendo cambio de signo. La raíz **siempre** queda encerrada en el intervalo, y este se **divide por 2 en cada iteración**:
# 
# $$|x_n - x^*| \le \frac{b-a}{2^{n}} \quad\Rightarrow\quad n \ge \log_2\!\left(\frac{b-a}{\text{tol}}\right) \text{ iteraciones}$$
# 
# Por eso **converge siempre** (convergencia garantizada, **lineal**, factor 1/2). Es lenta pero robusta y no necesita la derivada. Si hay varias raíces en `[a, b]`, encuentra solo una.
# 
# | Método | Necesita | Convergencia | Puede fallar si… |
# |---|---|---|---|
# | Bisección | `[a,b]` con cambio de signo | lineal (garantizada) | no hay cambio de signo |
# | Secante | dos puntos `x0, x1` | superlineal (orden ≈ 1.618) | `f(x0) = f(x1)`, mal punto inicial |
# | Newton | `f'` y `x0` | **cuadrática** (cerca de la raíz) | `f'(x) ≈ 0`, `x0` lejos |
# | Punto fijo `x = φ(x)` | `x0` | lineal si abs(φ'(x*)) < 1 | abs(φ'(x*)) ≥ 1 (diverge) |
# 
# Fórmulas:
# - Secante: $x_{n+1} = x_n - f(x_n)\,\dfrac{x_n - x_{n-1}}{f(x_n) - f(x_{n-1})}$
# - Newton: $x_{n+1} = x_n - \dfrac{f(x_n)}{f'(x_n)}$

# ## 1.3 Plantilla de código

# In[3]:


def bisection(f, a, b, xtol=1e-8, maxiter=500):
    # Bisección. Devuelve (raíz, cota del error, número de iteraciones)
    fa, fb = f(a), f(b)
    if np.sign(fa) == np.sign(fb):
        raise ValueError("f(a) y f(b) con el mismo signo")
    n = 0
    while (b - a) / 2 > xtol and n < maxiter:
        c = (a + b) / 2
        fc = f(c)
        if fc == 0:                    # hemos caído justo en la raíz
            return c, 0.0, n
        if np.sign(fc) == np.sign(fa):  # la raíz está en [c, b]
            a, fa = c, fc
        else:                           # la raíz está en [a, c]
            b = c
        n = n + 1
    return (a + b) / 2, (b - a) / 2, n


def secante(f, x0, x1, xtol=1e-10, maxiter=100):
    for n in range(maxiter):
        if f(x1) == f(x0):
            raise ZeroDivisionError("f(x0) = f(x1): elige otros puntos")
        x2 = x1 - f(x1) * (x1 - x0) / (f(x1) - f(x0))
        if abs(x2 - x1) < xtol:
            return x2
        x0, x1 = x1, x2
    print("No converge en", maxiter, "iteraciones")
    return x2


def newton_method(f, fp, x0, xtol=1e-10, maxiter=100):
    x = x0
    for n in range(maxiter):
        xnew = x - f(x) / fp(x)
        if abs(xnew - x) < xtol:
            return xnew
        x = xnew
    print("No converge en", maxiter, "iteraciones")
    return x


# In[4]:


# Ejemplo: raíz de x + sin(x)/2 - 1  (vista en clase: x ≈ 0.684037)
g = lambda x: x + np.sin(x) / 2 - 1

print("mía      :", bisection(g, -5, 5))
print("bisect   :", bisect(g, -5, 5, xtol=1e-12))       # SciPy, misma idea
# brentq: SciPy, más rápida y también segura
print("brentq   :", brentq(g, -5, 5))
print("secante  :", secante(g, 0, 1))
print("newton   :", newton_method(g, lambda x: 1 + np.cos(x) / 2, 1.0))
# newton de SciPy sin derivada usa la secante
print("newton sp:", newton(g, 1.0))

# Mínimo de una función en un intervalo
fmin = lambda x: (x - 2) * x * (x + 2) * (x + 3)
res = minimize_scalar(fmin, bounds=(0, 2), method="bounded")
print("mínimo en x =", res.x, " valor =", res.fun)


# **Raíz de algo que depende de una EDO** (como en *Epidemics*: «¿qué β da 1.5 millones de muertos?»):
# se escribe una función `g(β)` que resuelve la EDO y devuelve `resultado − objetivo`, se dibuja para varios β y se aplica `bisect(g, a, b)`.
# 
# ```python
# def g(beta):
#     sol = integ.solve_ivp(lambda t, y: modelo(t, y, beta), [t0, tf], y0)
#     return sol.y[3, -1] - 1.5e6          # muertos al final − objetivo
# betas = np.linspace(0, 0.5, 20)
# plt.plot(betas, [g(b) for b in betas]); plt.axhline(0, color="k")
# beta_star = bisect(g, 0, 0.1)
# ```

# ## 1.4 Ejemplo resuelto: Ejercicio 2.1 (cohete)
# 
# $E(r) = \tfrac12 m v_0^2 - \dfrac{GMm}{r}$. Escapa si $E(r) \ge 0$. Se pide: dibujar $E(r)$ en $[R, 15R]$ con la recta $E=0$, discutir y hallar con bisección el radio mínimo de escape.

# In[5]:


# 6.6743e-11 es lo mismo que 6.6743*10**(-11)
G = 6.6743e-11      # m^3/(kg s^2)
M = 5.97e24         # kg
R = 6.37e6          # m
m = 1000            # kg
v0 = 10_000         # m/s

def E(r):
    return 0.5 * m * v0**2 - G * M * m / r

rs = np.linspace(R, 15 * R, 400)
plt.figure(figsize=(8, 4.5))
plt.plot(rs / R, E(rs), label="$E(r)$")
plt.axhline(0, color="k", label="$E=0$")
plt.xlabel("$r/R$")
plt.ylabel("$E$ (J)")
plt.title("Energía total en el lanzamiento")
plt.legend()
plt.grid(True)
plt.show()

print("E(R) =", E(R), "J")
print("Escapa desde la superficie?", E(R) >= 0)


# In[6]:


# En la gráfica E cambia de signo entre r = R y r = 2R -> intervalo [R, 2R]
a, b = R, 2 * R
# signos opuestos -> se puede usar bisección
print("E(a) =", E(a), " E(b) =", E(b))

r_esc, err, n = bisection(E, a, b, xtol=1e-3)
print(f"Radio mínimo de escape r* = {r_esc:.1f} m")
print(f"(error <= {err:.1e} m, {n} iteraciones)")
alt = r_esc - R
print(f"Altitud h = r* - R = {alt:.1f} m = {alt/1e3:.1f} km")

# Comprobaciones: SciPy y solución analítica (E = 0  ->  r* = 2GM / v0^2)
print("bisect de SciPy:", bisect(E, a, b, xtol=1e-6))
print("analítica 2GM/v0^2:", 2 * G * M / v0**2)


# **Respuesta modelo (Markdown):**
# - $E(r)$ es **creciente** en $r$, porque el término $-GMm/r$ aumenta (se hace menos negativo) al crecer $r$.
# - En la superficie $E(R) < 0$: con $v_0 = 10$ km/s **no escapa** (la velocidad de escape en la superficie es $\sqrt{2GM/R} \approx 11.2$ km/s).
# - Como $E$ crece con $r$, existe un único $r^*$ con $E(r^*) = 0$. Para $r \ge r^* \approx 7.97\times10^6$ m (altitud ≈ **1599 km**) el cohete **sí escapa**.
# - **Por qué converge la bisección:** $E$ es continua en $[R, 2R]$ y cambia de signo, así que por Bolzano hay una raíz dentro. Cada iteración divide el intervalo por la mitad sin perder la raíz, de modo que el error tras $n$ pasos es $\le (b-a)/2^n \to 0$.

# ---
# ## 1.5 Reescribir el enunciado como `f(x) = 0` y variantes de `bisect`
# 
# | El enunciado pide… | Función a anular |
# |---|---|
# | $V(r) = c$ (un valor dado) | `f(r) = V(r) - c` |
# | Mínimo o máximo de $V(r)$ | `f(r) = V'(r)` (derivada a mano) o `minimize_scalar` |
# | Alcance $R = R_0$ en función de un ángulo | `f(θ) = alcance(θ) - R0` |
# | Energía de escape $E(r) \ge 0$ | `f(r) = E(r)` (la frontera es la raíz) |
# | Equilibrios de $x' = F(x)$ | `f(x) = F(x)` (con `root` si es un sistema) |
# | Un parámetro que da un valor objetivo de la solución de una EDO | `g(p) = valor_final(p) - objetivo` (ver 2.7) |
# 
# **`bisect` de SciPy** (misma idea que la bisección propia):
# - `r = bisect(f, a, b)` devuelve solo la raíz; con `full_output=True` devuelve `(raíz, info)` y `info.iterations` son las iteraciones.
# - Tolerancia por defecto `xtol=2e-12`; para otra, `xtol=1e-5`.
# - Si `f(a)` y `f(b)` tienen el **mismo signo** lanza un `ValueError` (la bisección propia debía avisar igual).
# - Parámetros extra con `args=(...)`: `bisect(f, a, b, args=(c,))` con `def f(x, c): ...`.
# - **Varias raíces**: un intervalo con cambio de signo **por cada raíz** (se leen en la gráfica o se buscan por código, ver abajo).
# - Si una raíz está **en el borde** (por ejemplo $x = 0$) la bisección no la ve: necesita un intervalo con cambio de signo que **no empiece en ella**.

# In[7]:


# Ejemplo: x^3 - 7x + 3 = c  (varias raíces, parámetro c)
def f_cub(x, c=0.0):
    return x**3 - 7 * x + 3 - c

# 1) Buscar por código los intervalos con cambio de signo (y dibujar antes)
xg = np.linspace(-4, 4, 400)
yg = f_cub(xg)
idx = np.where(np.sign(yg[:-1]) * np.sign(yg[1:]) < 0)[0]
print("intervalos con cambio de signo:",
      [(round(float(xg[i]), 2), round(float(xg[i + 1]), 2)) for i in idx])

# 2) Una bisección por intervalo, con full_output para ver las iteraciones
raices = []
for i in idx:
    r, info = bisect(f_cub, xg[i], xg[i + 1], full_output=True)
    raices.append(r)
    print(f"raíz {r:.10f}  iteraciones {info.iterations}")

plt.plot(xg, yg); plt.axhline(0, color="k")
plt.plot(raices, np.zeros(len(raices)), "ro")
plt.xlabel("x"); plt.grid(True); plt.show()

# 3) Con un parámetro extra por args, y bucle sobre el parámetro
for c in (0.0, 2.0, 4.0):
    print("c =", c, " raíz en [1, 3]:", bisect(f_cub, 1, 3, args=(c,)))

# 4) Si no hay cambio de signo, bisect lanza ValueError
try:
    bisect(f_cub, 3, 4)
except ValueError as e:
    print("ValueError:", e)


# ---
# ## 1.6 Punto fijo $x = g(x)$
# 
# **Receta**: escribir $f(x) = 0$ como $x = g(x)$ (hay muchas formas) e iterar $x_{n+1} = g(x_n)$.
# - **Converge** (si $x_0$ está cerca de $x^*$) cuando $|g'(x^*)| < 1$; el error se multiplica por $\approx |g'(x^*)|$ en cada paso (convergencia **lineal**). Si $|g'(x^*)| > 1$ **diverge**.
# - Criterio de parada: $|x_{n+1} - x_n| < \text{tol}$ **y** un tope de iteraciones `N`.
# - SciPy: `fixed_point(g, x0)`.
# - Cuanto más pequeño es $|g'(x^*)|$, más rápido converge (Newton es un punto fijo con $g'(x^*) = 0$: por eso es cuadrático).

# In[8]:


def punto_fijo(g, x0, N=100, tol=1e-10):
    # Itera x_{n+1} = g(x_n). Devuelve (aproximación, todos los iterados)
    its = [x0]
    for n in range(N):
        its.append(g(its[-1]))
        if abs(its[-1] - its[-2]) < tol:
            return its[-1], np.array(its)
    print("No converge en", N, "iteraciones")
    return its[-1], np.array(its)

# Ejemplo: x^2 - x - 1 = 0  (raíz positiva: (1+sqrt(5))/2 = 1.6180339887)
# Tres formas de escribirla como x = g(x):
g1 = lambda x: 1 + 1 / x          # |g'(x*)| = 1/x*^2  ~ 0.38  -> converge
g2 = lambda x: np.sqrt(1 + x)     # |g'(x*)| = 1/(2 x*) ~ 0.31 -> converge
g3 = lambda x: x**2 - 1           # |g'(x*)| = 2 x*     ~ 3.24 -> diverge
for nombre, g in (("g1", g1), ("g2", g2)):
    x, its = punto_fijo(g, 1.5, N=50)
    print(nombre, "->", x, "en", len(its) - 1, "iteraciones")
x3, its3 = punto_fijo(g3, 1.7, N=6)            # g3 se aleja de la raíz
print("g3 ->", np.round(its3, 1))

# Cociente de errores: tiende a |g'(x*)| = 0.382 para g1
xs_ex = (1 + np.sqrt(5)) / 2
e = np.abs(punto_fijo(g1, 1.5)[1] - xs_ex)
print("e_{n+1}/e_n =", np.round(e[1:] / e[:-1], 3)[:8])

# La de SciPy (para g1 y g2 que convergen)
print("fixed_point:", fixed_point(g1, 1.5), fixed_point(g2, 1.5))


# ---
# ## 1.7 Orden de convergencia: errores, cocientes y ajuste
# 
# Con los iterados $x_n$ y la raíz exacta $x^*$ (o la última aproximación), el error es $e_n = |x_n - x^*|$.
# - **Bisección** (lineal): $e_{n+1}/e_n \approx 1/2$.
# - **Punto fijo** (lineal): $e_{n+1}/e_n \to |g'(x^*)|$.
# - **Secante**: $e_{n+1} \approx m\,e_n^{\gamma}$ con $\gamma \approx 1.618$. **Newton**: $\gamma = 2$ (si la raíz es simple).
# - Para **estimar $\gamma$**: tomando logaritmos, $\log e_{n+1} = \gamma \log e_n + \log m$ es una **recta**: `gamma, logm = np.polyfit(np.log(e[:-1]), np.log(e[1:]), 1)`. Hay que quitar los errores nulos o de redondeo (`e > 1e-14`), porque el logaritmo de 0 no existe.
# - Si la raíz es **múltiple** o $x_0$ está lejos, Newton pierde el orden cuadrático (se comporta como lineal).

# In[9]:


def iter_biseccion(f, a, b, n):
    its = []
    for _ in range(n):
        c = (a + b) / 2
        its.append(c)
        if np.sign(f(c)) == np.sign(f(a)):
            a = c
        else:
            b = c
    return np.array(its)

def iter_secante(f, x0, x1, n):
    its = [x0, x1]
    for _ in range(n):
        if f(its[-1]) == f(its[-2]):
            break
        its.append(its[-1] - f(its[-1]) * (its[-1] - its[-2])
                   / (f(its[-1]) - f(its[-2])))
    return np.array(its)

def iter_newton(f, fp, x0, n):
    its = [x0]
    for _ in range(n):
        its.append(its[-1] - f(its[-1]) / fp(its[-1]))
    return np.array(its)

def orden(its, raiz):
    # Devuelve (gamma, m, errores) ajustando la recta
    # log e_{n+1} = gamma log e_n + log m
    e = np.abs(its - raiz)
    e = e[e > 1e-14]                      # fuera ceros y ruido de redondeo
    gamma, logm = np.polyfit(np.log(e[:-1]), np.log(e[1:]), 1)
    return gamma, np.exp(logm), e

f2 = lambda x: x**2 - 2                   # raíz sqrt(2)
raiz = np.sqrt(2)
metodos = {
    "bisección": iter_biseccion(f2, 0, 4, 40),
    "secante":   iter_secante(f2, 1, 2, 12),
    "Newton":    iter_newton(f2, lambda x: 2 * x, 1.0, 8),
}
plt.figure(figsize=(7, 4))
for nombre, its in metodos.items():
    gamma, m, e = orden(its, raiz)
    print(f"{nombre:10s}: gamma ~ {gamma:.2f}")
    plt.semilogy(e, "o-", label=f"{nombre} (γ≈{gamma:.2f})")
plt.xlabel("iteración n"); plt.ylabel("$e_n$"); plt.legend(); plt.grid(True)
plt.show()


# ---
# ## 1.8 Máximos con `minimize_scalar` y sistemas con `root`
# 
# - **Máximo** de una función: se **minimiza $-f$**. Pon siempre `bounds=(a, b)` y `method="bounded"` alrededor del extremo que ves en la gráfica; sin `bounds` puede devolver un mínimo local que no es el que buscas. (Con Airy: `-airy(x)[0]`, porque `airy(x)[0]` es $\mathrm{Ai}(x)$.)
# - **Sistema** $F(\mathbf{z}) = \mathbf 0$ (por ejemplo los **equilibrios** de un sistema de EDOs): `root(F, z0)`, donde `F` recibe un vector y devuelve **tantas ecuaciones como incógnitas**. Para el equilibrio de $\mathbf z' = \mathbf F(\mathbf z)$, `F` es el lado derecho **sin `t`**. El resultado es `.x`.
# - `z0` cerca del equilibrio que buscas: con otro punto inicial puede devolver otro (por ejemplo el trivial $(0,0)$).

# In[10]:


# Máximo de f(x) = x e^{-x^2} en (0, 3): minimizamos -f
fmax = lambda x: x * np.exp(-x**2)
res = minimize_scalar(lambda x: -fmax(x), bounds=(0, 3), method="bounded")
print("máximo en x =", res.x, " valor =", -res.fun)
# esperado: x = 1/sqrt(2), f = 0.4289
# con Airy:
#   minimize_scalar(lambda x: -airy(x)[0], bounds=(-3, 0),
#                   method="bounded")

# Equilibrios de un sistema de EDOs: x' = x(1 - y),  y' = -y(1 - x)
def F_eq(z):
    x, y = z
    return [x * (1 - y), -y * (1 - x)]

for z0 in ([0.5, 0.5], [1.5, 0.7], [0.1, 0.1]):
    sol_eq = root(F_eq, z0)
    print("z0 =", z0, "->", np.round(sol_eq.x, 6), sol_eq.success)


# ---
# ## 1.10 Antes de buscar raíces: dibujar la función (y el caso $f(\theta) = R$, AE05 Ej. 2)
# 
# **Siempre se dibuja primero.** La gráfica dice cuántas raíces hay y entre qué valores están (los intervalos con cambio de signo para `bisect`). Pasos:
# 
# 1. Elegir el **dominio del enunciado** (no un intervalo cualquiera: p. ej. un ángulo $0 \le \theta \le \pi/2$, no de $-5$ a $5$).
# 2. Dibujar con `plt.axhline` (eje $x$) y `plt.axvline` (eje $y$).
# 3. Las raíces son los cortes con el **eje $x$**; cada corte es un intervalo para `bisect`.
# 
# **Por qué se resta el valor objetivo.** Si piden $f(\theta) = R_0$, la curva $f(\theta)$ **no corta el eje $x$**: corta la línea horizontal $y = R_0$. Restando, $g(\theta) = f(\theta) - R_0$, esa línea pasa a ser el eje $x$ y las raíces de $g$ son las soluciones. (Se pueden mirar las dos formas en el mismo dibujo.)
# 
# **Si la curva no llega al valor objetivo, no hay raíz.** Con alcance $R = v_0^2\sin(2\theta)/g$, el máximo es $v_0^2/g$ (en $\theta = \pi/4$): con $v_0 = 20$ da $40.8 < 80$, no hay solución. Y como $\sin 2\theta$ es simétrica respecto de $\pi/4$, cuando hay solución hay **dos** (una en $[0, \pi/4]$ y otra en $[\pi/4, \pi/2]$, que suman $\pi/2$).
# 
# **Otra trampa**: `bisect` y la bisección propia llaman a `f(x)` con **un solo argumento**. Si tu función tiene más (`alcance(theta, v0)`), usa `args=(v0, R0)` en `bisect` o una `lambda theta: alcance(theta, v0) - R0`.

# In[11]:


# --- Plantilla: dibujar f(x) antes de buscar raíces (adapta f y xmin, xmax)
def f_dib(x):
    return x**3 - 7 * x + 3

xmin, xmax = -4, 4                     # el dominio del enunciado
xs = np.linspace(xmin, xmax, 200)
ys = f_dib(xs)
plt.figure(figsize=(7, 5))
plt.plot(xs, ys)
plt.title("Graph of f")
plt.xlabel("x")
plt.ylabel("y")
plt.axhline(color="k")                 # eje x (las raíces son los cortes)
plt.axvline(color="k")                 # eje y
plt.grid(True)
plt.show()


# In[12]:


# --- Alcance R(theta) = R0 con varios v0: dibujar antes y luego bisect
g = 9.80665
R0 = 80

def alcance(theta, v0):
    return v0**2 * np.sin(2 * theta) / g

def f_alc(theta, v0, R0):              # f(theta) - R0: raíz <=> alcance = R0
    return alcance(theta, v0) - R0

th = np.linspace(0, np.pi / 2, 400)    # dominio del enunciado
fig, ax = plt.subplots(1, 2, figsize=(11, 4.5))
for v0 in (20, 30, 40, 50, 60):
    ax[0].plot(th, alcance(th, v0), label=f"$v_0$ = {v0}")
    ax[1].plot(th, f_alc(th, v0, R0), label=f"$v_0$ = {v0}")
ax[0].axhline(R0, color="k", ls="--")  # corta la línea y = R0
ax[1].axhline(0, color="k")            # corta el eje x (mismas soluciones)
ax[0].set_title("$f(\\theta)$ y la línea $R_0$")
ax[1].set_title("$f(\\theta) - R_0$ y el eje $x$")
for a in ax:
    a.set_xlabel("$\\theta$ (rad)"); a.legend(); a.grid(True)
plt.show()

for v0 in (20, 30, 40, 50, 60):
    if v0**2 / g < R0:
        print(f"v0 = {v0}: alcance máx. {v0**2 / g:.1f} < {R0}: sin raíz")
        continue
    r1 = bisect(f_alc, 0, np.pi / 4, args=(v0, R0))        # lado izquierdo
    r2 = bisect(f_alc, np.pi / 4, np.pi / 2, args=(v0, R0))  # lado derecho
    print(f"v0 = {v0}: theta = {r1:.5f} y {r2:.5f} rad "
          f"({np.degrees(r1):.2f}° y {np.degrees(r2):.2f}°), "
          f"suma = {r1 + r2:.5f}")


# ---
# ## 1.11 Ejercicio resuelto entero, paso a paso: AE05 Ej. 2 (proyectil, $f(\theta) = R$)
# 
# **Enunciado.** Una bola sale del suelo con ángulo $0 \le \theta \le \pi/2$ y velocidad $v_0$. Sin rozamiento, el alcance es
# $$R = \frac{v_0^2 \sin(2\theta)}{g}, \qquad g = 9.80665\ \text{m/s}^2 .$$
# Se quiere dar en un blanco a $R = 80$ m. Se pide: (1) reescribirlo como $f(\theta) = R$; (2) dibujar $f$ para $v_0 = 20, 30, 40, 50, 60$; (3) ¿se puede usar bisección sea cual sea $v_0$? Calcular los ángulos para $v_0 = 40$; (4) dibujar $\theta(v_0)$, el menor ángulo que da en el blanco, para $v_0$ entre 30 y 50.
# 
# **Quién es quién.** La **incógnita es solo $\theta$**. $v_0$ (los cinco valores), $R = 80$ y $g$ son **datos**: para cada $v_0$ se resuelve una ecuación de **una** variable (un bucle sobre $v_0$, no un problema de dos variables).
# 
# **Paso 1: reescribir.** $f(\theta) = \dfrac{v_0^2 \sin(2\theta)}{g}$ y se busca $f(\theta) = R$. Para usar bisección se pasa a **«algo $= 0$»**: $\;h(\theta) = f(\theta) - R = 0$.
# 
# **Por qué se resta 80 (el «80» del ejercicio).** La curva $f(\theta)$ es un alcance, siempre $\ge 0$, y **no corta el eje $x$**: corta la línea horizontal $y = 80$. Al restar 80 toda la curva baja 80 y esa línea pasa a ser el eje $x$; los cortes con el eje de $h$ son los mismos $\theta$ que los cortes de $f$ con $y = 80$. La bisección necesita un **cambio de signo** de $h$, y eso solo ocurre si $f$ llega a 80.
# 
# **Paso 2: dibujar** con el dominio del enunciado ($0$ a $\pi/2$) y una curva por cada $v_0$ en el **mismo** gráfico; `plt.show()` fuera del bucle. Se dibuja $f$ con la línea $y = 80$ y también $h = f - 80$ con el eje $x$.
# 
# **Paso 3: ¿se puede usar bisección siempre? No.**
# - Máximo de $f$: en $\theta = \pi/4$ vale $v_0^2/g$. Si $v_0^2/g < 80$ (aquí $v_0 = 20$: $40.8$) la curva **no llega** a 80 y $h$ no cambia de signo: no hay solución (y `bisection` lanza `ValueError`).
# - Si llega, hay **dos soluciones** (simetría respecto de $\pi/4$) y hay que dar **un intervalo por raíz**: $[0, \pi/4]$ (el menor ángulo) y $[\pi/4, \pi/2]$ (el mayor). Las dos suman $\pi/2$.
# - Si $v_0^2/g = 80$ exacto, la curva solo **toca** el 80 en $\pi/4$ y tampoco hay cambio de signo (raíz doble).
# 
# **Paso 4: $v_0 = 40$** con la bisección propia (1.3), que llama a $h$ con **un solo argumento**: se le da una `lambda` que fija `v0` y resta 80. Devuelve `(raíz, cota del error, iteraciones)`.
# 
# **Paso 5: $\theta(v_0)$ para $v_0 \in [30, 50]$.** El mismo cálculo dentro de un bucle sobre $v_0$, quedándose solo con la raíz **izquierda** (la menor) y guardándola en una lista; después se dibuja `plt.plot(v0s, thetas)`.

# In[13]:


# --- Pasos 1 y 2: f(theta), dibujo con la línea y = 80 y f - 80 con el eje x
g_p = 9.80665
R_obj = 80                                    # el 80 del enunciado

def alc(theta, v0):                           # f(theta) (v0 es un dato)
    return v0**2 * np.sin(2 * theta) / g_p

def h_alc(theta, v0):                         # h = f - R: se busca h = 0
    return alc(theta, v0) - R_obj

th_p = np.linspace(0, np.pi / 2, 400)         # dominio del enunciado
fig, ax = plt.subplots(1, 2, figsize=(11, 4.5))
for v0 in (20, 30, 40, 50, 60):
    ax[0].plot(th_p, alc(th_p, v0), label=f"$v_0$ = {v0}")
    ax[1].plot(th_p, h_alc(th_p, v0), label=f"$v_0$ = {v0}")
ax[0].axhline(R_obj, color="k", ls="--")      # corta la curva: soluciones
ax[1].axhline(0, color="k")                   # mismas soluciones, en y = 0
ax[0].set_title("$f(\\theta)$ y la línea $y = 80$")
ax[1].set_title("$h(\\theta) = f(\\theta) - 80$ y el eje $x$")
for a in ax:
    a.set_xlabel("$\\theta$ (rad)"); a.legend(); a.grid(True)
plt.show()


# In[14]:


# --- Paso 3: ¿hay cambio de signo? (se mira antes de aplicar bisección)
for v0 in (20, 30, 40, 50, 60):
    maximo = v0**2 / g_p                      # alcance máximo (theta = pi/4)
    print(f"v0 = {v0}: alcance máximo {maximo:6.1f} -> ", end="")
    print("2 soluciones" if maximo > R_obj else "SIN solución")

try:
    bisection(lambda t: h_alc(t, 20), 0, np.pi / 4)
except ValueError as e:
    print("v0 = 20, bisección:", e)         # aviso de la bisección propia


# In[15]:


# --- Paso 4: v0 = 40 con la bisección propia (un intervalo por raíz)
v0 = 40
h40 = lambda theta: h_alc(theta, v0)          # una sola variable: theta
t1, e1, n1 = bisection(h40, 0, np.pi / 4)             # raíz izquierda
t2, e2, n2 = bisection(h40, np.pi / 4, np.pi / 2)     # raíz derecha
print(f"theta1 = {t1:.6f} rad = {np.degrees(t1):.3f}°  "
      f"(error <= {e1:.1e}, {n1} iteraciones)")
print(f"theta2 = {t2:.6f} rad = {np.degrees(t2):.3f}°  "
      f"(error <= {e2:.1e}, {n2} iteraciones)")
print("suma =", t1 + t2, " (pi/2 =", np.pi / 2, ")")
print("comprobación: alcance en theta1 y theta2 =",
      alc(t1, v0), alc(t2, v0))               # deben dar 80
# solución exacta: 0.5 * arcsin(R g / v0^2) y pi/2 menos esa
print("exacta:", 0.5 * np.arcsin(R_obj * g_p / v0**2),
      np.pi / 2 - 0.5 * np.arcsin(R_obj * g_p / v0**2))


# In[16]:


# --- Paso 5: theta(v0) = menor ángulo que da en el blanco, v0 entre 30 y 50
v0s = np.linspace(30, 50, 41)
thetas = []
for v0 in v0s:                      # cada v0: otra ecuación de 1 variable
    h_v = lambda theta: h_alc(theta, v0)   # usa el v0 de ESTA vuelta
    t_menor, _, _ = bisection(h_v, 0, np.pi / 4)   # solo la raíz izquierda
    thetas.append(t_menor)
thetas = np.array(thetas)

plt.plot(v0s, thetas, "b-", label="bisección")
plt.plot(v0s, 0.5 * np.arcsin(R_obj * g_p / v0s**2), "r--",
         label="fórmula exacta")
plt.xlabel("$v_0$ (m/s)"); plt.ylabel("$\\theta$ (rad)")
plt.legend(); plt.grid(True); plt.show()
print("error máx. frente a la exacta:",
      np.max(abs(thetas - 0.5 * np.arcsin(R_obj * g_p / v0s**2))))
print("theta(30) =", thetas[0], " theta(50) =", thetas[-1])


# ---
# ## 1.9 Métodos con salida completa: todas las aproximaciones, iteraciones y error estimado
# 
# (Material añadido de la chuleta de un compañero.) Si piden **la lista de aproximaciones** o **el nº de iteraciones**, programa el método guardando cada $x_n$:
# 
# - Secante: $x_{n+1} = x_n - \dfrac{f(x_n)(x_n - x_{n-1})}{f(x_n) - f(x_{n-1})}$ (sin derivada, orden $\approx 1.618$). Criterio en $y$: $|f(x_n)| <$ `ytol`.
# - Newton: $x_{n+1} = x_n - f(x_n)/f'(x_n)$ (orden 2 si converge). Criterio en $x$: error $= |x_{n+1} - x_n| <$ `xtol`.
# - Siempre un **`maxiter`**: si se agota, avisa (`raise Exception`) en lugar de quedarte en un bucle infinito.
# - SciPy: `newton(f, x0, fprime=fp, full_output=True)` es Newton; **`newton(f, x0=2, x1=1, full_output=True)`** (sin `fprime`, con `x1`) es la **secante**. `full_output=True` devuelve `(raíz, info)` con `info.iterations`, `info.converged`. `bisect(..., full_output=True)` también, con `info.iterations`.

# In[17]:


# --- Secante y Newton con todas las aproximaciones / iteraciones (x^2 - 2)
f_n = lambda x: x**2 - 2
fp_n = lambda x: 2 * x

def secante_completa(f, x0, x1, ytol=1e-10, maxiter=100):
    aprox = [x0, x1]
    while abs(f(aprox[-1])) > ytol and len(aprox) < maxiter + 2:
        xn, xn_1 = aprox[-1], aprox[-2]
        aprox.append(xn - f(xn) * (xn - xn_1) / (f(xn) - f(xn_1)))
    if abs(f(aprox[-1])) > ytol:
        raise Exception(f"no converge tras {maxiter} iteraciones")
    return aprox[-1], np.array(aprox)

def newton_completo(f, fp, x0, xtol=1e-8, maxiter=100):
    x, error, k = x0, np.inf, 0
    while error > xtol and k < maxiter:
        xnew = x - f(x) / fp(x)
        error, x, k = abs(xnew - x), xnew, k + 1
    return x, error, k              # raíz, error estimado, iteraciones

raiz_s, aprox_s = secante_completa(f_n, 2, 1)
print("secante:", raiz_s, "tras", len(aprox_s) - 2, "iteraciones")
print("Newton con 2 iter.:", newton_completo(f_n, fp_n, 1, 1e-8, 2))
print("Newton con 10 iter.:", newton_completo(f_n, fp_n, 1, 1e-8, 10))
r_n, info_n = newton(f_n, 1, fprime=fp_n, full_output=True)
print("SciPy Newton :", r_n, info_n.iterations, info_n.converged)
r_s, info_s = newton(f_n, x0=2, x1=1, full_output=True)   # secante
print("SciPy secante:", r_s, info_s.iterations, info_s.converged)


# ---
# # 2. EDOs CON VALOR INICIAL (IVP) · `solve_ivp`
# 
# ## 2.1 Receta paso a paso
# 
# 1. **Despejar la derivada de mayor orden**: escribir la ecuación como $y' = f(t, y)$.
# 2. **Si es de orden n, pasarla a un sistema de n EDOs de primer orden** (variables $y_1 = y,\ y_2 = y',\ \dots$).
#    - Ejemplo: $x'' + c\,x' + k\,x = F(t)$ ⇒ $y_1 = x,\ y_2 = x'$ ⇒ $y_1' = y_2,\ y_2' = F(t) - c\,y_2 - k\,y_1$.
#    - Si piden además una magnitud que es la integral de otra (altura: $h' = v$), **se añade como otra ecuación** del sistema.
# 3. **Programar `f(t, y)`**: siempre con los argumentos en ese orden, `(t, y)`, y devolviendo una lista con las derivadas en el mismo orden que `y`.
# 4. **Condición inicial `y0` como lista**, incluso con una sola ecuación: `y0 = [0]`.
# 5. **Resolver**: `sol = integ.solve_ivp(f, [t0, tf], y0, t_eval=ts)`. Pon `t_eval` para que la curva salga suave.
# 6. **Extraer**: `sol.t` (tiempos) y `sol.y[i, :]` (variable i). Comprueba `sol.success`.
# 7. **Dibujar** con ejes, unidades y leyenda.
# 8. **Equilibrio**: resolver $f(y^*) = 0$ (a mano o con `brentq`). **Instante en que se alcanza un valor**: usar `events`.

# ## 2.2 Teoría para justificar
# 
# - **Equilibrio (punto fijo, velocidad terminal…)**: valor $y^*$ con $f(t, y^*) = 0$. Si empiezas en él, te quedas en él ($y' = 0$ para todo $t$).
# - **Estabilidad** (EDO escalar $y' = f(y)$): si $f'(y^*) < 0$ el equilibrio es **estable** (las soluciones cercanas se acercan); si $f'(y^*) > 0$ es inestable.
# - **Escala de tiempo**: linealizando cerca del equilibrio, $y - y^* \sim e^{f'(y^*)\,t}$, con $\tau = 1/|f'(y^*)|$. En unas $3\tau$ se alcanza ≈ 95 % del valor final.
# - **Métodos**:
#   - Euler explícito: $y_{n+1} = y_n + h f(t_n, y_n)$, orden 1 (error global $O(h)$).
#   - Runge-Kutta: varias evaluaciones de $f$ por paso. RK4 tiene orden 4.
#   - `solve_ivp` usa por defecto **RK45**: Runge-Kutta de orden 5 con estimación del error de orden 4 y **paso adaptativo** (el paso se ajusta para cumplir `rtol`, `atol`).
#   - Para problemas **rígidos** (stiff), que van muy lentos con RK45, se usa `method="Radau"`, `"BDF"` o `"LSODA"`.
# - **Existencia y unicidad** (Picard–Lindelöf): si $f$ es continua y Lipschitz en $y$, el IVP tiene solución única.

# ## 2.3 Plantilla de código

# In[18]:


# ---------- PLANTILLA IVP ----------
def f(t, y):
    y1, y2 = y                         # desempaquetar (y1 = x, y2 = x')
    # ejemplo: x'' + 0.5x' + 4x = 0  ->  devuelve [y1', y2']
    return [y2, -0.5 * y2 - 4 * y1]

t0, tf = 0, 10
ts = np.linspace(t0, tf, 500)          # tiempos donde quiero la solución
y0 = [1, 0]                            # x(0) = 1, x'(0) = 0
sol = integ.solve_ivp(f, [t0, tf], y0, t_eval=ts, rtol=1e-8, atol=1e-10)
print(sol.message)

plt.plot(sol.t, sol.y[0, :], label="$x(t)$")
plt.plot(sol.t, sol.y[1, :], label="$x'(t)$")
plt.xlabel("$t$"); plt.legend(); plt.grid(True); plt.show()

# Otras opciones útiles:
#  - dense_output=True  ->  sol.sol(t) evalúa la solución en cualquier t
#  - events=func        ->  instantes en que func(t, y) = 0
#                           (sol.t_events, sol.y_events)
#  - args=(p1, p2)      ->  parámetros extra: def f(t, y, p1, p2)
#  - method="Radau"     ->  problemas rígidos


# In[19]:


# Euler explícito (por si piden programar un método a mano)
def euler(f, t0, tf, y0, N):
    ts = np.linspace(t0, tf, N + 1)
    h = ts[1] - ts[0]
    ys = np.zeros((len(y0), N + 1))
    ys[:, 0] = y0
    for n in range(N):
        ys[:, n + 1] = ys[:, n] + h * np.array(f(ts[n], ys[:, n]))
    return ts, ys

te, ye = euler(f, 0, 10, [1, 0], 2000)
print("Euler x(10) =", ye[0, -1], "  solve_ivp x(10) =", sol.y[0, -1])


# ## 2.4 Ejemplo resuelto: Ejercicio 2.2 (dron con resistencia cuadrática)
# 
# $m v' = F_T - mg - \tfrac12\rho C_d A\, v|v|$, con $v(0) = 0$.
# 
# **Forma explícita:**
# $$v'(t) = f(t, v) = \frac{F_T - mg - \tfrac12 \rho C_d A\, v|v|}{m}$$
# 
# **Velocidad terminal:** $v' = 0$ ⇒ $\tfrac12\rho C_d A\, v_t^2 = F_T - mg$ ⇒ $v_t = \sqrt{\dfrac{2(F_T - mg)}{\rho C_d A}}$. Existe (con $v_t > 0$) porque $F_T = 20\text{ N} > mg = 11.77\text{ N}$.

# In[20]:


m, rho, Cd, A, FT, g0 = 1.2, 1.225, 1.0, 0.05, 20.0, 9.81
kd = 0.5 * rho * Cd * A                      # coeficiente de resistencia

def f(t, y):
    v = y[0]
    return [(FT - m * g0 - kd * v * np.abs(v)) / m]

# Velocidad terminal: analítica y numérica (raíz de f)
v_t = np.sqrt((FT - m * g0) / kd)
print("v_t analítica =", v_t, "m/s")
print("v_t con brentq =", brentq(lambda v: f(0, [v])[0], 0, 100), "m/s")

# Escala de tiempo: linealizar -> f'(v_t) = -2 kd v_t / m
tau = m / (2 * kd * v_t)
print("tau (linealizada) =", tau, "s;  3*tau =", 3 * tau, "s")

t0, tf = 0, 15
ts = np.linspace(t0, tf, 600)
sol = integ.solve_ivp(f, [t0, tf], [0.0], t_eval=ts)

plt.figure(figsize=(8, 4.5))
plt.plot(sol.t, sol.y[0, :], label="$v(t)$")
plt.axhline(v_t, color="k", ls="--", label="$v_t$")
plt.xlabel("$t$ (s)"); plt.ylabel("$v$ (m/s)")
plt.legend(); plt.grid(True); plt.show()


# **Escala de tiempo (respuesta modelo):** la velocidad se aproxima a $v_t \approx 16.4$ m/s en **unos pocos segundos**. A los ~4–5 s ya está por encima del 95 %. Linealizando, $\tau = m/(\rho C_d A v_t) \approx 1.2$ s, y en $3\tau$ a $4\tau$ se alcanza el régimen. (La solución exacta es $v = v_t\tanh(t/T)$ con $T = m/(k v_t) \approx 2.39$ s; sirve para comprobar.)
# 
# **Sistema ampliado $(v, h)$:** $\;v' = f(t, v),\quad h' = v,\quad v(0) = 0,\ h(0) = 0$.
# 
# **BONUS (95 % de $v_t$):** se usa un **evento**: una función que vale 0 cuando $v = 0.95\,v_t$.

# In[21]:


def f2(t, Y):
    v, h = Y
    return [(FT - m * g0 - kd * v * np.abs(v)) / m,   # v'
            v]                                        # h' = v

def llega95(t, Y):              # se anula cuando v = 0.95 v_t
    return Y[0] - 0.95 * v_t
llega95.direction = 1           # solo cuando cruza subiendo

sol2 = integ.solve_ivp(f2, [0, 15], [0.0, 0.0], t_eval=ts, events=llega95,
                       rtol=1e-8, atol=1e-10)

t95 = sol2.t_events[0][0]
h95 = sol2.y_events[0][0][1]
print(f"Alcanza el 95% de v_t en t = {t95:.3f} s")
print(f"Altitud en ese instante h = {h95:.2f} m")

fig, ax = plt.subplots(1, 2, figsize=(11, 4))
ax[0].plot(sol2.t, sol2.y[0], label="$v(t)$")
ax[0].axhline(v_t, color="k", ls="--", label="$v_t$")
ax[0].axhline(0.95 * v_t, color="r", ls=":", label="$0.95\\,v_t$")
ax[0].axvline(t95, color="r", ls=":")
ax[0].set_xlabel("$t$ (s)"); ax[0].set_ylabel("$v$ (m/s)")
ax[0].legend(); ax[0].grid(True)
ax[1].plot(sol2.t, sol2.y[1], label="$h(t)$")
ax[1].plot(t95, h95, "ro", label=f"t = {t95:.2f} s")
ax[1].set_xlabel("$t$ (s)"); ax[1].set_ylabel("$h$ (m)")
ax[1].legend(); ax[1].grid(True)
plt.tight_layout(); plt.show()

# Sin eventos (menos preciso): primer índice que supera el umbral
i = np.argmax(sol2.y[0] >= 0.95 * v_t)
print("Sin eventos: t ≈", sol2.t[i], " h ≈", sol2.y[1, i])


# ---
# ## 2.5 Varias condiciones iniciales: diagrama de fase, amplitud $A(\text{pos})$ y ajuste polinómico
# 
# Es el tipo de apartado «suelta el objeto desde 20 posiciones distintas y estudia qué pasa» (por ejemplo el **flotador cónico** del AE_06). Se usa **la misma `f(t, y)` de 2.3**: lo único que cambia es la condición inicial, que se repite en un bucle.
# 
# ### Receta paso a paso
# 
# 1. **Condición inicial**: «se suelta desde `pos`» significa posición `pos` y **velocidad 0**, es decir `y0 = [pos, 0]`. `pos` es solo la posición; la velocidad inicial es el segundo número.
# 2. **Diagrama de fase** (posición en el eje x, velocidad en el eje y):
#    - `for pos in np.linspace(p1, p2, 20):` resuelve con `y0 = [pos, 0]` y dibuja `plt.plot(sol.y[0], sol.y[1])`.
#    - El `plot` va **dentro** del bucle; `plt.show()` (y los `xlabel`, `ylabel`) **fuera**, para que salgan las 20 curvas en una sola figura.
#    - **Los 20 valores son posiciones iniciales, no tiempos.** El tiempo `ts` es siempre el mismo (`t0` a `tf`).
# 3. **Amplitud `A(pos)`**: una función que resuelve con `y0 = [pos, 0]` y **devuelve un número**: `(sol.y[0].max() - sol.y[0].min()) / 2`.
#    - `tf` tiene que cubrir **varios periodos** (si dudas, súbelo y comprueba que `A` no cambia).
#    - Para dibujarla: `As = [A(p) for p in poss]` y `plt.plot(poss, As)`.
# 4. **Ajuste polinómico** con $n$ puntos $(x_i, A(x_i))$ y grado $d$:
#    - `c = np.polyfit(x, Ax, d)` devuelve los coeficientes; `np.polyval(c, xx)` evalúa el polinomio en una malla fina `xx`.
#    - Dibuja los **datos como puntos** (`"o"`) y cada polinomio como **línea**.
#    - **Qué ajuste es mejor**: compara el error máximo `np.max(np.abs(np.polyval(c, xx) - A_fina))`, donde `A_fina` es la amplitud calculada en `xx`.
# 5. **Comenta en Markdown** (ver teoría): forma de las curvas cerradas, linealidad o no de `A(pos)`, qué grado basta.
# 
# ### Teoría para justificar
# 
# - **Plano de fase**: cada solución es la curva $t \mapsto (y(t), \dot y(t))$. Por **unicidad** (Picard–Lindelöf) dos trayectorias **no se cruzan**.
# - **Equilibrios**: son los puntos $(y^*, 0)$ con $f(y^*) = 0$. Las **curvas cerradas** alrededor de un equilibrio estable son **oscilaciones periódicas** (un «centro»).
# - **Sin rozamiento hay energía conservada**: si $\ddot y = -V'(y)$, entonces $E = \tfrac12\dot y^2 + V(y)$ es constante, y las curvas del diagrama son **curvas de nivel de $E$**. Por eso salen cerradas. Con rozamiento serían **espirales** hacia el equilibrio.
# - **Amplitud**: al soltar desde reposo en `pos`, ese punto es un **extremo** del movimiento. El otro extremo $y_2$ cumple $V(y_2) = V(\text{pos})$. Con $V$ **asimétrica** el otro extremo **no** es $-\text{pos}$ (ni $2y^* - \text{pos}$), así que la amplitud no es simplemente `pos` ni `pos - y*`.
# - **Pequeñas vs grandes oscilaciones**: cerca del equilibrio la ecuación se **linealiza** (oscilador armónico) y la amplitud crece **proporcionalmente** a la distancia inicial al equilibrio (`A(pos)` es casi una **recta**). Lejos, domina la no linealidad: `A(pos)` se **curva** y el periodo depende de la amplitud.
# - **Ajuste por mínimos cuadrados**: con 10 puntos y grado 1, 2 o 3 el polinomio **aproxima** (no pasa por los puntos). Con grado 9 **interpolaría**. Más grado reduce el error **dentro** del intervalo de ajuste, pero **fuera** de él extrapola mal. Si con grado 1 el error ya es pequeño, la relación es prácticamente lineal.
# - Si el enunciado define la amplitud como **distancia máxima al equilibrio**, usa `np.max(np.abs(sol.y[0] - y_eq))` en lugar de `(máx − mín)/2`.

# ### Plantilla 1: diagrama de fase con 20 condiciones iniciales
# 
# Ejemplo (sin rozamiento): $\ddot y = -y + y^2$, con equilibrio **estable** en $y=0$ e **inestable** en $y=1$. Se nombra `f_osc` (y no `f`) para no pisar la `f` de los ejemplos anteriores.

# In[22]:


# ---------- PLANTILLA: VARIAS CONDICIONES INICIALES ----------
def f_osc(t, u):
    u1, u2 = u                        # u1 = y, u2 = y'
    return [u2, -u1 + u1**2]          # y'' = -y + y^2

t0, tf = 0, 40
ts_fase = np.linspace(t0, tf, 800)    # el tiempo es siempre el mismo
poss = np.linspace(0.05, 0.9, 20)     # 20 POSICIONES iniciales

plt.figure(figsize=(6, 5))
for pos in poss:
    sol = integ.solve_ivp(f_osc, [t0, tf], [pos, 0], t_eval=ts_fase,
                          rtol=1e-8, atol=1e-10)
    plt.plot(sol.y[0], sol.y[1])      # DENTRO del bucle
plt.plot(0, 0, "ko", label="equilibrio estable $(0, 0)$")
plt.xlabel("$y$"); plt.ylabel("$\\dot y$"); plt.title("Diagrama de fase")
plt.legend(); plt.grid(True)
plt.show()                            # FUERA del bucle


# ### Plantilla 2: función de amplitud $A(\text{pos})$
# 
# Se llama `Amp` para no pisar `A` (el área del dron en 2.4). En el enunciado se llamará `A(pos)`.

# In[23]:


def Amp(pos, tf=60):
    # Amplitud = (max - min)/2 de y(t) soltando desde [pos, 0]
    s = integ.solve_ivp(f_osc, [0, tf], [pos, 0],
                        t_eval=np.linspace(0, tf, 3000),
                        rtol=1e-9, atol=1e-11)
    return (s.y[0].max() - s.y[0].min()) / 2

pp = np.linspace(0.05, 0.95, 60)
Aps = np.array([Amp(p) for p in pp])

plt.figure(figsize=(6, 4))
plt.plot(pp, Aps, label="$A(\\mathrm{pos})$")
plt.plot(pp, pp, "k--", label="$A = \\mathrm{pos}$ (referencia lineal)")
plt.xlabel("pos (desplazamiento inicial)"); plt.ylabel("amplitud")
plt.legend(); plt.grid(True)
plt.show()


# ### Plantilla 3: aproximar $A(\text{pos})$ con polinomios de grado 1, 2 y 3
# 
# 10 puntos equiespaciados en $[0.05,\ 0.7]$. Para repetirlo en otro intervalo (por ejemplo $[0.8,\ 0.95]$) solo hay que cambiar `p_ini` y `p_fin`.

# In[24]:


p_ini, p_fin = 0.05, 0.7
x10 = np.linspace(p_ini, p_fin, 10)       # los 10 puntos del ajuste
A10 = np.array([Amp(p) for p in x10])
xx2 = np.linspace(p_ini, p_fin, 200)      # malla fina para comparar
A_fina = np.array([Amp(p) for p in xx2])

plt.figure(figsize=(7, 4.5))
plt.plot(x10, A10, "ko", label="datos (10 puntos)")
for grado in (1, 2, 3):
    c = np.polyfit(x10, A10, grado)        # coeficientes
    pol = np.polyval(c, xx2)               # polinomio en la malla fina
    err = np.max(np.abs(pol - A_fina))     # error maximo
    plt.plot(xx2, pol, label=f"grado {grado}  (error max {err:.1e})")
    print(f"grado {grado}: error max = {err:.2e}")
plt.xlabel("pos"); plt.ylabel("$A(\\mathrm{pos})$")
plt.legend(); plt.grid(True)
plt.show()


# **Respuesta modelo (Markdown):**
# - **Diagrama de fase**: las curvas son **cerradas** y anidadas alrededor del equilibrio estable $(0,0)$, es decir, todas las soluciones son **oscilaciones periódicas**. No se cruzan (unicidad). Las más pequeñas son casi elipses (comportamiento lineal); las más grandes se **deforman** (no linealidad) y se acercan al equilibrio inestable $y=1$.
# - **Amplitud**: `A(pos)` empieza siendo **casi $A = \text{pos}$** (recta de pendiente ≈ 1) y luego se **curva hacia abajo** (queda por debajo de la recta), porque el otro extremo del movimiento no es simétrico respecto al equilibrio: el potencial es asimétrico.
# - **Ajuste**: la **recta (grado 1)** deja un error máximo de orden $10^{-2}$; con **grado 2** baja a ≈ $4\times10^{-4}$ y con **grado 3** a ≈ $10^{-4}$ (las curvas de grado 2 y 3 casi se solapan en la gráfica). Mejora mucho al pasar de grado 1 a 2 (hay curvatura real) y poco de 2 a 3, así que **el grado 2 basta**. La amplitud **no** es lineal en el desplazamiento inicial, aunque para $\text{pos}$ pequeño lo parezca.

# ---
# ## 2.6 Euler mejorado y métodos implícitos (programar un método a mano)
# 
# **Los cinco métodos de un paso** (con $h$ fijo, $t_{n+1} = t_n + h$):
# 
# | Método | Fórmula | ¿Explícito? | Orden |
# |---|---|---|---|
# | Euler (adelante) | $y_{n+1} = y_n + h f(t_n, y_n)$ | sí | 1 |
# | Euler mejorado (Heun) | $y_{n+1} = y_n + \tfrac h2\left[f(t_{n+1},\, y_n + h f(t_n,y_n)) + f(t_n, y_n)\right]$ | sí | 2 |
# | Euler hacia atrás | $y_{n+1} = y_n + h f(t_{n+1}, y_{n+1})$ | **implícito** | 1 |
# | Trapecio | $y_{n+1} = y_n + \tfrac h2\left[f(t_{n+1}, y_{n+1}) + f(t_n, y_n)\right]$ | **implícito** | 2 |
# | Punto medio implícito | $y_{n+1} = y_n + h f\!\left(\tfrac{t_{n+1}+t_n}{2},\, \tfrac{y_{n+1}+y_n}{2}\right)$ | **implícito** | 2 |
# 
# - **Estrategia para los implícitos**: en cada paso hay que **resolver una ecuación** en la incógnita $y_{n+1}$. Se escribe como $G(z) = z - (\text{lado derecho}) = 0$ y se resuelve con `root` (o Newton, o iteración de punto fijo si $h$ es pequeño), usando $y_n$ como punto inicial. Si la EDO es lineal se puede despejar a mano.
# - **Ventaja de los implícitos**: son estables en problemas **rígidos** con pasos grandes, a cambio de más coste por paso.
# - **Número de pasos** a partir del paso $h$: `N = int((tf - t0)/h)` (con `[0, 60]` y $h = 6$ sale $N = 10$).
# - **Cota del error de Euler** (para elegir $h$): $|e_n| \le h\,\dfrac{e^{L(t_n - t_0)} - 1}{2L}\,\max|\ddot y|$, con $L = \max|\partial f/\partial y|$. Despejando: $h \le \dfrac{2L\cdot\text{tol}}{(e^{L(t_n-t_0)}-1)\,\max|\ddot y|}$. Es una cota **pesimista**: en la práctica se comprueba comparando con la solución exacta.
# - **Orden observado**: si al duplicar $N$ el error baja ≈ 2× el orden es 1; ≈ 4× es el orden 2.

# In[25]:


# Un paso de cada método. f(t, y) devuelve una lista o array; y es un array.
def paso_euler(f, t, y, h):
    return y + h * np.array(f(t, y))

def paso_heun(f, t, y, h):                 # Euler mejorado
    k1 = np.array(f(t, y))
    k2 = np.array(f(t + h, y + h * k1))
    return y + h / 2 * (k1 + k2)

def paso_euler_atras(f, t, y, h):          # implícito (z = y_{n+1})
    return root(lambda z: z - y - h * np.array(f(t + h, z)), y).x

def paso_trapecio(f, t, y, h):             # implícito
    fy = np.array(f(t, y))
    return root(lambda z: z - y - h / 2 * (np.array(f(t + h, z)) + fy), y).x

def paso_punto_medio(f, t, y, h):          # implícito
    G = lambda z: z - y - h * np.array(f(t + h / 2, (z + y) / 2))
    return root(G, y).x

def un_paso(paso, f, y0, t0, tf, N):
    ts = np.linspace(t0, tf, N + 1)
    h = ts[1] - ts[0]
    ys = np.zeros((len(y0), N + 1))
    ys[:, 0] = y0
    for n in range(N):
        ys[:, n + 1] = paso(f, ts[n], ys[:, n], h)
    return ts, ys

# Prueba con y' = t - y, y(0) = 1  (exacta: y = t - 1 + 2 e^{-t})
f_t = lambda t, y: [t - y[0]]
exacta = lambda t: t - 1 + 2 * np.exp(-t)
metodos = {"Euler": paso_euler, "Heun": paso_heun,
           "Euler atrás": paso_euler_atras,
           "Trapecio": paso_trapecio, "Punto medio": paso_punto_medio}
print(f"{'método':12s} {'N=10':>10s} {'N=20':>10s} {'N=40':>10s}  orden")
for nombre, paso in metodos.items():
    errs = []
    for N in (10, 20, 40):
        ts_m, ys_m = un_paso(paso, f_t, [1.0], 0, 5, N)
        errs.append(abs(ys_m[0, -1] - exacta(5)))
    print(f"{nombre:12s} {errs[0]:10.2e} {errs[1]:10.2e} {errs[2]:10.2e}   "
          f"{np.log2(errs[1] / errs[2]):.2f}")


# ---
# ## 2.7 Otras herramientas de IVPs: campo de direcciones, `args`, puntos del método adaptativo, fuerzas a trozos y parámetro objetivo
# 
# **Campo de direcciones** de $y' = f(t, y)$: `plt.streamplot(X, Y, T, V)` con `X, Y = np.meshgrid(...)`, `T = np.ones_like(V)` (componente horizontal) y `V = f(X, Y)`. Encima se dibujan algunas soluciones de `solve_ivp`.
# 
# **Sistemas con parámetros**: `def f(t, z, a, b): ...` y `solve_ivp(f, ..., args=(a, b))`, con los parámetros **en el mismo orden**. Si las órbitas no se cierran o la solución es imprecisa, **baja `rtol`** (por defecto es $10^{-3}$): `rtol=1e-8`.
# 
# **Dibujar solo los puntos del método adaptativo**: **sin `t_eval`** `sol.t` son los nodos que elige el método (pasos propios). Para interpolarlos se repite con `t_eval` y se dibujan las dos cosas.
# 
# **Fuerzas a trozos**: se escriben dentro de `f` con `if t < t1:`. Como la fuerza **salta**, con la tolerancia por defecto el error puede ser grande. Lo más seguro es **partir el intervalo en el salto**: se resuelve en $[t_0, t_1]$ y se continúa en $[t_1, t_f]$ usando el estado final como condición inicial (también ayuda bajar `rtol`).
# 
# **Integrar hacia atrás**: `t_span=[0, -5]` (el segundo valor menor que el primero) resuelve para $t$ decreciente.
# 
# **Magnitud de la solución en función de un parámetro**: función `g(p)` que resuelve y devuelve lo que piden:
# - máximo: `np.max(sol.y[i])`; valor final: `sol.y[i, -1]`; instante del máximo: `sol.t[np.argmax(sol.y[i])]`.
# - Para el $p$ que da un **valor objetivo**: se dibuja `g(p) - objetivo` para varios $p$ (buscar el cambio de signo) y se aplica `bisect` (1.5).

# In[26]:


# --- Campo de direcciones de y' = y(1 - y) - 0.2 (pesca con extracción)
Xg, Yg = np.meshgrid(np.linspace(0, 6, 40), np.linspace(-0.2, 1.4, 40))
Vg = Yg * (1 - Yg) - 0.2                  # f(t, y); aquí sin t
plt.figure(figsize=(7, 4.5))
plt.streamplot(Xg, Yg, np.ones_like(Vg), Vg, density=1.3, color="0.65")
for y0_ in (0.05, 0.3, 0.5, 0.9, 1.3):
    fy = lambda t, y: [y[0] * (1 - y[0]) - 0.2]
    s_ = integ.solve_ivp(fy, [0, 6], [y0_], t_eval=np.linspace(0, 6, 200))
    plt.plot(s_.t, s_.y[0], lw=2)
plt.xlim(0, 6); plt.ylim(-0.2, 1.4)
plt.xlabel("$t$"); plt.ylabel("$y$"); plt.grid(True); plt.show()


# In[27]:


# --- Sistema con parámetros (args), rtol y varias condiciones iniciales
def lv(t, z, a, b, c, d):                       # presas x, depredadores y
    x, y = z
    return [x * (a - b * y), -y * (c - d * x)]

par = (1.0, 1.0, 1.0, 1.0)                      # (a, b, c, d) en este orden
eq = root(lambda z: lv(0, z, *par), [1.2, 0.8]).x   # (c/d, a/b)
ts_lv = np.linspace(0, 20, 600)

fig, ax = plt.subplots(1, 2, figsize=(11, 4.5))
for rtol in (1e-3, 1e-8):               # por defecto y bajo
    k = 0 if rtol == 1e-3 else 1
    for r in np.arange(0.4, 1.6, 0.2):
        s_ = integ.solve_ivp(lv, [0, 20], [r, 1.0], t_eval=ts_lv,
                             args=par, rtol=rtol)
        ax[k].plot(s_.y[0], s_.y[1])
    ax[k].plot(*eq, "ko")
    ax[k].set_title(f"rtol = {rtol}"); ax[k].set_xlabel("presas")
    ax[k].grid(True)
ax[0].set_ylabel("depredadores"); plt.show()
print("equilibrio:", eq)


# In[28]:


# --- Puntos del método adaptativo (sin t_eval) frente a la interpolación
f_ad = lambda t, y: [-2 * y[0] + np.sin(5 * t)]
sol_ad = integ.solve_ivp(f_ad, [0, 6], [1.0], method="RK45")   # sin t_eval
sol_in = integ.solve_ivp(f_ad, [0, 6], [1.0], t_eval=np.linspace(0, 6, 300))
print("puntos del método adaptativo:", len(sol_ad.t))
plt.plot(sol_ad.t, sol_ad.y[0], "ro", label="puntos del método adaptativo")
plt.plot(sol_in.t, sol_in.y[0], "b-", label="solución en una malla fina")
plt.xlabel("$t$"); plt.legend(); plt.grid(True); plt.show()

# --- Fuerza a trozos dentro de f: y' = -y + P(t), P = 10 si t < 2 y 0 si no
def f_trozos(t, y):
    P = 10.0 if t < 2 else 0.0
    return [-y[0] + P]
y2_exacta = 10 * (1 - np.exp(-2))

# a) todo de una vez, tolerancia por defecto: el salto se paga con error
sol_tr = integ.solve_ivp(f_trozos, [0, 6], [0.0],
                         t_eval=np.linspace(0, 6, 400))
y2_a = np.interp(2, sol_tr.t, sol_tr.y[0])
print("a) un solo solve_ivp : error en t=2 =", abs(y2_a - y2_exacta))

# b) partiendo el intervalo en el salto (t = 2) y encadenando
s1 = integ.solve_ivp(lambda t, y: [-y[0] + 10], [0, 2], [0.0],
                     rtol=1e-8, atol=1e-10)
s2 = integ.solve_ivp(lambda t, y: [-y[0]], [2, 6], s1.y[:, -1],
                     rtol=1e-8, atol=1e-10)
print("b) intervalo partido  : error en t=2 =", abs(s1.y[0, -1] - y2_exacta))

# --- Parámetro que da un valor objetivo: y' = -k y + 1, y(0) = 0.
#     ¿Qué k hace y(5) = 0.3?  (exacta: y = (1 - e^{-kt})/k)
def final(k):
    s_ = integ.solve_ivp(lambda t, y: [-k * y[0] + 1], [0, 5], [0.0],
                         rtol=1e-10, atol=1e-12)
    return s_.y[0, -1]
g_obj = lambda k: final(k) - 0.3
ks = np.linspace(0.2, 6, 30)
plt.plot(ks, [g_obj(k) for k in ks]); plt.axhline(0, color="k")
plt.xlabel("k"); plt.ylabel("y(5) - 0.3"); plt.grid(True); plt.show()
k_star = bisect(g_obj, 0.2, 6)
comprob = (1 - np.exp(-5 * k_star)) / k_star      # debe dar 0.3
print("k* =", k_star, " comprobación (1 - e^{-5k})/k =", comprob)


# ---
# ## 2.8 Posición a partir de la velocidad: integral con Simpson (AE06 Ej. 2)
# 
# > Única excepción a «solo 2.º parcial»: el AE06 Ej. 2 pide la posición como **integral numérica** de la velocidad que sale de `solve_ivp`.
# 
# **Simpson compuesto** con $N$ subintervalos de paso $h$ (¡$N$ **par**, o sea nº **impar** de puntos!):
# $$\int_a^b y\,dt \approx \frac{h}{3}\Big[y_0 + 4\sum_{\text{impares}} y_i + 2\sum_{\text{pares}} y_i + y_N\Big]$$
# Error $O(h^4)$ (el trapecio, $O(h^2)$). En Python: `y[1:-1:2]` son los impares y `y[2:-1:2]` los pares.
# 
# - SciPy: `integ.simpson(y, x=t)` (valor final) y `integ.cumulative_simpson(y, x=t, initial=0)` (integral hasta cada $t$, un array).
# - **Velocidad en cualquier instante**: `solve_ivp(..., dense_output=True)` y `sol.sol(s)` (devuelve array `(2, len(s))`).
# - Alternativa **sin integrar**: añadir $x' = v_1$, $y' = v_2$ al sistema (sistema ampliado de 4 componentes, 2.4).

# In[29]:


# --- Simpson compuesto propio y prueba de orden: \int_0^pi sin = 2
def simpson_compuesta(y, h):
    n = len(y) - 1
    if n % 2 != 0:
        raise ValueError("hace falta un número impar de puntos")
    return h / 3 * (y[0] + 4 * np.sum(y[1:-1:2])
                    + 2 * np.sum(y[2:-1:2]) + y[-1])

print(f"{'N':>4s} {'Simpson':>10s} {'trapecio':>10s}")
for N in (10, 20, 40):
    xi = np.linspace(0, np.pi, N + 1); h_ = xi[1] - xi[0]
    print(f"{N:4d} {abs(simpson_compuesta(np.sin(xi), h_) - 2):10.2e} "
          f"{abs(integ.trapezoid(np.sin(xi), xi) - 2):10.2e}")
# al duplicar N: Simpson /16, trapecio /4


# In[30]:


# --- Bola con arrastre cuadrático: v' = -(Cd/m) sqrt(|v|) v - (0, g)
Cd_b, m_b, g_b = 0.3, 0.25, 9.80665
def f_bola(t, u):
    v1, v2 = u
    v = np.sqrt(v1**2 + v2**2)                 # módulo, calculado dentro
    return [-Cd_b / m_b * np.sqrt(v) * v1,
            -Cd_b / m_b * np.sqrt(v) * v2 - g_b]
th = np.deg2rad(30)                            # ¡grados a radianes!
u0 = [100 * np.cos(th), 100 * np.sin(th)]
ts_b = np.linspace(0, 3, 501)                  # 501 puntos = 500 subint.
sol_b = integ.solve_ivp(f_bola, [0, 3], u0, t_eval=ts_b, rtol=1e-10,
                        atol=1e-12, dense_output=True)
h_b = ts_b[1] - ts_b[0]

# a) posición en t = 3 integrando la velocidad
x3 = simpson_compuesta(sol_b.y[0], h_b)
y3 = simpson_compuesta(sol_b.y[1], h_b)
print("Simpson propio:", x3, y3)
print("integ.simpson :", integ.simpson(sol_b.y[0], x=ts_b),
      integ.simpson(sol_b.y[1], x=ts_b))

# b) comprobación con el sistema ampliado (v1, v2, x, y)
def f_amp(t, u):
    v1, v2, x, y = u
    dv1, dv2 = f_bola(t, [v1, v2])
    return [dv1, dv2, v1, v2]
sol_a = integ.solve_ivp(f_amp, [0, 3], u0 + [0, 0], t_eval=ts_b,
                        rtol=1e-10, atol=1e-12)
print("sist. ampliado:", sol_a.y[2, -1], sol_a.y[3, -1])


# In[31]:


# --- Posición en un array de instantes y trayectoria
def posicion(tt, n=200):                       # n subintervalos (par)
    pos = np.zeros((len(tt), 2))
    for i, t in enumerate(tt):
        if t == 0:
            continue                           # posición inicial (0, 0)
        s = np.linspace(0, t, n + 1)
        vs = sol_b.sol(s)                      # velocidad en esos s
        h_ = s[1] - s[0]
        pos[i, 0] = simpson_compuesta(vs[0], h_)
        pos[i, 1] = simpson_compuesta(vs[1], h_)
    return pos

tt = np.linspace(0, 3, 61)
pos = posicion(tt)
xc = integ.cumulative_simpson(sol_b.y[0], x=ts_b, initial=0)
yc = integ.cumulative_simpson(sol_b.y[1], x=ts_b, initial=0)
plt.figure(figsize=(7, 4))
plt.plot(pos[:, 0], pos[:, 1], "o", ms=3, label="posicion(tt)")
plt.plot(xc, yc, "-", label="cumulative_simpson")
plt.plot(sol_a.y[2], sol_a.y[3], "--", label="sistema ampliado")
plt.xlabel("$x$ (m)"); plt.ylabel("$y$ (m)"); plt.legend(); plt.grid(True)
plt.show()
print("máx. dif. con el sistema ampliado:",
      np.max(abs(pos[:, 0] - np.interp(tt, sol_a.t, sol_a.y[2]))))


# ---
# ## 2.9 Qué devuelve `solve_ivp`, orden $n$ y errores típicos
# 
# (Material añadido de la chuleta de un compañero.) `solve_ivp` devuelve **el estado**: para una EDO de orden $n$, la función y sus derivadas **hasta el orden $n-1$**. La derivada de orden $n$ solo se usa dentro de `f`.
# 
# | Orden | Estado (`sol.y[i]`) | Solo en `f` |
# |---|---|---|
# | 1 (dron: $v' = \dots$) | $v$ | $v'$ |
# | 2 (flotador) | $y,\ y'$ | $y''$ |
# | 3 (Blasius) | $f,\ f',\ f''$ | $f'''$ |
# | 4 (viga) | $y,\ y',\ y'',\ y'''$ | $y''''$ |
# 
# - `sol.y[i]` es la variable $i$ **en el mismo orden** en que se desempaqueta en `f`. Si la piden la derivada más alta, **evalúa la EDO** con la solución (p. ej. `ypp = g * (1 - a * y**3)`).
# - Todas las condiciones iniciales **en el mismo $t_0$** (no se mezclan valores en $t = 0$ y en $t = 1$: eso sería un problema de contorno).
# - `t_span` son **solo 2 valores** `[t0, tf]`; si le pasas un `linspace` da *too many values to unpack* (el `linspace` va en `t_eval`).
# - Orden de argumentos de `f`: **primero `t`, después el estado**, aunque la EDO sea autónoma.

# In[32]:


# --- EDO de orden 3: y''' = -y', y(0) = 0, y'(0) = 1, y''(0) = 0 (y = sin t)
def f3(t, u):
    y, yp, ypp = u                    # estado: n = 3 componentes
    return [yp, ypp, -yp]             # [y', y'', y''']
s3 = integ.solve_ivp(f3, [0, 6], [0, 1, 0], t_eval=np.linspace(0, 6, 61),
                     rtol=1e-9, atol=1e-11)
print("forma de sol.y:", s3.y.shape, "(3 variables x 61 instantes)")
print("error máx. frente a sin(t):", np.max(abs(s3.y[0] - np.sin(s3.t))))


# ---
# ## 2.10 Ejercicio resuelto entero: AE06 Ej. 4 (paracaidista con $\dot y^2$) y eventos
# 
# **Enunciado.** $\ddot y = g - \dfrac{C_D}{m}\dot y^2$, con $y$ medida **hacia abajo** desde el inicio de la caída, $g = 9.80665$, $C_D = 0.2028$ kg/m, $m = 80$ kg. Se pide: (1) sistema de primer orden y equilibrios; (2) $y(t)$ y $\dot y(t)$ hasta $t = 300$ s, **una figura por magnitud**; (3) si salta desde 5000 m, ¿cuánto tarda en llegar al suelo y a qué velocidad?
# 
# **Paso 1: primer orden.** El cuadrado **no es problema**: se da nombre a cada derivada y el término no lineal se queda tal cual.
# $u_1 = y,\; u_2 = \dot y \;\Rightarrow\; \dot u_1 = u_2,\quad \dot u_2 = g - \dfrac{C_D}{m}\,u_2^2$. En código: `return [u2, g - Cd/m*u2**2]`.
# 
# **Equilibrios.** Ambas derivadas a cero: $u_2 = 0$ y $g - \frac{C_D}{m}u_2^2 = 0$ **no son compatibles**, y $u_1$ no aparece en la ecuación, así que no hay equilibrio de posición. Lo que sí se estabiliza es la **velocidad terminal** $\dot u_2 = 0$: $u_2 = \sqrt{g\,m/C_D} \approx 62.2$ m/s. Significado físico: el peso iguala al rozamiento y deja de acelerar.
# 
# **Paso 2: resolver.** Condiciones iniciales $y(0) = 0$ (se mide desde el inicio) y $\dot y(0) = 0$; **`tf = 300`** (cinco minutos). Las dos figuras **separadas**: juntas, la velocidad (~62) queda aplastada contra la distancia (miles de metros).
# 
# **Paso 3: evento «llega al suelo».**
# 1. Función del evento con la forma de `f`, que **se anula** al llegar: `def suelo(t, u): return u[0] - 5000`.
# 2. `suelo.terminal = True` (parar al llegar) y `suelo.direction = 1` (solo cuando pasa de negativo a positivo).
# 3. `solve_ivp(f, [0, 300], [0, 0], events=suelo)` con un `tf` grande: como es terminal, se detiene sola.
# 4. Resultado: `sol.t_events[0][0]` es el **instante** y `sol.y_events[0][0]` el **estado** ($[y, \dot y]$) en ese instante.

# In[33]:


# --- Paso 1 y 2: paracaidista, y(t) y velocidad hasta t = 300 s
g_s, Cd_s, m_s = 9.80665, 0.2028, 80

def f_sk(t, u):
    u1, u2 = u                                # posición (abajo) y velocidad
    return [u2, g_s - Cd_s / m_s * u2**2]     # [y', y'']

v_term = np.sqrt(g_s * m_s / Cd_s)            # velocidad terminal
ts_s = np.linspace(0, 300, 600)
sol_s = integ.solve_ivp(f_sk, [0, 300], [0, 0], t_eval=ts_s,
                        rtol=1e-8, atol=1e-10)
print("velocidad terminal:", v_term)
print("t = 300 s: y =", sol_s.y[0, -1], " v =", sol_s.y[1, -1])

plt.figure()                                  # figura 1: distancia
plt.plot(sol_s.t, sol_s.y[0], label="$y(t)$")
plt.xlabel("$t$ (s)"); plt.ylabel("distancia (m)")
plt.legend(); plt.grid(True); plt.show()

plt.figure()                                  # figura 2: velocidad
plt.plot(sol_s.t, sol_s.y[1], label="$\\dot y(t)$")
plt.axhline(v_term, color="k", ls="--", label="velocidad terminal")
plt.xlabel("$t$ (s)"); plt.ylabel("velocidad (m/s)")
plt.legend(); plt.grid(True); plt.show()


# In[34]:


# --- Paso 3: salta desde 5000 m: tiempo y velocidad al llegar al suelo
def suelo(t, u):
    return u[0] - 5000                        # se anula al llegar al suelo
suelo.terminal = True                         # parar la integración
suelo.direction = 1                           # de negativo a positivo

sol_e = integ.solve_ivp(f_sk, [0, 300], [0, 0], events=suelo,
                        rtol=1e-10, atol=1e-12)
t_suelo = sol_e.t_events[0][0]                # instante del evento
estado = sol_e.y_events[0][0]                 # [y, y'] en ese instante
print("tiempo en llegar al suelo:", t_suelo, "s")
print("posición:", estado[0], "m   velocidad:", estado[1], "m/s")
print("fracción de la velocidad terminal:", estado[1] / v_term)


# ---
# ## 2.11 Ejercicio resuelto: depósito que se vacía y «¿qué valor del parámetro hace que…?»
# 
# **Enunciado.** $\dfrac{dh}{dt} = -c\sqrt{h}$, $h(0) = 2$ m, $c = 0.05$. (1) Dibujar $h(t)$. (2) ¿Cuánto tarda en bajar hasta $h = 0.4$? (3) ¿Qué $c$ hace que ese descenso dure **exactamente 60 s**? (4) Comprobar y comentar qué pasa cerca de $h = 0$.
# 
# **Apartados 1 y 2:** una sola componente (`y0 = [2]`, `return [-c*h**0.5]`). El apartado 2 es un **evento**: `h - 0.4` se anula al llegar, con `terminal = True` y `direction = -1` (la altura **baja**). Cuidado: `tf` menor que el tiempo de vaciado ($2\sqrt{h_0}/c = 56.6$ s), porque $\sqrt{h}$ no existe para $h<0$.
# 
# **Apartado 3: se busca un parámetro, no se resuelve otra EDO.**
# 1. Se define una función `g(c)` que **resuelve la EDO con ese $c$** y devuelve «tiempo que tarda $-$ 60».
# 2. Se dibuja `g(c)` para varios $c$ y se miran los **cambios de signo**.
# 3. Se aplica `bisect(g, a, b)` en un intervalo con cambio de signo.
# Es el mismo esquema que «$f(\theta) - R = 0$» de las raíces; solo que `g` contiene una resolución de EDO en vez de una fórmula. **Ojo:** si $c$ es pequeño el depósito no llega a 0.4 en el `tf` elegido: pon un `tf` grande y marca `terminal = True`.

# In[35]:


# --- Depósito: dh/dt = -c sqrt(h), h(0) = 2. ¿Cuánto tarda en llegar a 0.4?
def tiempo_llegada(c, h0=2.0, h_obj=0.4, tf=500):
    f_d = lambda t, y: [-c * np.sqrt(max(y[0], 0.0))]
    def ev(t, Y):
        return Y[0] - h_obj                    # se anula al llegar
    ev.terminal = True
    ev.direction = -1                          # la altura baja
    s_d = integ.solve_ivp(f_d, [0, tf], [h0], events=ev,
                          rtol=1e-10, atol=1e-12)
    return s_d.t_events[0][0]

print("c = 0.05: tarda", tiempo_llegada(0.05), "s  (exacta:",
      2 * (np.sqrt(2) - np.sqrt(0.4)) / 0.05, ")")

# --- Apartado 3: g(c) = tiempo(c) - 60; dibujar y buscar el cambio de signo
g_c = lambda c: tiempo_llegada(c) - 60
cs = np.linspace(0.01, 0.1, 30)
plt.plot(cs, [g_c(c) for c in cs]); plt.axhline(0, color="k")
plt.xlabel("c"); plt.ylabel("tiempo(c) - 60"); plt.grid(True); plt.show()

c_star = bisect(g_c, 0.01, 0.1)         # signo distinto en los extremos
print("c =", c_star, " tiempo con ese c =", tiempo_llegada(c_star))
print("exacto:", 2 * (np.sqrt(2) - np.sqrt(0.4)) / 60)


# ---
# # 3. PROBLEMAS DE CONTORNO (BVP) · `solve_bvp`
# 
# ## 3.1 Receta paso a paso
# 
# 1. **Pasar a sistema de primer orden.** Una EDO de orden 2 da 2 variables: $y_1 = y,\ y_2 = y'$. El número de condiciones de contorno tiene que ser igual al número de ecuaciones.
# 2. **Programar `fun(x, Y)`**: devuelve las derivadas. Debe funcionar **vectorizada**: `Y` es un array de forma `(n, m)` (n ecuaciones, m puntos de la malla). Usa operaciones de NumPy, no `if` ni `math`.
#    - Si una derivada es constante (p. ej. 0), escribe `np.zeros_like(x)`, no `0`.
# 3. **Programar `bc(ya, yb)`**: devuelve los **residuos**, es decir, cada condición escrita como «algo = 0».
#    - `ya[0]` = $y(a)$, `ya[1]` = $y'(a)$, `yb[0]` = $y(b)$, `yb[1]` = $y'(b)$.
#    - Dirichlet $y(a) = \alpha$ → `ya[0] - alpha`. Neumann $y'(b) = \beta$ → `yb[1] - beta`. Robin $y'(b) + c\,y(b) = 0$ → `yb[1] + c*yb[0]`.
# 4. **Malla y aproximación inicial**: `xs = np.linspace(a, b, N)`, `Y0 = np.zeros((n, N))`. Si el problema es no lineal, conviene una aproximación inicial que cumpla las condiciones.
# 5. **Resolver**: `sol = integ.solve_bvp(fun, bc, xs, Y0, tol=1e-6)`. Comprueba `sol.status == 0` y `sol.message`.
# 6. **Evaluar en una malla fina** con `sol.sol(xx)[0]` (la solución es un spline continuo). No uses solo `sol.x`, que puede tener pocos puntos.
# 7. **Comparar con la analítica** si la dan: error $= \max |T - T_{num}|$ en la malla que pidan.

# ## 3.2 Teoría para justificar
# 
# - **IVP vs BVP**: en un IVP todas las condiciones están en el mismo punto ($t_0$). En un BVP están repartidas entre los **dos extremos** $a$ y $b$. Un BVP puede tener una, ninguna o infinitas soluciones.
# - **Cómo lo resuelve `solve_bvp`**: método de **colocación** (polinomios cúbicos a trozos, Lobatto IIIA de 4.º orden). Plantea un sistema algebraico no lineal para los valores en la malla, lo resuelve con Newton y **refina la malla** donde el residuo es grande hasta cumplir `tol`.
# - **Método del disparo (shooting)**, la alternativa: se convierte el BVP en un IVP adivinando la pendiente inicial $s = y'(a)$, se integra con `solve_ivp` y se busca con raíces (`brentq`) el $s$ que cumple la condición en $b$.
# - **Tipos de condiciones**: Dirichlet (valor), Neumann (derivada; *aislado* ⇒ $T' = 0$, no hay flujo de calor), Robin (combinación).

# ## 3.3 Plantilla de código

# In[36]:


# ---------- PLANTILLA BVP ----------
# Ejemplo: y'' = -y + x,   y(0) = 0,   y'(1) = 0
def fun(x, Y):
    y, yp = Y                       # y1 = y, y2 = y'
    return np.vstack([yp,           # y1' = y2
                      -y + x])      # y2' = y''

def bc(ya, yb):
    return np.array([ya[0] - 0,     # y(0)  = 0
                     yb[1] - 0])    # y'(1) = 0

a, b, N = 0, 1, 50
xs = np.linspace(a, b, N)
Y0 = np.zeros((2, N))               # aproximación inicial
sol = integ.solve_bvp(fun, bc, xs, Y0, tol=1e-8)
print(sol.status, sol.message)       # status 0 = ha convergido

xx = np.linspace(a, b, 200)
plt.plot(xx, sol.sol(xx)[0], label="$y(x)$")
plt.xlabel("$x$"); plt.legend(); plt.grid(True); plt.show()


# In[37]:


# Método del disparo (por si lo piden): misma EDO, buscar s = y'(0)
def disparo(s):
    edo = lambda x, Y: [Y[1], -Y[0] + x]
    r = integ.solve_ivp(edo, [a, b], [0, s], rtol=1e-10, atol=1e-12)
    return r.y[1, -1] - 0            # residuo de la condición y'(1) = 0

s_star = brentq(disparo, -10, 10)
# solución exacta: y = x - sin(x)/cos(1)  ->  y'(0) = 1 - 1/cos(1)
print("y'(0) por disparo  =", s_star)
print("y'(0) por solve_bvp =", sol.sol(0)[1])
print("y'(0) exacta        =", 1 - 1 / np.cos(1))


# ## 3.4 Ejemplo resuelto: Ejercicio 2.3 (aleta térmica)
# 
# $\theta'' - m^2\theta = 0$, con $\theta(0) = T_b - T_\infty$ y $\theta'(L) = 0$, donde $m^2 = hP/(kA)$.
# 
# **Sistema de primer orden:** $y_1 = \theta,\ y_2 = \theta'$ ⇒
# $$y_1' = y_2, \qquad y_2' = m^2 y_1, \qquad y_1(0) = T_b - T_\infty, \qquad y_2(L) = 0.$$

# In[38]:


L, Tinf, Tb = 0.2, 300.0, 400.0
# k, A, P con otros nombres para no pisar variables del dron
kc, Af, P = 200.0, 1.0e-4, 0.02

def resolver_aleta(hc, N=50):
    # Resuelve el BVP de la aleta para la convección hc.
    # Devuelve (sol, mf)
    mf = np.sqrt(hc * P / (kc * Af))

    def fun(x, Y):
        th, thp = Y
        return np.vstack([thp, mf**2 * th])

    def bc(ya, yb):
        return np.array([ya[0] - (Tb - Tinf),   # theta(0) = Tb - Tinf
                         yb[1]])                # theta'(L) = 0 (aislada)

    xs = np.linspace(0, L, N)
    Y0 = np.zeros((2, N))
    # aproximación inicial que cumple la condición en x = 0
    Y0[0] = Tb - Tinf
    sol = integ.solve_bvp(fun, bc, xs, Y0, tol=1e-8)
    return sol, mf

def T_analitica(x, mf):
    return Tinf + (Tb - Tinf) * np.cosh(mf * (L - x)) / np.cosh(mf * L)

sol, mf = resolver_aleta(30)
print("m =", mf, "1/m;", sol.message)

xx = np.linspace(0, L, 200)                      # 200 puntos equiespaciados
T_num = Tinf + sol.sol(xx)[0]          # deshacer el cambio: T = theta + Tinf
T_an = T_analitica(xx, mf)

plt.figure(figsize=(8, 4.5))
plt.plot(xx, T_an, "k-", lw=3, alpha=0.4, label="analítica")
plt.plot(xx, T_num, "r--", label="solve_bvp")
plt.xlabel("$x$ (m)"); plt.ylabel("$T$ (K)")
plt.title("Aleta, h = 30 W/(m²K)")
plt.legend(); plt.grid(True); plt.show()

print("Error máximo |T - T_num| =", np.max(np.abs(T_an - T_num)), "K")
print("Temperatura en la punta T(L) =", T_num[-1], "K")


# In[39]:


plt.figure(figsize=(8, 4.5))
for hc in [10, 30, 80]:
    s, mf_h = resolver_aleta(hc)
    plt.plot(xx, Tinf + s.sol(xx)[0], label=f"h = {hc} W/(m²K)")
plt.axhline(Tinf, color="k", ls=":", label="$T_\\infty$")
plt.xlabel("$x$ (m)"); plt.ylabel("$T$ (K)")
plt.legend(); plt.grid(True); plt.show()


# **Respuesta modelo:** al **aumentar $h$** aumenta $m$ y la aleta pierde calor por convección más deprisa, así que la temperatura **cae más rápido** a lo largo de la aleta y la punta queda más fría (más cerca de $T_\infty$). En todos los casos $T'(L) = 0$ (tangente horizontal en la punta aislada). El error frente a la solución analítica es muy pequeño, controlado por `tol`.

# ---
# ## 3.5 EDOs de orden 3 y 4, condiciones mixtas y no lineales
# 
# - **Orden $n$** ⇒ $n$ componentes `Y = [y, y', ..., y^(n-1)]` y $n$ condiciones en `bc`. En `fun` las $n-1$ primeras derivadas son simplemente la componente siguiente, y la **última** es la derivada de orden $n$ **despejada** de la ecuación.
# - En `bc` los índices son: `ya[0]` = $y(a)$, `ya[1]` = $y'(a)$, `ya[2]` = $y''(a)$, `ya[3]` = $y'''(a)$ (igual con `yb` en $b$). Se pueden mezclar extremos: por ejemplo $y(a)$, $y''(a)$ y $y(b)$ para orden 3.
# - Una **derivada constante** se escribe `np.zeros_like(x)` (o `c*np.ones_like(x)`), no `0`, porque `fun` es vectorizada.
# - Si la ecuación no está despejada (por ejemplo $\mu(u'' + u'/r) = -G$), **despeja primero** $u'' = -G/\mu - u'/r$.
# - **No lineal**: `solve_bvp` admite EDOs no lineales sin cambios (`np.sqrt`, potencias…). Si no converge, prueba otra aproximación inicial (por ejemplo `Y0[0] = ` una recta que cumpla las condiciones).
# - **Coeficiente pequeño** ($\varepsilon \to 0$): aparecen **capas límite** (la solución cambia muy rápido en un trozo). Sube el número de puntos de la malla inicial `N` y el `max_nodes`, y comprueba siempre `sol.status == 0`.
# - Si `fun` tiene **parámetros**, defínela dentro de una función que los reciba (como `resolver_aleta` en 3.4) y haz un bucle sobre ellos.

# In[40]:


# --- Orden 4: y'''' = 24, y(0) = y'(0) = 0, y(1) = 0, y''(1) = 0
#     exacta: y = x^4 - 2.5 x^3 + 1.5 x^2
def fun4(x, Y):
    y, y1, y2, y3 = Y                          # y, y', y'', y'''
    return np.vstack([y1, y2, y3, 24 * np.ones_like(x)])    # y'''' despejada

def bc4(ya, yb):
    return np.array([ya[0], ya[1], yb[0], yb[2]])           # 4 condiciones

xs4 = np.linspace(0, 1, 20)
sol4 = integ.solve_bvp(fun4, bc4, xs4, np.zeros((4, xs4.size)), tol=1e-8)
xx4 = np.linspace(0, 1, 200)
ex4 = xx4**4 - 2.5 * xx4**3 + 1.5 * xx4**2
err4 = np.max(np.abs(sol4.sol(xx4)[0] - ex4))
print("orden 4  :", sol4.status, " error max =", err4)

# --- Orden 3 mixto: y''' = 6, y(0) = 0, y''(0) = 0, y(1) = 2
#     exacta: y = x^3 + x
fun3 = lambda x, Y: np.vstack([Y[1], Y[2], 6 * np.ones_like(x)])
bc3 = lambda ya, yb: np.array([ya[0], ya[2], yb[0] - 2])
xs_m = np.linspace(0, 1, 20)           # malla inicial (hasta x = 1)
sol3 = integ.solve_bvp(fun3, bc3, xs_m, np.zeros((3, xs_m.size)), tol=1e-8)
ex3 = xx4**3 + xx4
print("orden 3  :", sol3.status, " error max =",
      np.max(np.abs(sol3.sol(xx4)[0] - ex3)))

# --- No lineal: y'' = sqrt(1 + y'^2), y(0) = 1, y(1) = cosh(1)
#     exacta: cosh(x)
fun_nl = lambda x, Y: np.vstack([Y[1], np.sqrt(1 + Y[1]**2)])
bc_nl = lambda ya, yb: np.array([ya[0] - 1, yb[0] - np.cosh(1)])
sol_nl = integ.solve_bvp(fun_nl, bc_nl, xs_m, np.zeros((2, xs_m.size)),
                         tol=1e-8)
err_nl = np.max(np.abs(sol_nl.sol(xx4)[0] - np.cosh(xx4)))
print("no lineal:", sol_nl.status, " error max =", err_nl)

plt.plot(xx4, sol4.sol(xx4)[0], label="orden 4")
plt.plot(xx4, sol3.sol(xx4)[0], label="orden 3")
plt.plot(xx4, sol_nl.sol(xx4)[0], label="no lineal")
plt.xlabel("$x$"); plt.legend(); plt.grid(True); plt.show()


# ---
# ## 3.6 Qué hacer con la solución una vez resuelto el BVP
# 
# `sol.sol(x)` es un spline que se evalúa **en cualquier punto**: `x_plot = np.linspace(a, b, 200)` y `y_plot = sol.sol(x_plot)[0]` (componente 0 = $y$; componente 1 = $y'$).
# - **Comparar con la solución analítica**: `np.max(np.abs(y_exacta(x_plot) - y_plot))`.
# - **Comparar dos BVPs** (lineal frente a no lineal, dos mallas…): evalúa **los dos en el mismo `x_plot`** y resta.
# - **Máximo** del desplazamiento o de la velocidad: `np.max(np.abs(y_plot))` (y `x_plot[np.argmax(...)]` para dónde ocurre).
# - **Cambio de variable al final** (por ejemplo $v(x) = \frac{w_0 L^4}{EI}\,y(x/L)$): multiplica `y_plot` por la constante y evalúa en `x/L`.
# - **Varios valores de un parámetro**: mete la resolución dentro de un `for` y dibuja cada curva en la **misma** figura (como en 3.4).

# ---
# ## 3.7 BVP con parámetro: condiciones de contorno explicadas y varios valores (AE07 Ej. 1)
# 
# **Cómo se escriben las condiciones de contorno (`bc`).** `ya` es el estado en $x = a$ y `yb` el estado en $x = b$. Cada condición se pasa a la forma «**algo $= 0$**» y se devuelve un residuo por condición, **tantos como componentes** del estado.
# 
# | Condición del enunciado | Residuo en `bc` | Nombre |
# |---|---|---|
# | $y(a) = 0$ | `ya[0]` | Dirichlet |
# | $y(b) = 2$ | `yb[0] - 2` | Dirichlet |
# | $y'(a) = 0$ | `ya[1]` | Neumann (aleta aislada) |
# | $y''(a) = 0$ | `ya[2]` | apoyo simple (viga) |
# | $y'''(b) = 0$ | `yb[3]` | extremo libre (viga) |
# | $y'(b) = -h\,(y(b) - T_\infty)$ | `yb[1] + h * (yb[0] - Tinf)` | mixta (convección) |
# | $y(a) = y(b)$ | `ya[0] - yb[0]` | periódica |
# 
# Índices: `[0]` $= y$, `[1]` $= y'$, `[2]` $= y''$, `[3]` $= y'''$ (en ese orden en que desempaquetas en `fun`).
# 
# **Pasos para la viga biapoyada $y^{(iv)} - \gamma y'' = 1$**, con $y(0) = y''(0) = y(1) = y''(1) = 0$:
# 1. Orden 4 ⇒ 4 componentes `Y = [y, y', y'', y''']`.
# 2. Despejar la derivada más alta: $y^{(iv)} = 1 + \gamma y''$ (en código, `1 + gamma * y2`).
# 3. 4 condiciones: $y(0)$, $y''(0)$, $y(1)$, $y''(1)$ ⇒ `[ya[0], ya[2], yb[0], yb[2]]`.
# 
# **Varios valores del parámetro**: se mete `gamma` como argumento de una función `resolver(gamma)` que define dentro `fun` y `bc` (así leen ese `gamma`) y devuelve la solución. Se llama dentro de un bucle `for` y **el `plt.show()` va fuera del bucle** para que salgan todas las curvas en la misma gráfica. Así no hay que copiar el código, y no se mezclan soluciones por error (por ejemplo usar la `sol` de otro caso).
# 
# **Máximo del desplazamiento** con un factor: si $v(x) = K\,y(x/L)$, `K * np.max(np.abs(sol.sol(xx)[0]))`. Cuidado: un factor tipo $w_0L^4/EI$ puede escribirse con los datos que den: $\dfrac{w_0L^4}{EI} = \dfrac{w_0L^2}{N}\cdot\dfrac{NL^2}{EI} = \dfrac{w_0L^2}{N}\,\gamma$.

# In[41]:


# --- Viga biapoyada con tracción/compresión: y'''' - gamma y'' = 1
#     y(0) = y''(0) = 0,  y(1) = y''(1) = 0   (varios valores de gamma)
def resolver_viga(gamma):
    def fun(x, Y):
        y, y1, y2, y3 = Y                    # y, y', y'', y'''
        return np.vstack([y1, y2, y3, 1 + gamma * y2])   # y'''' despejada

    def bc(ya, yb):
        return np.array([ya[0],              # y(0)   = 0
                         ya[2],              # y''(0) = 0
                         yb[0],              # y(1)   = 0
                         yb[2]])             # y''(1) = 0

    xs = np.linspace(0, 1, 20)               # malla inicial
    return integ.solve_bvp(fun, bc, xs, np.zeros((4, xs.size)), tol=1e-8)

xx_v = np.linspace(0, 1, 200)
casos = {"tracción": 1.65929, "sin fuerza": 0.0, "compresión": -1.65929}
for nombre, gam in casos.items():
    sol_v = resolver_viga(gam)
    y_v = sol_v.sol(xx_v)[0]
    print(f"{nombre:10s} gamma = {gam:8.5f}  status = {sol_v.status}"
          f"  y(0.5) = {sol_v.sol(0.5)[0]:.5f}"
          f"  max|y| = {np.max(abs(y_v)):.5f}")
    plt.plot(xx_v, y_v, label=f"{nombre} ($\\gamma$ = {gam})")
plt.xlabel("$x/L$"); plt.ylabel("$y$"); plt.legend(); plt.grid(True)
plt.show()                          # fuera del bucle: una sola figura
# sin fuerza axial (gamma = 0) la exacta es y = x (1 - 2 x^2 + x^3) / 24
print("comprobación gamma = 0:", 5 / 384, "= y(0.5) exacto")


# ### Caso: desplazamiento máximo real $\max|v|$ para varios valores de $\gamma$
# 
# Enunciado típico: «supón $w_0L^2/N = 1.5$; calcula $\max_{0 \le x \le L}|v(x)|$ en los dos casos». **$v$ no es un dato, es lo que se pide**; $y$ sale del BVP y $v$ se obtiene escalando:
# 
# $$v(x) = \frac{w_0L^4}{EI}\,y\!\left(\frac{x}{L}\right), \qquad \frac{w_0L^4}{EI} = \frac{w_0L^2}{N}\cdot\frac{NL^2}{EI} = \underbrace{1.5}_{\text{dato}}\cdot\gamma$$
# 
# Por tanto $\max|v| = |1.5\,\gamma|\cdot\max|y|$. Qué hace cada línea del código:
# 
# 1. `resolver_viga(gam)` resuelve el BVP de **este** caso y devuelve el objeto solución (no un array).
# 2. `sol.sol(xx_v)[0]` evalúa la solución en la malla fina `xx_v`; el `[0]` se queda con la fila de $y$ (las demás son las derivadas).
# 3. `np.max(np.abs(y))` es el máximo de $|y|$ (valor absoluto, porque en compresión puede salir negativo).
# 4. `abs(1.5 * gam)` es el factor $w_0L^4/EI$ en valor absoluto, que **cambia con cada $\gamma$**.
# 5. Todo va **dentro del bucle** (lo que depende del caso se recalcula en cada vuelta) y el `print` también va dentro (si no, solo verías el último caso).

# In[42]:


# --- max|v| para cada gamma, con w0 L^2 / N = 1.5
razon = 1.5                                   # dato: w0 L^2 / N
for nombre, gam in {"tracción": 1.65929, "compresión": -1.65929}.items():
    sol_v = resolver_viga(gam)                # 1) resolver este caso
    y_v = sol_v.sol(xx_v)[0]                  # 2) y(x/L) en la malla fina
    y_max = np.max(np.abs(y_v))               # 3) máximo de |y|
    factor = abs(razon * gam)                 # 4) w0 L^4/(EI) = 1.5*gamma
    v_max = factor * y_max                    #    max|v| = factor * max|y|
    print(f"{nombre:10s} max|y| = {y_max:.5f}  factor = {factor:.4f}"
          f"  max|v| = {v_max:.4f}")          # 5) mostrar cada caso


# ---
# # 4. ANÁLISIS ESPECTRAL · PSD (periodograma y Welch)
# 
# ## 4.1 Receta paso a paso
# 
# 1. **Datos a arrays**: `u = np.array(us)`, `t = np.array(ts)`.
# 2. **Parámetros del muestreo** (escríbelos siempre):
#    - paso $\Delta t$ = `t[1]-t[0]`; frecuencia de muestreo $f_s = 1/\Delta t$
#    - número de muestras $N$; duración $T = N\Delta t$
#    - **resolución en frecuencia** $\Delta f = 1/T = f_s/N$; **frecuencia de Nyquist** $f_N = f_s/2$ (la máxima que se puede ver).
# 3. **Periodograma**: `f, P = sig.periodogram(u, fs=fs)`.
# 4. **Welch**: `f, P = sig.welch(u, fs=fs, nperseg=Nseg)`. Elige `nperseg` < N (p. ej. N/2 o N/4); si no, coincide prácticamente con el periodograma.
# 5. **Dibujar** ambas en la misma figura (eje y en lineal o `semilogy`), con las unidades: $f$ en Hz y PSD en (unidades de $u$)²/Hz.
# 6. **Pico dominante**: `f[np.argmax(P)]`; su periodo es `1/f_pico`.
# 7. **Comprobación (Parseval)**: $\int \text{PSD}\,df \approx$ varianza de $u$.

# ## 4.2 Teoría para justificar
# 
# - **PSD (densidad espectral de potencia)**: dice cómo se reparte la **varianza (energía) de la señal entre las frecuencias**. El área bajo la PSD es la varianza: $\int_0^{f_N} S(f)\,df = \sigma^2$ (**Parseval**).
# - **Periodograma**: $|{\rm FFT}|^2$ normalizado de **toda** la señal. Tiene la máxima resolución ($\Delta f = 1/T$), pero es un estimador **con mucha varianza** (ruidoso): la varianza no baja aunque haya más datos.
# - **Welch**: parte la señal en **segmentos solapados** (por defecto 50 %) de longitud `nperseg`, aplica una **ventana** (Hann por defecto), calcula el periodograma de cada uno y **los promedia**. El resultado es **menos ruidoso** (menor varianza) a cambio de **peor resolución** ($\Delta f = f_s/\text{nperseg}$). Es el compromiso varianza ↔ resolución.
# - **Por qué hay ventana**: reduce la **fuga espectral** (*leakage*) que produce cortar la señal de forma brusca.
# - **detrend**: por defecto se resta la media (`detrend="constant"`), para que el valor medio no aparezca como un pico en $f = 0$.
# - **FFT**: `fft.rfft(u)` da los coeficientes y `fft.rfftfreq(N, d=dt)` las frecuencias. La amplitud de un coseno de frecuencia $f_k$ es ≈ `2*abs(U[k])/N`.
# - **Aliasing**: las frecuencias mayores que $f_N$ se «doblan» y aparecen como frecuencias más bajas.

# ## 4.3 Plantilla de código + Ejemplo resuelto: Ejercicio 2.4
# 
# Señal `us` del ejercicio 1.1, muestreada cada 0.1 s (50 muestras).

# In[43]:


us = np.array([
    1.35357637, 0.18349103, 2.04126298, 0.4290545, -0.33070472,
    0.35635521, -0.13967899, -1.59146344, -1.21810655, -2.79754319,
    0.0535098, 0.35507903, 0.76537591, -1.09079567, 0.43221508,
    0.81060577, 1.12572691, 0.97116953, 1.6294112, -0.66970149,
    0.15703225, -0.40782121, -0.04294913, -0.07612532, 0.20578349,
    -1.35197896, -0.57005724, -2.32950318, -0.80087483, 0.58449006,
    0.01063682, 1.03744854, 1.89975474, 2.01433252, 1.76331744,
    0.71744831, 0.4824152, -0.29247892, 0.20611059, 1.11044728,
    -0.7518673, -1.2464713, -0.72724412, -2.19477575, -0.30463353,
    -0.98188458, -0.18675192, 0.20173206, 1.05776499, 0.94428161])
ts = np.arange(50) * 0.1

# 1) Parámetros del muestreo
dt = ts[1] - ts[0]
fs = 1 / dt
N = len(us)
T = N * dt
print(f"dt = {dt} s, fs = {fs} Hz, N = {N}, T = {T} s")
print(f"df = 1/T = {1/T} Hz, Nyquist = {fs/2} Hz")

# 2) Periodograma y Welch
# por defecto: detrend='constant', scaling='density'
f_p, P_p = sig.periodogram(us, fs=fs)
# 25 muestras por segmento, 50 % de solape, ventana Hann
f_w, P_w = sig.welch(us, fs=fs, nperseg=N // 2)

plt.figure(figsize=(9, 4.5))
plt.plot(f_p, P_p, "o-", label="Periodograma")
plt.plot(f_w, P_w, "s-", label=f"Welch (nperseg = {N//2})")
plt.xlabel("$f$ (Hz)"); plt.ylabel("PSD (u²/Hz)")
plt.title("PSD de la señal u(t)"); plt.legend(); plt.grid(True); plt.show()

# 3) Pico dominante
fpico = f_p[np.argmax(P_p)]
print(f"Pico del periodograma: f = {fpico:.2f} Hz")
print(f"Periodo = {1/fpico:.2f} s")
print(f"Pico de Welch:         f = {f_w[np.argmax(P_w)]:.2f} Hz")

# 4) Comprobación de Parseval: área bajo la PSD ≈ varianza
print("Área periodograma =", np.sum(P_p) * (f_p[1] - f_p[0]))
print("Varianza          =", np.var(us))
print("Área Welch        =", np.sum(P_w) * (f_w[1] - f_w[0]))


# In[44]:


# Lo mismo con la FFT directamente (por si lo piden)
U = fft.rfft(us - us.mean())
freqs = fft.rfftfreq(N, d=dt)
plt.figure(figsize=(9, 3.5))
plt.stem(freqs, 2 * np.abs(U) / N)
plt.xlabel("$f$ (Hz)"); plt.ylabel("amplitud")
plt.title("Espectro de amplitudes (FFT)")
plt.grid(True); plt.show()


# **Respuesta modelo:** con $f_s = 10$ Hz y $T = 5$ s, la resolución es $\Delta f = 0.2$ Hz y se ven frecuencias hasta $f_N = 5$ Hz. El periodograma tiene un **pico claro en torno a 0.6 Hz** (periodo ≈ 1.7 s); el resto es ruido de banda ancha. La de Welch es más suave (menos varianza) pero tiene menos puntos en frecuencia ($\Delta f = f_s/\text{nperseg} = 0.4$ Hz: solo 0, 0.4, 0.8… Hz), así que el pico sale más ancho y cae en 0.4 Hz, el punto de su malla más cercano. Su área (≈1.31) se parece menos a la varianza (≈1.19) porque con tan pocas muestras (50) la ventana y los segmentos introducen error. En ambas el área bajo la PSD es parecida a la varianza de la señal (Parseval). Esto concuerda con el ajuste $a\cos(2\pi b t/L) + c$ de la sección 1, con $b \approx 3$, es decir, $f = b/L \approx 0.6$ Hz.

# ---
# ## 4.4 Magnitudes del muestreo y FFT: bins, media, amplitud y fuga espectral
# 
# Todo ejercicio espectral depende de **$f_s$ y $N$**; el resto sale de ellos:
# 
# | Magnitud | Fórmula | En código |
# |---|---|---|
# | Paso entre muestras | $\Delta t = 1/f_s$ | `dt = 1/fs` |
# | Duración del registro | $T = N/f_s$ | `T = N/fs` |
# | Separación entre bins | $\Delta f = f_s/N$ | `df = fs/N` |
# | Frecuencia de Nyquist | $f_s/2$ | `fs/2` |
# | Nº de bins de `rfft` | $N//2 + 1$ | `len(X)` |
# | Tiempos de muestreo | $t_n = n/f_s$ (sin incluir $T$) | `t = np.arange(N)/fs` |
# 
# Si dan un vector de tiempos equiespaciado `ts`: `fs = 1/(ts[1]-ts[0])` y `N = len(us)`. Si el registro **empieza en $t_0 \ne 0$**: `t = t0 + np.arange(N)/fs`.
# 
# **FFT** (`X = fft.rfft(x)`, `f = fft.rfftfreq(N, d=1/fs)`):
# - **Media** de la señal: `X[0].real / N`.
# - **Amplitud** del armónico $k$ (con $0 < k < N/2$): $2|X_k|/N$.
# - El **bin** de una frecuencia $f_0$ es $k = f_0/\Delta f = f_0 N/f_s$. Si $f_0$ **no cae justo en un bin**, la potencia se **reparte entre bins vecinos** (**fuga espectral**) y el pico baja.

# In[45]:


fs_d, N_d = 100, 100                       # muestras/s y nº de muestras
t_d = np.arange(N_d) / fs_d
x_d = 3 * np.cos(2 * np.pi * 10 * t_d) + 2    # A = 3, 10 Hz, media 2

X_d = fft.rfft(x_d)
f_d = fft.rfftfreq(N_d, d=1 / fs_d)
k = np.argmax(np.abs(X_d[1:])) + 1       # pico (sin la media)
print(f"pico en el bin k = {k}, f = {f_d[k]:g} Hz")
amp = 2 * np.abs(X_d[k]) / N_d
print(f"amplitud = 2|X_k|/N = {amp:.3f}   media = {X_d[0].real / N_d:.3f}")

# Fuga espectral: 10.5 Hz no cae en ningún bin (df = 1 Hz)
x_f = 3 * np.cos(2 * np.pi * 10.5 * t_d)
X_f = fft.rfft(x_f)
amp_f = 2 * np.abs(X_f).max() / N_d
print(f"10.5 Hz: amplitud en el pico = {amp_f:.3f}  (en vez de 3)")

plt.stem(f_d, np.abs(X_d), label="10 Hz (en un bin)")
plt.plot(f_d, np.abs(X_f), "r.-", label="10.5 Hz (fuga)")
plt.xlim(0, 25); plt.xlabel("f (Hz)"); plt.ylabel("|X|")
plt.legend(); plt.grid(True)
plt.show()


# ---
# ## 4.5 Aproximar la transformada de Fourier continua
# 
# Para una señal **no periódica que se apaga dentro del registro**, $\hat f(\xi) = \int f(t)\,e^{-2\pi i \xi t}\,dt \approx \Delta t \cdot X_k$ en $\xi_k = k f_s/N$:
# 
# `F = fft.rfft(x) / fs` y `xi = fft.rfftfreq(N, d=1/fs)`.
# 
# - Si el registro empieza en $t_0$ (por ejemplo $t_0 = -4$), el resultado queda multiplicado por $e^{-2\pi i\,\xi\, t_0}$ (un **cambio de fase**): `np.abs(F)` **no cambia**.
# - Para ver la caída del espectro se usa escala `loglog`; para PSDs, `semilogy`.
# - Para comparar con la transformada exacta, defínela como función de `xi` (si el enunciado la da).

# In[46]:


# Ejemplo: f(t) = e^{-t^2/2}  ->  exacta: sqrt(2 pi) e^{-2 pi^2 xi^2}
t0_c, T_c, N_c = -8.0, 16.0, 256
t_c = t0_c + np.arange(N_c) * T_c / N_c
fs_c = N_c / T_c
x_c = np.exp(-t_c**2 / 2)

F_c = fft.rfft(x_c) / fs_c                         # aproxima f-gorro(xi)
xi = fft.rfftfreq(N_c, d=1 / fs_c)
F_exacta = np.sqrt(2 * np.pi) * np.exp(-2 * np.pi**2 * xi**2)

err_F = np.max(np.abs(np.abs(F_c) - F_exacta))
print("max |F| aproximada - exacta =", err_F)
fase = np.exp(-2j * np.pi * xi * t0_c)    # fase por empezar en t0
err_fase = np.max(np.abs(F_c * np.conj(fase) - F_exacta))
print("max |F*conj(fase) - exacta| =", err_fase)

plt.semilogy(xi, np.abs(F_c), "b.-", label="FFT / fs")
plt.semilogy(xi, F_exacta, "r--", label="exacta")
plt.ylim(1e-12, 10); plt.xlabel(r"$\xi$")
plt.legend(); plt.grid(True); plt.show()


# ---
# ## 4.6 Coeficientes de Fourier de una señal periódica
# 
# Para $f$ periódica de periodo $L$, $\hat f_k = \int_0^L f(x)\,e^{-2\pi i k x/L}\,dx$ y $f(x) = \frac1L\sum_k \hat f_k\,e^{2\pi i k x/L}$.
# 
# - Se toman $N$ muestras en $[0, L)$ con **`endpoint=False`** (si se incluye el extremo $L$ se repite el punto $0$ y se estropea).
# - `c = fft.rfft(valores) / N` da los coeficientes $c_k = \hat f_k / L$ (para $k \ge 0$); entonces $\hat f_k \approx L\,c_k$.
# - **Reconstruir**: `fft.irfft(N * c, n=N)` devuelve las muestras originales.
# - Amplitud del armónico $k$ de un seno o coseno: $2|c_k|$; la media es $c_0$.

# In[47]:


L_p, N_p = 2.0, 64
x_p = np.linspace(0.0, L_p, N_p, endpoint=False)         # sin el extremo L
u_p = (1 + np.cos(2 * np.pi * 3 * x_p / L_p)
       + 0.5 * np.sin(2 * np.pi * 1 * x_p / L_p))

def coef_fourier(u, L):
    c = fft.rfft(u) / len(u)                 # c_k = (1/L) * integral aprox.
    k = np.arange(len(c))
    return k, L * c                          # f-gorro_k = L * c_k

def reconstruir(fhat, L, N):
    c = fhat / L
    return fft.irfft(N * c, n=N)

k_p, fhat = coef_fourier(u_p, L_p)
print("media c0 =", (fhat / L_p)[0].real)
print("2|c_3| =", 2 * abs(fhat[3] / L_p))     # amplitud del coseno: 1
print("2|c_1| =", 2 * abs(fhat[1] / L_p))     # amplitud del seno: 0.5
u_rec = reconstruir(fhat, L_p, N_p)
print("error de reconstrucción =", np.max(np.abs(u_rec - u_p)))


# ---
# ## 4.7 Periodograma a mano, opciones de SciPy y potencia de un tono
# 
# El periodograma **a mano** (una cara, `scaling="density"`): $S_k = \dfrac{|X_k|^2}{f_s N}$, y se **duplican** los bins intermedios (los de $0$ y, si $N$ es par, Nyquist, no se duplican).
# - `sig.periodogram(x, fs=fs, window="boxcar", detrend=False, scaling="density")` da **lo mismo** (sin ventana ni quitar la media).
# - **`detrend`**: `False` deja la media (bin de 0 Hz); `"constant"` (por defecto) resta la media y el bin de 0 Hz sale 0. Con datos reales, úsalo a menos que pidan la media.
# - **`window`**: `"boxcar"` = rectangular (sin ventana); `"hann"` reduce la fuga espectral a costa de un pico algo más ancho.
# - **Parseval**: `np.sum(S) * df` (con `df = fs/N`) coincide con `np.mean(x**2)` (o con la varianza si se quita la media).
# - **Tono puro de amplitud $A$**: potencia $A^2/2$. La PSD es una **densidad**: la potencia es el **área** (`sum*df`), no la altura del pico.

# In[48]:


def psd_una_cara(x, fs):
    N = len(x)
    X = fft.rfft(x)
    f = fft.rfftfreq(N, d=1 / fs)
    S = np.abs(X)**2 / (fs * N)
    if N % 2 == 0:
        S[1:-1] *= 2
    else:
        S[1:] *= 2
    return f, S

fs_s, N_s = 100, 400
t_s = np.arange(N_s) / fs_s
rng = np.random.default_rng(1)
x_s = 3 * np.cos(2 * np.pi * 10 * t_s) + 0.5 * rng.standard_normal(N_s)

f_mano, S_mano = psd_una_cara(x_s, fs_s)
f_sp, S_sp = sig.periodogram(x_s, fs=fs_s, window="boxcar", detrend=False,
                             scaling="density")
dif = np.max(np.abs(S_mano - S_sp))
print("a mano frente a SciPy: diferencia max =", dif)

df_s = fs_s / N_s
print("Parseval: sum(S)*df =", S_sp.sum() * df_s)
print("          mean(x^2)  =", np.mean(x_s**2))
print("potencia del tono A^2/2 =", 3**2 / 2,
      " (+ ruido 0.5^2 =", 0.5**2, ")")

f_h, S_h = sig.periodogram(x_s, fs=fs_s, window="hann", detrend="constant")
plt.semilogy(f_sp, S_sp, "g-", lw=0.8, label="boxcar, detrend=False")
plt.semilogy(f_h, S_h, "b-", lw=0.8, label="hann, detrend='constant'")
plt.xlabel("f (Hz)"); plt.ylabel("PSD (u²/Hz)"); plt.legend(); plt.grid(True)
plt.show()


# ---
# ## 4.8 Welch: segmentos, solape y ventana
# 
# `f, S = sig.welch(x, fs=fs, window="hann", nperseg=K, noverlap=D, detrend=False, scaling="density")`
# - `nperseg = K`: muestras por segmento. **Debe ser $\le N$**; si no lo pones, SciPy usa 256 y con señales cortas (como 50 muestras) lo recorta a $N$ con un aviso: entonces Welch **no promedia nada**. Para $N = 50$ conviene algo como $K = 25$.
# - `noverlap = D`: solape; lo habitual es **la mitad** (`D = K//2`), que es el valor por defecto.
# - **Número de segmentos promediados**: $M = 1 + (N - K)\,//\,(K - D)$.
# - **Compromiso**: $K$ pequeño ⇒ muchos segmentos (curva **suave**) pero bins de $f_s/K$ (pico **ancho**). $K = N$ equivale a un único periodograma con ventana Hann.

# In[49]:


for K in (50, 100, 200, 400):
    D = K // 2
    M = 1 + (N_s - K) // (K - D)
    f_w, S_w = sig.welch(x_s, fs=fs_s, window="hann", nperseg=K, noverlap=D,
                         detrend=False, scaling="density")
    print(f"K = {K:3d}  D = {D:3d}  M = {M:2d} segmentos  "
          f"resolución fs/K = {fs_s / K:.2f} Hz")
    plt.semilogy(f_w, S_w, label=f"K = {K}")
plt.xlabel("f (Hz)"); plt.ylabel("PSD (u²/Hz)"); plt.legend(); plt.grid(True)
plt.show()


# ---
# ## 4.9 Datos reales leídos de un CSV
# 
# 1. **Leer sin cabecera**: `df = pd.read_csv("Data.csv", header=None, names=["t", "c2", "c3"])` (cambia el nombre del fichero y de las columnas).
# 2. **Descartar filas iniciales** (si el enunciado lo pide): `subset = df.iloc[1150:]`.
# 3. **Tiempos y frecuencia de muestreo**: `t = subset["t"].to_numpy()`, `dt = np.mean(np.diff(t))`, `fs = 1/dt`.
# 4. **Un canal por vuelta**: `values = subset[canal].to_numpy()`; periodograma (o Welch) con `detrend="constant"`.
# 5. **Limitar la frecuencia máxima a dibujar**: `keep = f <= max_f` y `plt.plot(f[keep], P[keep])`. Con escala logarítmica y `detrend="constant"`, quita también el bin de 0 Hz (`f > 0`): vale ≈ 0 y aplasta el resto.

# In[50]:


import io
# Datos de ejemplo. En el examen:
#   pd.read_csv("Data.csv", header=None, names=[...])
rng = np.random.default_rng(0)
t_csv = np.arange(1500) / 200                     # fs = 200 Hz
c2 = np.sin(2 * np.pi * 12 * t_csv) + 0.3 * rng.standard_normal(1500)
c3 = np.cos(2 * np.pi * 30 * t_csv) + 0.3 * rng.standard_normal(1500)
buf = io.StringIO()
np.savetxt(buf, np.column_stack([t_csv, c2, c3]), delimiter=",")
buf.seek(0)
df = pd.read_csv(buf, header=None, names=["t", "c2", "c3"])   # <-- CAMBIAR

subset = df.iloc[100:]            # <-- CAMBIAR: filas que se descartan
t_v = subset["t"].to_numpy()
fs_data = 1 / np.mean(np.diff(t_v))
max_f = 50.0                      # <-- CAMBIAR: frecuencia máxima
print("fs =", fs_data, "Hz, N =", len(t_v))

plt.figure(figsize=(8, 4))
for canal in ("c2", "c3"):                        # <-- CAMBIAR: columnas
    values = subset[canal].to_numpy()
    f_p, P_p = sig.periodogram(values, fs=fs_data, detrend="constant",
                               scaling="density")
    keep = (f_p > 0) & (f_p <= max_f)   # sin el bin de 0 Hz (rompe el log)
    plt.semilogy(f_p[keep], P_p[keep], label=canal)
    print(canal, "-> pico en", f_p[np.argmax(P_p)], "Hz")
plt.xlabel("f (Hz)"); plt.ylabel("PSD (u²/Hz)"); plt.legend(); plt.grid(True)
plt.show()


# ---
# ## 4.10 Amplitud de un solo lado, `irfft` con `n=N` y ruido blanco
# 
# (Material añadido de la chuleta de un compañero.)
# 
# **Espectro de amplitud de un solo lado**: $A(f_k) = \dfrac{2|X_k|}{N}$, **sin el factor 2** en la componente continua ($k = 0$) ni en la de Nyquist ($k = N/2$, solo si $N$ es **par**).
# 
# **`irfft`**: recupera la señal. **Pasa siempre `n=N`**: sin él supone longitud par $2(m-1)$ y, para $N$ impar, devuelve una muestra de menos.
# 
# | | `fft` / `ifft` | `rfft` / `irfft` |
# |---|---|---|
# | Entrada | real o compleja | solo real |
# | Salida | $N$ coeficientes (± frecuencias) | $N/2 + 1$ (solo $f \ge 0$) |
# | Frecuencias | `fftfreq` | `rfftfreq` |
# 
# **Ruido blanco** de desviación $\sigma$: la potencia $\sigma^2$ se reparte entre $0$ y $f_s/2$, así que la PSD unilateral teórica es **plana**: $S = \dfrac{\sigma^2}{f_s/2} = \dfrac{2\sigma^2}{f_s}$. El periodograma **fluctúa mucho** alrededor de ese valor; Welch lo **suaviza** (promedia segmentos) a cambio de resolución.

# In[51]:


# --- Amplitud de un lado e irfft con n = N (N par e impar)
def espectro_amplitud(x, fs):
    N = len(x)
    X = fft.rfft(x)
    f = fft.rfftfreq(N, d=1/fs)
    A = 2 * np.abs(X) / N
    A[0] /= 2                         # continua: sin factor 2
    if N % 2 == 0:
        A[-1] /= 2                    # Nyquist (solo N par)
    return f, A

for N in (8, 9):                      # 1 + cos(2 pi 2t) + 0.5 sen(2 pi 3t)
    t_ = np.arange(N) / N             # un periodo exacto, fs = N
    x_ = 1 + np.cos(2*np.pi*2*t_) + 0.5*np.sin(2*np.pi*3*t_)
    f_, A_ = espectro_amplitud(x_, N)
    sin_n = fft.irfft(fft.rfft(x_))              # sin n=N
    con_n = fft.irfft(fft.rfft(x_), n=N)         # con n=N
    print(f"N={N}: amplitudes {np.round(A_[:4], 3)}  "
          f"len sin n = {len(sin_n)}, con n = {len(con_n)}, "
          f"error = {np.max(abs(con_n - x_)):.1e}")

# --- Ruido blanco: PSD teórica 2 sigma^2 / fs
fs_r, N_r, sigma = 100, 1000, 2
rng = np.random.default_rng(0)
x_r = sigma * rng.standard_normal(N_r)
f_p, P_r = sig.periodogram(x_r, fs=fs_r, window="boxcar",
                           detrend=False, scaling="density")
f_w, W_r = sig.welch(x_r, fs=fs_r, window="hann", nperseg=200,
                     noverlap=100, detrend=False, scaling="density")
print("teórica 2 sigma^2/fs =", 2 * sigma**2 / fs_r)
print(f"media periodograma {P_r.mean():.4f} (desv. {P_r.std():.4f}),"
      f" media Welch {W_r.mean():.4f} (desv. {W_r.std():.4f})")


# ---
# ## 4.11 Muestras de otras funciones: qué debes recordar (Ejercicios 8–14 del compañero)
# 
# Dos ideas clave:
# - **Señal no periódica que se extingue dentro del registro** → la FFT aproxima la transformada continua: $\hat f(\xi_k) \approx \Delta t\,X_k$, es decir `F = fft.rfft(x) / fs`.
# - **Señal periódica muestreada en exactamente un periodo** → amplitud del armónico $k$: $2|X_k|/N$.
# 
# | Señal | Qué se observa |
# |---|---|
# | $e^{-t}$ | Error en $\xi = 0$ ≈ $\Delta t/2$ por el **salto en $t=0$** (corrección trapezoidal: `F[0] - 0.5/fs`). Cerca de Nyquist sale grande: **aliasing** (el espectro decae solo como $1/\xi$). Subir $f_s$ lo desplaza, no lo elimina. |
# | $e^{-t}\cos(2\pi \cdot 5t)$ | Pico en 5 Hz con $\lvert F\rvert^2 \approx 0.25$. Su **anchura** ($\approx a/\pi$) la fija el amortiguamiento $a$, **no** la longitud del registro. |
# | $e^{-\pi t^2}$ | Error $\sim 10^{-16}$ con pocas muestras (suave y despreciable en los bordes). Si el registro empieza en $t_0 = -4$, los $F_k$ alternan de signo: **multiplica por $(-1)^k$** (el módulo no cambia). |
# | Onda cuadrada | Solo armónicos **impares**, amplitud $4/(\pi k)$; el fundamental lleva $\approx 81\,\%$ de la potencia (Parseval: $\Delta f\sum S = \overline{x^2}$). |
# | Cuadrada / triangular / suave | Cuanto **menos suave**, más lento decae el espectro: $1/k$, $1/k^2$, más rápido que cualquier potencia. |
# | Tono que **no encaja** en el registro | **Fuga espectral**: aparece potencia en todos los bins. La **ventana de Hann** la reduce mucho (a costa de un pico algo más ancho). |
# | Chirp $\cos(2\pi(5t + 10t^2))$ | Meseta de PSD entre 5 y 45 Hz de nivel $\approx 0.5/40 = 0.0125$ (Welch lo da con algo de rizado). La PSD **no dice cuándo** aparece cada frecuencia: para eso, `sig.spectrogram`. |

# In[52]:


# --- Exponencial e^{-t}: transformada continua = dt * FFT
fs_e, N_e = 8, 64
t_e = np.arange(N_e) / fs_e
F_e = fft.rfft(np.exp(-t_e)) / fs_e
xi_e = fft.rfftfreq(N_e, d=1/fs_e)
exacta = 1 / np.sqrt(1 + 4 * np.pi**2 * xi_e**2)
print("error en xi=0:", abs(F_e[0]) - 1,
      " tras corregir con F[0] - 0.5/fs:", (F_e[0] - 0.5 / fs_e).real - 1)
print("|F|/exacta en Nyquist (aliasing):", abs(F_e[-1]) / exacta[-1])

# --- Oscilación amortiguada: pico y anchura a media altura
fs_o, N_o = 64, 640
t_o = np.arange(N_o) / fs_o
F_o = fft.rfft(np.exp(-t_o) * np.cos(2*np.pi*5*t_o)) / fs_o
E_o = abs(F_o)**2
k_o = np.argmax(E_o)
print("pico en", fft.rfftfreq(N_o, d=1/fs_o)[k_o], "Hz, |F|^2 =",
      round(E_o[k_o], 3), ", bins por encima de media altura:",
      np.sum(E_o >= E_o[k_o] / 2))

# --- Gaussiana con registro desde t0 = -4: corrección de signo (-1)^k
fs_g, N_g = 8, 64
t_g = -4 + np.arange(N_g) / fs_g
F_g = fft.rfft(np.exp(-np.pi * t_g**2)) / fs_g
xi_g = fft.rfftfreq(N_g, d=1/fs_g)
F_gc = (-1)**np.arange(len(F_g)) * F_g
print("error sin corregir:", np.max(abs(F_g.real - np.exp(-np.pi*xi_g**2))),
      " corregido:", np.max(abs(F_gc - np.exp(-np.pi*xi_g**2))))


# In[53]:


# --- Onda cuadrada, triangular y suave: decaimiento del espectro
fs_c, N_c = 64, 64
t_c = np.arange(N_c) / fs_c
sq = np.where(t_c < 0.5, 1.0, -1.0)
tri = 1 - 4 * np.abs(t_c - 0.5)
sua = np.exp(np.cos(2 * np.pi * t_c))
print("cuadrada, armónicos 1..5:", np.round(2*abs(fft.rfft(sq))/N_c, 3)[1:6],
      " teoría 4/pi =", round(4 / np.pi, 3))
_, S_c = sig.periodogram(sq, fs=fs_c, window="boxcar", detrend=False,
                         scaling="density")
print("fracción de potencia en 1 Hz:",
      round(S_c[1] * (fs_c / N_c) / np.mean(sq**2), 3))
for nombre, x_ in (("cuadrada", sq), ("triangular", tri), ("suave", sua)):
    print(f"amplitud en k=9, {nombre:10s}:", 2 * abs(fft.rfft(x_))[9] / N_c)

# --- Fuga espectral: 10 periodos exactos frente a 10.5, con y sin Hann
fs_l, N_l = 100, 100                       # registro de 1 s: bins de 1 Hz
t_l = np.arange(N_l) / fs_l
xa = 3 * np.cos(2 * np.pi * 10 * t_l)      # cabe exacto
xb = 3 * np.cos(2 * np.pi * 10.5 * t_l)    # cae entre bins
f_l, Pa = sig.periodogram(xa, fs=fs_l, window="boxcar", detrend=False,
                          scaling="density")
_, Pb = sig.periodogram(xb, fs=fs_l, window="boxcar", detrend=False,
                        scaling="density")
_, Ph = sig.periodogram(xb, fs=fs_l, window="hann", detrend=False,
                        scaling="density")
i30 = np.argmin(abs(f_l - 30))
print(f"PSD a 30 Hz: exacto {Pa[i30]:.1e}, 10.5 Hz sin ventana "
      f"{Pb[i30]:.1e}, con Hann {Ph[i30]:.1e}")
plt.semilogy(f_l, Pb + 1e-30, label="sin ventana")
plt.semilogy(f_l, Ph + 1e-30, label="Hann")
plt.xlabel("Frecuencia (Hz)"); plt.legend(); plt.grid(True); plt.show()

# --- Chirp: la PSD de Welch es una meseta de 0.5/40
fs_h, N_h = 100, 400
t_h = np.arange(N_h) / fs_h
x_h = np.cos(2 * np.pi * (5 * t_h + 10 * t_h**2))   # f = 5 + 20 t
f_h, W_h = sig.welch(x_h, fs=fs_h, window="hann", nperseg=100, noverlap=50,
                     detrend=False, scaling="density")
print("segmentos M =", 1 + (N_h - 100) // 50, " nivel teórico 0.5/40 =",
      0.5 / 40, " mediana entre 10 y 40 Hz:",
      round(np.median(W_h[(f_h > 10) & (f_h < 40)]), 4))


# ---
# # 5. TRAMPAS TÍPICAS Y CHECKLIST FINAL
# 
# **Python / NumPy**
# - Potencias con `**`, nunca `^`. Notación científica: `6.6743e-11`.
# - Usa `np.sin`, `np.exp`, `np.cosh`, `np.abs`… (no `math.`), para que funcione con arrays.
# - Convierte las listas de datos a `np.array(...)` antes de operar.
# - No reutilices nombres: `h` (convección) frente a `h` (altura), `m` (masa) frente a `m` (parámetro de la aleta), `A`…
# 
# **solve_ivp**
# - Firma `f(t, y)`: primero `t`. `y0` siempre como lista: `[0]`.
# - Sin `t_eval` devuelve pocos puntos y la curva sale a picos.
# - `sol.y[i, :]` es la variable i; `sol.y[:, -1]` es el estado final.
# - Si va lentísimo, el problema es rígido: prueba `method="Radau"` o `"LSODA"`.
# - **Varias condiciones iniciales**: `y0 = [pos, 0]` (posición y velocidad). Los valores del bucle son posiciones iniciales, **no tiempos**: `ts` no cambia.
# - Diagrama de fase: `plt.plot(sol.y[0], sol.y[1])` **dentro** del bucle y `plt.show()` **fuera**.
# - Amplitud: `(max - min)/2` con `tf` que cubra varios periodos; `np.polyfit` devuelve coeficientes, se evalúan con `np.polyval`.
# - `args=(a, b)` en el **mismo orden** que los parámetros de `f`. Si las órbitas no cierran, baja `rtol` (`1e-8`).
# - Métodos implícitos: en cada paso se resuelve una ecuación en $y_{n+1}$ con `root` (punto inicial $y_n$).
# - Diagrama de fases frente a gráfica de la solución: `plt.plot(y[0], y[1])` frente a `plt.plot(t, y[0])`. No confundirlos.
# - Hacia atrás en el tiempo: `t_span=[0, -5]`.
# - Simpson compuesto exige **número impar de puntos** (subintervalos pares): `np.linspace(0, 3, 501)`, no 500.
# - Ángulos en grados: `np.deg2rad(30)` antes de `np.cos`/`np.sin`.
# - `sol.sol(s)` solo existe con `dense_output=True`.
# 
# **solve_bvp**
# - Firma `fun(x, Y)` y `bc(ya, yb)`; `bc` devuelve **residuos** («= 0»), tantos como ecuaciones.
# - `fun` vectorizada: `np.vstack([...])`; para una derivada nula usa `np.zeros_like(x)`.
# - Revisa `sol.status == 0`. Si no converge: más puntos en la malla, mejor aproximación inicial o más `max_nodes`.
# - Si cambias de variable ($\theta = T - T_\infty$), **deshaz el cambio** al dibujar.
# - Orden $n$ ⇒ $n$ componentes y $n$ condiciones; la última derivada se **despeja** de la ecuación.
# - Índices en `bc`: `ya[2]` es $y''(a)$, `yb[2]` es $y''(b)$, etc.
# - Coeficiente pequeño ($\varepsilon \to 0$): sube `N` y `max_nodes` y revisa `sol.status`.
# 
# **Raíces**
# - Comprueba el cambio de signo **antes** de la bisección (dibuja primero).
# - Cuidado con valores grandes (radios ~1e7): usa `xtol` adecuado (1e-3 m sobra).
# - Varias raíces: **un intervalo con cambio de signo por cada una**. `bisect` lanza `ValueError` si `f(a)` y `f(b)` tienen el mismo signo.
# - Una raíz en el borde (p. ej. $x = 0$) no se ve con bisección: el intervalo no puede empezar en ella.
# - Punto fijo: converge si $|g'(x^*)| < 1$; si no, diverge aunque la ecuación sea la misma.
# - Orden de convergencia: quita los errores nulos antes del logaritmo (`e[e > 1e-14]`).
# 
# **Espectral**
# - `t = t0 + np.arange(N)/fs` (sin incluir $T$); `fs = 1/(ts[1]-ts[0])`, `N = len(us)`.
# - Una frecuencia fuera de un bin **reparte** la potencia en bins vecinos (fuga espectral): el pico baja.
# - Welch: `nperseg` $\le N$ (con 50 muestras, unos 25). Si no, avisa y no promedia nada.
# - Coeficientes de Fourier de una señal periódica: `np.linspace(0, L, N, endpoint=False)`.
# - `detrend="constant"` quita la media; con `detrend=False` el bin de 0 Hz tiene la media.
# 
# **Gráficas**
# - Siempre `xlabel`/`ylabel` con unidades, `legend()`, `title()` y `grid(True)`.
# 
# **Celdas Markdown**: responde a **todas** las preguntas («Can the rocket escape…?», «Explain why…»): resultado con unidades, justificación física y justificación del método.

# ---
# # 6. MAPA DE EJERCICIOS → SECCIONES DE LA CHULETA
# 
# Qué secciones usar en cada ejercicio de los notebooks del repositorio. Solo **2.º parcial**: los apartados de interpolación, cuadratura y ajuste de datos son del primer parcial y **no están** en esta chuleta (única excepción: Simpson en 2.8, que necesita el AE06 Ej. 2).
# 
# ### Raíces · `7.Roots.ipynb`
# 
# | Ejercicio | De qué va | Secciones |
# |---|---|---|
# | Ej. 1, 3 | Bisección como función (raíz, error, aviso si no hay cambio de signo) | 1.3 |
# | Ej. 2 | Raíces de $x^3 - 4x + \log(1+x^2)$: ¿cuántas? | 1.1 (dibujar), 1.5 (buscar cambios de signo) |
# | Ej. 4 | Errores $e_n$ y cocientes $e_{n+1}/e_n$ | 1.7 |
# | Ej. 5 | `bisect` de SciPy: argumentos y errores | 1.5 |
# | Ej. 6 | Secante | 1.3 |
# | Ej. 7, 8 | Punto fijo | 1.6 |
# | Ej. 9, 10 | Newton y comparación con bisección | 1.3, 1.7 |
# | Ej. 11 | `newton` y secante de SciPy | 1.3 |
# | Ej. 12 | Orden de convergencia de la secante | 1.7 |
# | Ej. 13 | `minimize_scalar` | 1.3, 1.8 |
# 
# ### Raíces · `AE_05_Roots.ipynb`
# 
# | Ejercicio | De qué va | Secciones |
# |---|---|---|
# | Ej. 1 (xenón) | $V(r) = -2$ con bisección, nº de iteraciones, y mínimo de $V$ como raíz de $V'$ | 1.1, 1.2 (iteraciones), 1.3 (secante o Newton), 1.5 (tabla) |
# | Ej. 2 (proyectil) | $f(\theta) = R$ con varias raíces según $v_0$; $\theta(v_0)$ | 1.5 (varias raíces, bucle y `args`), 1.10 (dibujar antes; por qué se resta $R$), **1.11 (ejercicio entero resuelto paso a paso)** |
# | Ej. 3 (Airy) | Todas las raíces de Ai en $[-5, 5]$ y el máximo absoluto | 1.5 (intervalos con cambio de signo), 1.8 (`-airy(x)[0]`) |
# | Ej. 4, 5 (cilindro, tanque) | $F(\theta) = 0$ con bisección y con punto fijo; nº de iteraciones | 1.1, 1.3, 1.6, 1.7 |
# | Ej. 6 (catenaria) | Incógnita $\lambda$: bisección y Newton, luego $s$ | 1.5, 1.3 |
# | Control 2, Ej. 2.1 (cohete) | Energía de escape | 1.4 |
# 
# ### IVPs · `8.IVPs_for_ODEs.ipynb` y `AE_06_IVPs_for_ODEs.ipynb`
# 
# | Ejercicio | De qué va | Secciones |
# |---|---|---|
# | Ej. 1, 2, 3 (teoría) | Unicidad, soluciones de $y' = y^2$, equilibrios | 2.2 |
# | Ej. 4 | Condición sobre $h$ para el error de Euler | 2.6 (cota) |
# | Ej. 5 | Euler mejorado y estrategia para los implícitos | 2.6 |
# | Ej. 6 | Energía cinética; diagrama de fases del péndulo amortiguado y lineal | 2.1, 2.3, 2.5 |
# | Ej. 7 (van der Pol) | Euler con $h = 0.1$ y método adaptativo; diagrama de fases | 2.6, 2.7, 2.5 |
# | AE06 Ej. 1 (flotador) | Sistema, equilibrio, diagrama de fases, amplitud $A(\text{pos})$ | 2.1, 2.5 |
# | AE06 Ej. 2 (proyectil con arrastre) | Sistema de velocidades; posición con Simpson o como EDO ampliada; trayectoria | 2.1, 2.4 (variable añadida), 2.8 |
# | AE06 Ej. 3 (Airy) | $\ddot y = xy$ como sistema; $t$ entre $-5$ y $0$ | 2.1, 2.7 (hacia atrás) |
# | AE06 Ej. 4 (paracaidista) | Equilibrio (velocidad terminal), $y(t)$, tiempo en llegar al suelo | 2.2, 2.4 (eventos), **2.10 (resuelto entero)** |
# | AE06 Ej. 5 (muelle con $P(t)$) | Fuerza a trozos; desplazamiento máximo y su instante en función de $k$ | 2.7 (a trozos, magnitud frente a parámetro), 2.11 (parámetro que da un objetivo) |
# | AE06 Ej. 6 (varilla) | Condiciones iniciales y tiempo en llegar a la punta | 2.1, 2.4 (eventos) |
# | Control 2, Ej. 2.2 (dron) | Velocidad terminal, escala de tiempo, evento del 95 % | 2.4 |
# | AE09 Epidemias, apartados 1.1, 1.2, 4, 5 | Heun y trapecio; método adaptativo; $\beta$ que da un objetivo; término $\mu R$ | 2.6, 2.7, 1.5 |
# 
# (Los apartados 2 y 3 de Epidemias son de interpolación e integración: primer parcial; para la integral ver 2.8.)
# 
# ### BVPs · `BVPs_for_ODEs.ipynb` y `AE_07_Boundary_Value_Problems_for_ODEs.ipynb`
# 
# | Ejercicio | De qué va | Secciones |
# |---|---|---|
# | BVPs Ej. 1 (viga no lineal) | Segunda EDO no lineal y resta de soluciones | 3.5 (no lineal), 3.6 |
# | BVPs Ej. 2 ($\varepsilon$ pequeño) | $-\varepsilon^2 u'' + x^2 u = 1$ con $\varepsilon = 10^{-n}$ | 3.1, 3.5 (capa límite) |
# | AE07 Ej. 1 (viga, orden 4) | $y^{(iv)} - \gamma y'' = 1$, varios $\gamma$ y máximo de $v$ | 3.5, 3.6, 3.7 |
# | AE07 Ej. 2 (orden 3) | $y'''$ no lineal con $y(1) = y''(1) = 0$, $y(2) = 1$ | 3.5 |
# | AE07 Ej. 3 (tubería anular) | $\mu(u'' + u'/r) = -G$ (despejar $u''$); radios en metros | 3.1, 3.5 |
# | AE07 Ej. 4 (Blasius) | Orden 3 con condiciones en $0$ y en $R$ | 3.5 |
# | AE07 Ej. 5 (Orr–Sommerfeld) | Orden 4 con $F(x) = \mathrm{Ai}(x)$ (`airy(x)[0]`, vectorizado) | 3.5 |
# | Control 2, Ej. 2.3 (aleta) | Neumann en $L$ y bucle en $h$ | 3.4 |
# 
# ### Análisis espectral
# 
# Los ejercicios del Tema 10 todavía **no están en el repositorio**. Por tipo de ejercicio:
# 
# | Si piden… | Secciones |
# |---|---|
# | PSD de una señal con periodograma y Welch | 4.1, 4.3, 4.7, 4.8 |
# | FFT: frecuencias, amplitudes, media | 4.4 |
# | Aproximar una transformada de Fourier continua | 4.5 |
# | Coeficientes de Fourier de una señal periódica | 4.6 |
# | Datos reales de un CSV | 4.9 |
# | Control 2, Ej. 2.4 | 4.3 |
# | Amplitud de un lado, `irfft`, ruido blanco, ventanas, chirp, señales con saltos | 4.10, 4.11 |
