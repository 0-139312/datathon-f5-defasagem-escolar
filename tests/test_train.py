import os
import joblib

def test_model_artifact_exists():
    assert os.path.exists("app/model/model.joblib")

def test_model_artifact_content():
    data = joblib.load("app/model/model.joblib")
    assert "model" in data
    assert "features" in data
