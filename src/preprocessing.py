import pandas as pd


def load_data(path):
    return pd.read_excel(path)


def create_target(df):
    df["risco_defasagem"] = (df["Defas"] < 0).astype(int)
    return df


def select_features(df, feature_cols=None):
    """
    Seleciona as colunas de features.
    Se nenhuma lista for passada, usa o conjunto padrão do projeto.
    """
    if feature_cols is None:
        feature_cols = ["Ano nasc", "IEG", "IDA", "IPV"]

    return df[feature_cols]
