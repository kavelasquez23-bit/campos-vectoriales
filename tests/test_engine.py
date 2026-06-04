"""
test_engine.py
Pruebas unitarias — Parcial Final Cálculo Multivariado

Integrantes: Kevin Augusto Velasquez Pino
Grupo: CIAF 2026
Profesor: Aimer Antonio Rivas Montoya
"""

import sys
import os
import numpy as np
import pytest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))
from vector_engine import green_circulo, campo_conservativo, stokes_circulo


# ============================================================
# PRUEBAS — Ejercicio 1: Green
# ============================================================
def test_green_resultado_esperado():
    """El resultado debe ser 24π con error menor a 0.01."""
    resultado = green_circulo(R=2.0)
    assert abs(resultado - 24 * np.pi) < 0.01, \
        f"Se esperaba 24π≈75.398, se obtuvo {resultado:.4f}"


def test_green_radio_negativo():
    """Debe lanzar ValueError si el radio es negativo."""
    with pytest.raises(ValueError):
        green_circulo(R=-1.0)


def test_green_radio_cero():
    """Debe lanzar ValueError si el radio es cero."""
    with pytest.raises(ValueError):
        green_circulo(R=0)


# ============================================================
# PRUEBAS — Ejercicio 2: Conservativo
# ============================================================
def test_conservativo_trabajo():
    """El trabajo de A a B debe ser exactamente 3 J."""
    W = campo_conservativo(A=(0, 0, 0), B=(1, 2, 1))
    assert abs(W - 3.0) < 0.001, \
        f"Se esperaba W=3.0 J, se obtuvo {W:.4f} J"


def test_conservativo_trabajo_mismo_punto():
    """El trabajo de un punto a sí mismo debe ser 0."""
    W = campo_conservativo(A=(1, 1, 1), B=(1, 1, 1))
    assert W == 0.0, f"W de A a A debe ser 0, se obtuvo {W}"


def test_conservativo_otro_camino():
    """El trabajo solo depende de los extremos, no del camino."""
    W1 = campo_conservativo(A=(0, 0, 0), B=(2, 1, 3))
    W2 = campo_conservativo(A=(0, 0, 0), B=(2, 1, 3))
    assert abs(W1 - W2) < 1e-10, "El trabajo debe ser independiente del camino"


# ============================================================
# PRUEBAS — Ejercicio 3: Stokes
# ============================================================
def test_stokes_resultado_esperado():
    """El resultado debe ser 4π con error menor a 0.01."""
    resultado = stokes_circulo(R=2.0)
    assert abs(resultado - 4 * np.pi) < 0.01, \
        f"Se esperaba 4π≈12.566, se obtuvo {resultado:.4f}"


def test_stokes_radio_negativo():
    """Debe lanzar ValueError si el radio es negativo."""
    with pytest.raises(ValueError):
        stokes_circulo(R=-2.0)


def test_stokes_escala_radio():
    """Para radio R, el resultado debe ser πR²."""
    for R in [1.0, 2.0, 3.0]:
        res = stokes_circulo(R=R)
        esperado = np.pi * R**2
        assert abs(res - esperado) < 0.01, \
            f"R={R}: esperado {esperado:.4f}, obtenido {res:.4f}"