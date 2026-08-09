from pathlib import Path
import joblib
import pandas as pd
from sklearn.ensemble import IsolationForest

MODEL_PATH = Path(__file__).resolve().parent / "anomaly_model.pkl"

training_data = pd.DataFrame({
    "request_count": [3, 4, 5, 6, 7, 8, 5, 6, 4, 7, 50, 55, 60]
})

model = IsolationForest(
    n_estimators=150,
    contamination=0.15,
    random_state=42
)
model.fit(training_data[["request_count"]])
joblib.dump(model, MODEL_PATH)
print(f"Model saved to {MODEL_PATH}")
