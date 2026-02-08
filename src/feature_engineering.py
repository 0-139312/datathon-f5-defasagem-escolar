import numpy as np


def add_engineered_features(df):
    df = df.copy()

    if "Idade 22" in df.columns and "Fase" in df.columns:
        df["idade_acima_fase_ideal"] = np.where(
            df["Idade 22"] > (df["Fase"] + 6),
            1,
            0
        )

    notas = [c for c in ["Matem", "Portug", "Inglês"] if c in df.columns]
    if notas:
        df["media_desempenho"] = df[notas].mean(axis=1)

    if "Nº Av" in df.columns:
        df["avaliacoes_multiplas"] = np.where(
            df["Nº Av"] > 1,
            1,
            0
        )

    return df
