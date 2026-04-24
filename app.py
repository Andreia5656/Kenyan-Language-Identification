from __future__ import annotations

import sys
from pathlib import Path

import pandas as pd
import streamlit as st


ROOT = Path(__file__).resolve().parent
SRC_DIR = ROOT / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from predict import predict_language

OUTPUTS_DIR = ROOT / "outputs"
METRICS_PATH = OUTPUTS_DIR / "model_comparison.csv"
CONFUSION_MATRIX_PATH = OUTPUTS_DIR / "confusion_matrix.csv"

st.set_page_config(page_title="Kenyan Language Identifier", layout="centered")

st.title("Kenyan Short Text Language Identifier")
st.write(
    "Enter a short message and the system will predict whether it is written in "
    "Swahili, English, Sheng, or Luo."
)
st.caption("This version uses a MySQL-backed dataset and can log predictions to MySQL.")

with st.expander("Project Summary"):
    st.write("Target languages: Swahili, English, Sheng, and Luo")
    st.write("Dataset size: 160 short text samples")
    st.write("Balanced classes: 40 samples per language")
    st.write("Features used: TF-IDF character n-grams (2 to 5)")
    st.write("Models compared: Naive Bayes, Logistic Regression, Linear SVM")

sample_text = st.text_area(
    "Input text",
    placeholder="Example: Wacha tuende base",
    height=140,
)

if st.button("Predict Language", type="primary"):
    if not sample_text.strip():
        st.warning("Please enter some text before predicting.")
    else:
        try:
            prediction = predict_language(sample_text)
            st.success(f"Predicted language: {prediction}")
        except FileNotFoundError as error:
            st.error(str(error))
            st.info("Train the model first with: python3 src/train.py")
        except Exception as error:
            st.error(f"MySQL or model error: {error}")
            st.info("Check your `.env` MySQL settings, run `python3 src/seed_db.py`, then retrain.")

if METRICS_PATH.exists():
    st.markdown("### Model Comparison")
    metrics_df = pd.read_csv(METRICS_PATH)
    st.dataframe(metrics_df, use_container_width=True, hide_index=True)

if CONFUSION_MATRIX_PATH.exists():
    st.markdown("### Confusion Matrix")
    confusion_df = pd.read_csv(CONFUSION_MATRIX_PATH, index_col=0)
    st.dataframe(confusion_df, use_container_width=True)

st.markdown("### Example inputs")
st.code("Niko soko leo", language="text")
st.code("Wacha tuende base", language="text")
st.code("An gi tich matek", language="text")
st.code("We are meeting after class", language="text")
