import pandas as pd
from src.feature_engineering import add_engineered_features


def test_feature_engineering():
    df = pd.DataFrame({
        "Idade 22": [12],
        "Fase": [5],
        "Matem": [7],
        "Portug": [8],
        "Nº Av": [2]
    })

    df_new = add_engineered_features(df)

    assert "idade_acima_fase_ideal" in df_new.columns
    assert "media_desempenho" in df_new.columns
    assert "avaliacoes_multiplas" in df_new.columns
