import pandas as pd


def preprocess_features(df):
    drop_cols = [
        "RA",
        "Nome",
        "Defas",
        "risco_defasagem",
        "Destaque IEG",
        "Destaque IDA",
        "Destaque IPV"
    ]

    X = df.drop(columns=drop_cols, errors="ignore")

    X = X.fillna(0)

    X = pd.get_dummies(X, drop_first=True)

    return X
