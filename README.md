# 🧮 Campos Vectoriales Vivos

> *"Las matemáticas que hoy programas son las que mañana hacen funcionar el mundo."*

---

## 📋 Información del proyecto

| | |
|---|---|
| **Universidad** | CIAF — Ingeniería en Desarrollo de Software |
| **Asignatura** | Cálculo Multivariado |
| **Profesor** | Aimer Antonio Rivas Montoya |
| **Estudiante** | Kevin Augusto Velasquez Pino |
| **Año** | 2026 |

---

## ¿De qué trata este proyecto?

Este repositorio es el entregable del Parcial Final de Cálculo Multivariado. El objetivo fue resolver tres problemas de campos vectoriales de forma analítica (a mano) y luego validarlos numéricamente con Python.

Los tres problemas resueltos son:

- **Ejercicio 1:** Integral de línea usando el Teorema de Green sobre un círculo de radio 2.
- **Ejercicio 2:** Verificación de campo conservativo, función potencial y cálculo de trabajo.
- **Ejercicio 3:** Integral de línea usando el Teorema de Stokes sobre un disco plano.

---

## 📂 Estructura del repositorio

```
campos-vectoriales/
│
├── 📄 README.md              ← Este archivo
├── 📄 requirements.txt       ← Dependencias
│
├── 📁 src/
│   ├── vector_engine.py      ← Motor de cálculo (3 funciones + tabla)
│   └── visualizacion.py      ← Generador de figuras PNG
│
├── 📁 tests/
│   └── test_engine.py        ← 13 pruebas unitarias
│
├── 📁 output/
│   ├── fig_green.png         ← Figura Ejercicio 1
│   ├── fig_potencial.png     ← Figura Ejercicio 2
│   └── fig_stokes.png        ← Figura Ejercicio 3
│
└── 📁 docs/
    └── informe.pdf           ← Informe final de 1 página
```

---

## ⚙️ Instalación y uso

**1. Clonar el repositorio:**
```bash
git clone https://github.com/kavelasquez23-bit/campos-vectoriales.git
cd campos-vectoriales
```

**2. Instalar dependencias:**
```bash
pip install -r requirements.txt
```

**3. Ejecutar el motor de cálculo:**
```bash
python src/vector_engine.py
```

**4. Generar las visualizaciones:**
```bash
python src/visualizacion.py
```

**5. Correr las pruebas unitarias:**
```bash
python -m pytest tests/test_engine.py -v
```

---

## 📊 Resultados analíticos vs numéricos

| Ejercicio | Analítico | Numérico | Error |
|---|---|---|---|
| 1 — Teorema de Green | 24π = 75.398224 | 75.398224 | 0.0000% |
| 2 — Campo Conservativo | 3.0000 J | 3.000000 J | 0.0000% |
| 3 — Teorema de Stokes | 4π = 12.566371 | 12.566371 | 0.0000% |

> ✅ Todos los errores son menores al 1% requerido.

---

## 🖼️ Visualizaciones generadas

### Ejercicio 1 — Teorema de Green
Campo vectorial F coloreado por magnitud con el círculo C de radio 2.

![Fig Green](output/fig_green.png)

### Ejercicio 2 — Campo Conservativo
Curvas de nivel de la función potencial y gradiente con los puntos A y B.

![Fig Potencial](output/fig_potencial.png)

### Ejercicio 3 — Teorema de Stokes
Disco S en z=0, borde C en rojo y vector normal n=k.

![Fig Stokes](output/fig_stokes.png)

---

## 🔗 Conexión con Ingeniería de Software

Estos temas no son solo matemáticas abstractas. Como ingeniero de software, los campos vectoriales aparecen en:

- **Motores de videojuegos** (Unity, Unreal): las integrales de línea calculan trayectorias y colisiones.
- **Simuladores de fluidos**: el Teorema de Green calcula circulación en fluidos 2D.
- **Sistemas de partículas**: los campos conservativos modelan gravedad, resortes y fuerzas eléctricas.
- **IA geométrica**: los campos vectoriales procesan nubes de puntos 3D.

---

## 💭 Reflexión personal

Este parcial fue un reto interesante porque combinó dos mundos que normalmente se ven separados: las matemáticas y la programación. Al principio los teoremas de Green y Stokes se ven complicados en el papel, pero cuando los programas en Python y ves que el resultado numérico coincide exactamente con el analítico, todo hace más sentido.

Lo más difícil fue entender el Teorema de Stokes en 3D, especialmente la elección de la superficie S y la dirección del vector normal. Una vez que lo visualicé en la figura 3D, se volvió mucho más claro.

Lo que más me sorprendió fue que los campos conservativos permiten calcular el trabajo sin importar el camino, solo evaluando la función potencial en dos puntos. Eso tiene aplicaciones directas en cualquier simulador físico.

---

## 📦 Dependencias

```
numpy>=1.24.0
scipy>=1.10.0
matplotlib>=3.7.0
pytest>=7.0.0
```

---

*Universidad CIAF — Pereira, Risaralda, Colombia — 2026*
