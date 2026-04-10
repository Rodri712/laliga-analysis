# ⚽ La Liga Analysis

![Python](https://img.shields.io/badge/Python-3.9%2B-blue?logo=python&logoColor=white)
![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-orange?logo=jupyter&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-ML-red?logo=scikit-learn&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green)
![Data](https://img.shields.io/badge/Datos-football--data.co.uk-lightgrey)

Proyecto de Data Science sobre equipos de **La Liga española** (temporadas 2021–2024). Incluye análisis exploratorio completo y modelos de machine learning para predicción de resultados y clasificación final.

> Datos 100% públicos y gratuitos — sin datos personales ni información sensible.

---

## Fuente de datos

- **Proveedor:** [football-data.co.uk](https://www.football-data.co.uk/spainm.php) — CSVs gratuitos de resultados de La Liga
- **Temporadas:** 2021/22, 2022/23, 2023/24
- **Campos principales:** equipo local/visitante, goles, resultado, estadísticas de tiro

---

## Estructura del proyecto

```
laliga-analysis/
├── data/
│   ├── raw/          # CSVs originales descargados (no en git)
│   └── processed/    # Datos limpios y transformados (no en git)
├── notebooks/
│   ├── 01_exploratory_analysis.ipynb   # EDA completo
│   └── 02_data_science.ipynb           # Modelos predictivos
├── src/
│   └── data_utils.py   # Funciones de carga y transformación
├── reports/
│   └── figures/        # Gráficas generadas
├── requirements.txt
└── README.md
```

---

## Notebooks

### [01 — Análisis Exploratorio](notebooks/01_exploratory_analysis.ipynb)

Exploración completa de los datos de La Liga en las últimas tres temporadas. Estadísticas por equipo (goles marcados/encajados, puntos, victorias, derrotas), tabla de clasificación visual, comparativa de los mejores equipos y mapa de calor de rendimiento por jornada.

![Clasificación visual](reports/figures/02_clasificacion_puntos.png)

---

### [02 — Data Science y Predicción](notebooks/02_data_science.ipynb)

Modelos de machine learning entrenados con datos históricos de La Liga. Incluye predicción del resultado de un partido (victoria local / empate / victoria visitante) con Random Forest y predicción de la posición final en la tabla con regresión. Comparativa de predicciones vs resultados reales.

![Predicciones vs resultados](reports/figures/06_predicciones_vs_real.png)

---

## Resultados del modelo

| Modelo                       | Métrica       | Valor   |
|------------------------------|---------------|---------|
| Clasificador de partidos     | Accuracy      | ~0.54   |
| Predicción de posición final | R²            | ~0.85   |
| Predicción de posición final | MAE           | ~1.8 posiciones |

*(Valores aproximados — ejecuta los notebooks para resultados exactos)*

---

## Cómo ejecutar

```bash
# Clonar el repositorio
git clone https://github.com/Rodri712/laliga-analysis.git
cd laliga-analysis

# Instalar dependencias
pip install -r requirements.txt

# Abrir Jupyter
jupyter notebook notebooks/
```

Los notebooks descargan los datos automáticamente al ejecutarse (requiere conexión a internet).

---

## Requisitos

Ver [requirements.txt](requirements.txt)

## Licencia

MIT License — datos públicos de football-data.co.uk
