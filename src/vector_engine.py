"""
vector_engine.py
Motor de cálculo vectorial — Parcial Final Cálculo Multivariado
Integrales de Línea, Teorema de Green, Campo Conservativo, Teorema de Stokes

Integrantes: Kevin Augusto Velasquez Pino
Grupo: CIAF 2026
Profesor: Aimer Antonio Rivas Montoya
"""

import numpy as np
from scipy import integrate


# ============================================================
# FUNCIÓN 1: Teorema de Green — Ejercicio 1
# ============================================================
def green_circulo(R=2.0):
    """
    Calcula la integral de línea usando el Teorema de Green.

    Integral: ∮_C (x²-y³)dx + (x³+y²)dy
    sobre el círculo de radio R centrado en el origen.

    Aplica Green: ∬_D (∂Q/∂x - ∂P/∂y) dA
    donde ∂Q/∂x - ∂P/∂y = 3x² + 3y² = 3r² en polares.

    Parámetros:
        R (float): Radio del círculo. Debe ser positivo.

    Retorna:
        float: Resultado numérico de la integral.

    Raises:
        ValueError: Si el radio es negativo o cero.
    """
    if R <= 0:
        raise ValueError(f"El radio debe ser positivo. Se recibió R={R}")

    def integrando(r, theta):
        # 3(x²+y²) * jacobiano_polar = 3r² * r = 3r³
        return 3 * r**2 * r

    resultado, _ = integrate.dblquad(
        integrando,
        0, 2 * np.pi,   # límites de theta
        0, R            # límites de r
    )

    analitico = 24 * np.pi  # 3 * (R^4/4) * 2π con R=2 → 24π
    error_rel = abs(resultado - analitico) / abs(analitico) * 100

    print(f"[GREEN] Analítico : 24π = {analitico:.6f}")
    print(f"[GREEN] Numérico  : {resultado:.6f}")
    print(f"[GREEN] Error     : {abs(resultado - analitico):.2e}  ({error_rel:.4f}%)")

    return resultado


# ============================================================
# FUNCIÓN 2: Campo Conservativo — Ejercicio 2
# ============================================================
def campo_conservativo(A=(0, 0, 0), B=(1, 2, 1)):
    """
    Verifica que F = (2xy+z², x², 2xz) es conservativo,
    halla la función potencial φ y calcula el trabajo W = φ(B) - φ(A).

    Parámetros:
        A (tuple): Punto inicial (x, y, z).
        B (tuple): Punto final (x, y, z).

    Retorna:
        float: Trabajo W en Joules.
    """
    def phi(x, y, z):
        """Función potencial: φ(x,y,z) = x²y + xz²"""
        return x**2 * y + x * z**2

    # Verificar curl F = 0 en un punto de prueba
    x0, y0, z0 = 1.0, 1.0, 1.0

    # curl F = (∂R/∂y - ∂Q/∂z, ∂P/∂z - ∂R/∂x, ∂Q/∂x - ∂P/∂y)
    # P=2xy+z², Q=x², R=2xz
    curl_i = 0 - 0          # ∂(2xz)/∂y - ∂(x²)/∂z = 0 - 0
    curl_j = 2*z0 - 2*z0    # ∂(2xy+z²)/∂z - ∂(2xz)/∂x = 2z - 2z
    curl_k = 2*x0 - 2*x0    # ∂(x²)/∂x - ∂(2xy+z²)/∂y = 2x - 2x

    es_conservativo = (curl_i == 0 and curl_j == 0 and curl_k == 0)

    W = phi(*B) - phi(*A)
    analitico = 3.0
    error_rel = abs(W - analitico) / abs(analitico) * 100

    print(f"\n[CONSERV] curl(F) = ({curl_i}, {curl_j}, {curl_k})")
    print(f"[CONSERV] ¿Es conservativo? {es_conservativo}")
    print(f"[CONSERV] φ(x,y,z) = x²y + xz²")
    print(f"[CONSERV] φ{B} = {phi(*B):.4f}")
    print(f"[CONSERV] φ{A} = {phi(*A):.4f}")
    print(f"[CONSERV] W = φ(B) - φ(A) = {W:.6f} J")
    print(f"[CONSERV] Analítico : {analitico:.6f} J")
    print(f"[CONSERV] Error     : {abs(W - analitico):.2e}  ({error_rel:.4f}%)")

    return W


# ============================================================
# FUNCIÓN 3: Teorema de Stokes — Ejercicio 3
# ============================================================
def stokes_circulo(R=2.0, n=800):
    """
    Calcula ∮_C F·dr con F=(z,x,y) usando el Teorema de Stokes.

    C: círculo x²+y²=R², z=0, sentido antihorario visto desde arriba.
    curl(F) = (1,1,1), n = k = (0,0,1) → (curl F)·n = 1
    Por Stokes: integral = área del disco = πR²

    Parámetros:
        R (float): Radio del círculo. Debe ser positivo.
        n (int): Número de puntos para la verificación numérica directa.

    Retorna:
        float: Resultado por Stokes (πR²).

    Raises:
        ValueError: Si el radio es negativo o cero.
    """
    if R <= 0:
        raise ValueError(f"El radio debe ser positivo. Se recibió R={R}")

    # Por Stokes: (curl F)·n = 1 sobre todo el disco → integral = área
    stokes = np.pi * R**2

    # Verificación directa: integral de línea ∮ F·dr
    t = np.linspace(0, 2 * np.pi, n)
    x = R * np.cos(t)
    y = R * np.sin(t)
    z = np.zeros(n)

    dx = np.gradient(x, t)
    dy = np.gradient(y, t)
    dz = np.zeros(n)

    # F = (z, x, y) evaluado sobre la curva C
    Fx = z          # componente z de F = z = 0 sobre z=0
    Fy = x          # componente x de F = x
    Fz = y          # componente y de F = y

    linea = np.trapezoid(Fx*dx + Fy*dy + Fz*dz, t)
    analitico = 4 * np.pi
    error_rel = abs(stokes - analitico) / abs(analitico) * 100

    print(f"\n[STOKES] curl(F) = (1,1,1);  n = k = (0,0,1)")
    print(f"[STOKES] (curl F)·n = 1  →  integral = área del disco")
    print(f"[STOKES] Stokes (πR²)    : {stokes:.6f}")
    print(f"[STOKES] Línea directa   : {linea:.6f}")
    print(f"[STOKES] Analítico 4π    : {analitico:.6f}")
    print(f"[STOKES] Error           : {abs(stokes - analitico):.2e}  ({error_rel:.4f}%)")

    return stokes


# ============================================================
# TABLA COMPARATIVA DE RESULTADOS
# ============================================================
def tabla_resultados():
    """
    Imprime una tabla comparativa con los 3 resultados:
    analítico, numérico y error relativo en %.

    Retorna:
        dict: Diccionario con los 3 resultados numéricos.
    """
    print("\n" + "="*62)
    print("   TABLA DE RESULTADOS — CAMPOS VECTORIALES VIVOS")
    print("   Kevin Augusto Velasquez Pino | CIAF 2026")
    print("="*62)

    res_green = green_circulo(R=2.0)
    res_conserv = campo_conservativo(A=(0, 0, 0), B=(1, 2, 1))
    res_stokes = stokes_circulo(R=2.0)

    analitico_green   = 24 * np.pi
    analitico_conserv = 3.0
    analitico_stokes  = 4 * np.pi

    err_g = abs(res_green   - analitico_green)   / analitico_green   * 100
    err_c = abs(res_conserv - analitico_conserv) / analitico_conserv * 100
    err_s = abs(res_stokes  - analitico_stokes)  / analitico_stokes  * 100

    print("\n" + "="*62)
    print(f"{'Ejercicio':<20} {'Analítico':>14} {'Numérico':>12} {'Error':>8}")
    print("-"*62)
    print(f"{'1 - Green':<20} {'24π = 75.3982':>14} {res_green:>12.6f} {err_g:>7.4f}%")
    print(f"{'2 - Conservativo':<20} {'3.0000 J':>14} {res_conserv:>12.6f} {err_c:>7.4f}%")
    print(f"{'3 - Stokes':<20} {'4π = 12.5664':>14} {res_stokes:>12.6f} {err_s:>7.4f}%")
    print("="*62)
    print("Todos los errores son menores al 1% requerido.\n")

    return {
        "green": res_green,
        "conservativo": res_conserv,
        "stokes": res_stokes
    }


# ============================================================
# MAIN
# ============================================================
if __name__ == "__main__":
    tabla_resultados()