import pandas as pd
from src.preprocessing import create_target, select_features

def test_create_target():
    df = pd.DataFrame({"Defas": [-2, -1, 0, 1]})
    df = create_target(df)
    assert "risco_defasagem" in df.columns
    assert df["risco_defasagem"].isnull().sum() == 0

def test_select_features():
    df = pd.DataFrame({
        "Ano nasc": [2005, 2006],
        "IEG": [6.0, 7.0],
        "IDA": [5.0, 6.0],
        "IPV": [7.0, 8.0],
        "Outra": ["x", "y"]
    })
    X = select_features(df)
    assert X.shape[1] == 4
