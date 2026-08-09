from pathlib import Path
import joblib
import numpy as np

MODEL_PATH = Path(__file__).resolve().parents[1] / "models" / "anomaly_model.pkl"

if not MODEL_PATH.exists():
    raise FileNotFoundError("Run: python models/train_model.py")

model = joblib.load(MODEL_PATH)

def detect_anomaly(request_count: int) -> dict:
    request_count = int(request_count)
    prediction = int(model.predict(np.array([[request_count]]))[0])
    is_anomaly = prediction == -1
    risk_score = min(100, round(request_count / 60 * 100))
    return {
        "is_anomaly": is_anomaly,
        "risk_score": risk_score,
        "prediction": prediction,
    }
