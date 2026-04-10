"""
data_utils.py — Funciones de carga y transformación de datos de La Liga.
Fuente: football-data.co.uk (datos públicos y gratuitos, sin datos personales).
"""

import os
import requests
import pandas as pd
import numpy as np

# Temporadas disponibles en football-data.co.uk
TEMPORADAS = {
    "2021/22": "https://www.football-data.co.uk/mmz4281/2122/SP1.csv",
    "2022/23": "https://www.football-data.co.uk/mmz4281/2223/SP1.csv",
    "2023/24": "https://www.football-data.co.uk/mmz4281/2324/SP1.csv",
}

RAW_DIR = os.path.join(os.path.dirname(__file__), "..", "data", "raw")


def descargar_datos(temporadas: dict = TEMPORADAS, force: bool = False) -> dict:
    """
    Descarga los CSVs de La Liga desde football-data.co.uk y los guarda en data/raw/.
    Devuelve un dict {temporada: DataFrame}.
    """
    os.makedirs(RAW_DIR, exist_ok=True)
    dataframes = {}

    for temporada, url in temporadas.items():
        filename = f"laliga_{temporada.replace('/', '-')}.csv"
        filepath = os.path.join(RAW_DIR, filename)

        if not os.path.exists(filepath) or force:
            print(f"Descargando {temporada}...")
            response = requests.get(url, timeout=30)
            response.raise_for_status()
            with open(filepath, "wb") as f:
                f.write(response.content)
            print(f"  Guardado en {filepath}")
        else:
            print(f"Cargando desde caché: {filename}")

        df = pd.read_csv(filepath, encoding="latin-1")
        df["Temporada"] = temporada
        dataframes[temporada] = df

    return dataframes


def combinar_temporadas(dataframes: dict) -> pd.DataFrame:
    """Combina todos los DataFrames de temporadas en uno solo."""
    columnas_clave = [
        "Div", "Date", "HomeTeam", "AwayTeam",
        "FTHG", "FTAG", "FTR",       # Goles y resultado final
        "HTHG", "HTAG", "HTR",       # Goles y resultado medio tiempo
        "HS", "AS",                   # Tiros
        "HST", "AST",                 # Tiros a puerta
        "Temporada"
    ]
    dfs = []
    for temporada, df in dataframes.items():
        cols_disponibles = [c for c in columnas_clave if c in df.columns]
        dfs.append(df[cols_disponibles].copy())

    combined = pd.concat(dfs, ignore_index=True)
    combined["Date"] = pd.to_datetime(combined["Date"], dayfirst=True, errors="coerce")
    combined = combined.dropna(subset=["HomeTeam", "AwayTeam", "FTHG", "FTAG", "FTR"])
    return combined


def calcular_estadisticas_equipo(df: pd.DataFrame) -> pd.DataFrame:
    """
    Calcula estadísticas acumuladas por equipo en todos los partidos disponibles.
    Devuelve un DataFrame con una fila por equipo.
    """
    equipos = sorted(set(df["HomeTeam"].unique()) | set(df["AwayTeam"].unique()))
    registros = []

    for equipo in equipos:
        local    = df[df["HomeTeam"] == equipo]
        visitante = df[df["AwayTeam"] == equipo]

        pj = len(local) + len(visitante)
        gf = local["FTHG"].sum() + visitante["FTAG"].sum()
        gc = local["FTAG"].sum() + visitante["FTHG"].sum()

        # Victoria local = H, empate = D, victoria visitante = A
        vl = (local["FTR"] == "H").sum()
        el = (local["FTR"] == "D").sum()
        dl = (local["FTR"] == "A").sum()
        vv = (visitante["FTR"] == "A").sum()
        ev = (visitante["FTR"] == "D").sum()
        dv = (visitante["FTR"] == "H").sum()

        victorias = vl + vv
        empates   = el + ev
        derrotas  = dl + dv
        puntos    = victorias * 3 + empates

        registros.append({
            "Equipo":    equipo,
            "PJ":        pj,
            "V":         victorias,
            "E":         empates,
            "D":         derrotas,
            "GF":        gf,
            "GC":        gc,
            "DG":        gf - gc,
            "Pts":       puntos,
        })

    stats = pd.DataFrame(registros)
    stats = stats.sort_values("Pts", ascending=False).reset_index(drop=True)
    stats.index += 1  # Posición empieza en 1
    return stats


def calcular_clasificacion_por_temporada(df: pd.DataFrame) -> pd.DataFrame:
    """Devuelve la clasificación final de cada temporada."""
    resultados = []
    for temporada in df["Temporada"].unique():
        df_t = df[df["Temporada"] == temporada]
        stats = calcular_estadisticas_equipo(df_t).copy()
        stats["Temporada"] = temporada
        stats["Posicion"] = range(1, len(stats) + 1)
        resultados.append(stats)
    return pd.concat(resultados, ignore_index=True)
