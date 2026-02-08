import os
import joblib
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import recall_score

DATA_PATH = "data/base.xlsx"
MODEL_PATH = "app/model/model.joblib"


def train_model():
    # -----------------------------
    # 1. Carregar dados
    # -----------------------------
    df = pd.read_excel(DATA_PATH)

    # -----------------------------
    # 2. Target
    # -----------------------------
    y = df["Defas"]

    # -----------------------------
    # 3. Features NUMÉRICAS apenas
    # -----------------------------
    X = df.drop(columns=["Defas"])
    X = X.select_dtypes(include=["int64", "float64"])

    # -----------------------------
    # 4. Split
    # -----------------------------
    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42
    )

    # -----------------------------
    # 5. Scaler
    # -----------------------------
    scaler = StandardScaler()

    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)

    # -----------------------------
    # 6. Modelo
    # -----------------------------
    model = RandomForestClassifier(
        n_estimators=200,
        random_state=42,
        class_weight="balanced"
    )

    model.fit(X_train_scaled, y_train)

    # -----------------------------
    # 7. Avaliação
    # -----------------------------
    y_pred = model.predict(X_test_scaled)

    recall = recall_score(
        y_test,
        y_pred,
        average="macro"
    )

    print(f"Recall (classe risco): {recall:.3f}")

    # -----------------------------
    # 8. Persistência
    # -----------------------------
    os.makedirs(os.path.dirname(MODEL_PATH), exist_ok=True)

    joblib.dump(
        {
            "model": model,
            "scaler": scaler,
            "features": X.columns.tolist()
        },
        MODEL_PATH
    )

    print(f"Modelo salvo em: {MODEL_PATH}")


if __name__ == "__main__":
    train_model()
