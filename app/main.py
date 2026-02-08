from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import numpy as np

MODEL_PATH = "app/model/model.joblib"

model_data = joblib.load(MODEL_PATH)
model = model_data["model"]
features = model_data["features"]

app = FastAPI(title="Risco de Defasagem Escolar API")


class StudentInput(BaseModel):
    dados: dict


@app.post("/predict")
def predict(input_data: StudentInput):
    x = []

    for feature in features:
        x.append(input_data.dados.get(feature, 0))

    X = np.array(x).reshape(1, -1)

    prediction = model.predict(X)[0]
    probabilities = model.predict_proba(X)[0]

    return {
        "classe_predita": int(prediction),
        "probabilidades": {
            str(cls): float(prob)
            for cls, prob in zip(model.classes_, probabilities)
        }
    }
