"""
visualizacion.py
Visualizaciones — Parcial Final Cálculo Multivariado
Genera 3 figuras PNG: Green, Campo Conservativo, Stokes

Integrantes: Kevin Augusto Velasquez Pino
Grupo: CIAF 2026
Profesor: Aimer Antonio Rivas Montoya
"""

import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from mpl_toolkits.mplot3d import Axes3D
import os

# Carpeta de salida
OUTPUT_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "output")
os.makedirs(OUTPUT_DIR, exist_ok=True)


# ============================================================
# FIGURA 1 — Teorema de Green
# ============================================================
def fig_green():
    """
    Grafica el campo F = (x²-y³, x³+y²) con quiver coloreado
    por magnitud y superpone el círculo C: x²+y²=4.
    Guarda: output/fig_green.png
    """
    fig, ax = plt.subplots(figsize=(7, 7))

    # Grilla del campo vectorial
    x = np.linspace(-3, 3, 20)
    y = np.linspace(-3, 3, 20)
    X, Y = np.meshgrid(x, y)

    # F = (P, Q)
    P = X**2 - Y**3
    Q = X**3 + Y**2

    # Magnitud para colorear
    mag = np.sqrt(P**2 + Q**2)
    mag[mag == 0] = 1  # evitar división por cero

    # Normalizar vectores para quiver uniforme
    U = P / mag
    V = Q / mag

    quiv = ax.quiver(X, Y, U, V, mag, cmap='plasma',
                    scale=25, width=0.003, alpha=0.85)
    plt.colorbar(quiv, ax=ax, label="|F|")

    # Círculo C: x²+y²=4 (radio 2) en rojo
    theta = np.linspace(0, 2 * np.pi, 400)
    cx = 2 * np.cos(theta)
    cy = 2 * np.sin(theta)
    ax.plot(cx, cy, 'r-', linewidth=2.5, label=r'$C: x^2 + y^2 = 4$')

    # Flecha antihoraria sobre el círculo
    idx = len(theta) // 4
    ax.annotate("", xy=(cx[idx+5], cy[idx+5]), xytext=(cx[idx], cy[idx]),
                arrowprops=dict(arrowstyle="->", color="red", lw=2))

    # Región D sombreada
    circle_patch = plt.Circle((0, 0), 2, color='green', alpha=0.08)
    ax.add_patch(circle_patch)
    ax.text(0, 0, 'D', fontsize=14, color='green',
            ha='center', va='center', fontweight='bold')

    ax.set_xlim(-3, 3)
    ax.set_ylim(-3, 3)
    ax.set_xlabel('x', fontsize=12)
    ax.set_ylabel('y', fontsize=12)
    ax.set_title(
        r'Ejercicio 1 — Teorema de Green' + '\n'
        r'$\oint_C(x^2-y^3)dx+(x^3+y^2)dy = 24\pi \approx 75.40$',
        fontsize=12
    )
    ax.legend(loc='upper right', fontsize=10)
    ax.set_aspect('equal')
    ax.grid(True, alpha=0.3)

    path = os.path.join(OUTPUT_DIR, "fig_green.png")
    plt.savefig(path, dpi=150, bbox_inches='tight')
    plt.close()
    print(f"[VIZ] Guardada: {path}")


# ============================================================
# FIGURA 2 — Campo Conservativo
# ============================================================
def fig_potencial():
    """
    Grafica curvas de nivel de φ(x,y) = x²y y el gradiente ∇φ.
    Marca A=(0,0) y B=(1,2) con estrellas.
    Guarda: output/fig_potencial.png
    """
    fig, ax = plt.subplots(figsize=(7, 7))

    x = np.linspace(0, 2.3, 300)
    y = np.linspace(0, 2.7, 300)
    X, Y = np.meshgrid(x, y)

    # φ(x,y) = x²y  (corte z=const)
    PHI = X**2 * Y

    # Curvas de nivel rellenas y contornos
    cf = ax.contourf(X, Y, PHI, levels=20, cmap='RdBu_r', alpha=0.75)
    cs = ax.contour(X, Y, PHI, levels=20, colors='navy', linewidths=0.7, alpha=0.6)
    plt.colorbar(cf, ax=ax, label=r'$\varphi(x, y) = x^2y$')

    # Gradiente ∇φ = (2xy, x²)
    xq = np.linspace(0.1, 2.2, 12)
    yq = np.linspace(0.1, 2.6, 12)
    XQ, YQ = np.meshgrid(xq, yq)
    GX = 2 * XQ * YQ
    GY = XQ**2
    gmag = np.sqrt(GX**2 + GY**2)
    gmag[gmag == 0] = 1
    ax.quiver(XQ, YQ, GX/gmag, GY/gmag, color='navy',
            scale=20, width=0.003, alpha=0.7)

    # Puntos A y B
    ax.plot(0, 0, 'r*', markersize=16, label='A = (0, 0)', zorder=5)
    ax.plot(1, 2, 'g*', markersize=16, label='B = (1, 2)', zorder=5)
    ax.text(0.08, 0.08, 'A', color='red', fontsize=12, fontweight='bold')
    ax.text(1.08, 2.05, 'B', color='green', fontsize=12, fontweight='bold')

    ax.set_xlabel('x', fontsize=12)
    ax.set_ylabel('y', fontsize=12)
    ax.set_title(
        r'Ejercicio 2 — Campo Conservativo' + '\n'
        r'$\varphi(x,y,z)=x^2y+xz^2, \quad W=\varphi(B)-\varphi(A)=3J$',
        fontsize=11
    )
    ax.legend(loc='upper left', fontsize=10)
    ax.grid(True, alpha=0.3)

    path = os.path.join(OUTPUT_DIR, "fig_potencial.png")
    plt.savefig(path, dpi=150, bbox_inches='tight')
    plt.close()
    print(f"[VIZ] Guardada: {path}")


# ============================================================
# FIGURA 3 — Teorema de Stokes
# ============================================================
def fig_stokes():
    """
    Grafica en 3D el disco S (z=0, x²+y²≤4) semitransparente,
    el borde C en rojo y el vector normal n=k.
    Guarda: output/fig_stokes.png
    """
    fig = plt.figure(figsize=(8, 7))
    ax = fig.add_subplot(111, projection='3d')

    # Disco S: z=0, x²+y²≤4
    r = np.linspace(0, 2, 40)
    theta = np.linspace(0, 2 * np.pi, 80)
    R, T = np.meshgrid(r, theta)
    XS = R * np.cos(T)
    YS = R * np.sin(T)
    ZS = np.zeros_like(XS)

    ax.plot_surface(XS, YS, ZS, alpha=0.35, color='steelblue',
                    rstride=2, cstride=2)

    # Borde C: círculo x²+y²=4, z=0
    tc = np.linspace(0, 2 * np.pi, 400)
    xc = 2 * np.cos(tc)
    yc = 2 * np.sin(tc)
    zc = np.zeros_like(tc)
    ax.plot(xc, yc, zc, 'r-', linewidth=2.5, label=r'$C: x^2+y^2=4$')

    # Vector normal n=k desde el centro
    ax.quiver(0, 0, 0, 0, 0, 1.8, color='darkgreen',
            linewidth=2.5, arrow_length_ratio=0.2)
    ax.text(0.1, 0.1, 1.9, r'$\mathbf{n} = \mathbf{k}$',
            color='darkgreen', fontsize=12, fontweight='bold')

    # Leyenda manual
    patch_s = mpatches.Patch(color='steelblue', alpha=0.4, label='S: disco z=0')
    patch_c = mpatches.Patch(color='red', label=r'$C: x^2+y^2=4$')
    patch_n = mpatches.Patch(color='darkgreen', label=r'$n = k$')
    ax.legend(handles=[patch_s, patch_c, patch_n], loc='upper left', fontsize=9)

    ax.set_xlabel('x')
    ax.set_ylabel('y')
    ax.set_zlabel('z')
    ax.set_title(
        r'Ejercicio 3 — Teorema de Stokes' + '\n'
        r'$\oint_C \mathbf{F}\cdot d\mathbf{r} = 4\pi \approx 12.57$',
        fontsize=12
    )
    ax.set_zlim(0, 2.5)

    path = os.path.join(OUTPUT_DIR, "fig_stokes.png")
    plt.savefig(path, dpi=150, bbox_inches='tight')
    plt.close()
    print(f"[VIZ] Guardada: {path}")


# ============================================================
# MAIN
# ============================================================
if __name__ == "__main__":
    print("Generando visualizaciones...\n")
    fig_green()
    fig_potencial()
    fig_stokes()
    print("\n¡Listo! Las 3 figuras están en la carpeta output/")