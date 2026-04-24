from __future__ import annotations

from pathlib import Path

import joblib

from database import log_prediction
from preprocessing import preprocess_text


ROOT = Path(__file__).resolve().parent.parent
MODEL_PATH = ROOT / "models" / "language_identifier.joblib"


def load_model():
    if not MODEL_PATH.exists():
        raise FileNotFoundError(
            "Trained model not found. Run `python3 src/train.py` before making predictions."
        )
    return joblib.load(MODEL_PATH)


def predict_language(text: str) -> str:
    model = load_model()
    cleaned_text = preprocess_text(text)
    prediction = str(model.predict([cleaned_text])[0])
    try:
        log_prediction(text, prediction)
    except Exception:
        pass
    return prediction
