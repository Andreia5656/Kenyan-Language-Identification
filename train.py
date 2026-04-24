from __future__ import annotations

import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MPL_CONFIG_DIR = ROOT / ".mplconfig"
MPL_CONFIG_DIR.mkdir(exist_ok=True)
os.environ["MPLCONFIGDIR"] = str(MPL_CONFIG_DIR)

import joblib
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    f1_score,
    precision_score,
    recall_score,
)
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import Pipeline
from sklearn.svm import LinearSVC

from database import load_samples_dataframe
from preprocessing import preprocess_text

MODEL_DIR = ROOT / "models"
OUTPUT_DIR = ROOT / "outputs"
MODEL_PATH = MODEL_DIR / "language_identifier.joblib"
METRICS_PATH = OUTPUT_DIR / "model_comparison.csv"
REPORT_PATH = OUTPUT_DIR / "best_model_classification_report.txt"
CONFUSION_MATRIX_PATH = OUTPUT_DIR / "confusion_matrix.csv"


def build_models() -> dict[str, Pipeline]:
    vectorizer = TfidfVectorizer(analyzer="char", ngram_range=(2, 5), min_df=1)
    return {
        "Naive Bayes": Pipeline(
            [
                ("tfidf", vectorizer),
                ("classifier", MultinomialNB()),
            ]
        ),
        "Logistic Regression": Pipeline(
            [
                ("tfidf", vectorizer),
                ("classifier", LogisticRegression(max_iter=2000)),
            ]
        ),
        "Linear SVM": Pipeline(
            [
                ("tfidf", vectorizer),
                ("classifier", LinearSVC()),
            ]
        ),
    }


def save_confusion_matrix(y_true: pd.Series, y_pred: list[str], labels: list[str]) -> None:
    matrix = confusion_matrix(y_true, y_pred, labels=labels)
    matrix_df = pd.DataFrame(matrix, index=labels, columns=labels)
    matrix_df.to_csv(CONFUSION_MATRIX_PATH)


def main() -> None:
    MODEL_DIR.mkdir(exist_ok=True)
    OUTPUT_DIR.mkdir(exist_ok=True)

    data = load_samples_dataframe()
    data["language"] = data["language"].astype(str).str.strip()
    data["clean_text"] = data["text"].astype(str).apply(preprocess_text)

    x_train, x_test, y_train, y_test = train_test_split(
        data["clean_text"],
        data["language"],
        test_size=0.25,
        random_state=42,
        stratify=data["language"],
    )

    models = build_models()
    metrics_rows: list[dict[str, float | str]] = []
    best_name = ""
    best_model: Pipeline | None = None
    best_predictions: list[str] = []
    best_f1 = -1.0

    for name, model in models.items():
        model.fit(x_train, y_train)
        predictions = model.predict(x_test)

        weighted_precision = precision_score(y_test, predictions, average="weighted")
        weighted_recall = recall_score(y_test, predictions, average="weighted")
        weighted_f1 = f1_score(y_test, predictions, average="weighted")
        accuracy = accuracy_score(y_test, predictions)

        metrics_rows.append(
            {
                "model": name,
                "accuracy": round(accuracy, 4),
                "precision": round(weighted_precision, 4),
                "recall": round(weighted_recall, 4),
                "f1_score": round(weighted_f1, 4),
            }
        )

        if weighted_f1 > best_f1:
            best_f1 = weighted_f1
            best_name = name
            best_model = model
            best_predictions = predictions.tolist()

    metrics_df = pd.DataFrame(metrics_rows).sort_values(by="f1_score", ascending=False)
    metrics_df.to_csv(METRICS_PATH, index=False)

    assert best_model is not None
    joblib.dump(best_model, MODEL_PATH)

    labels = sorted(data["language"].unique().tolist())
    report = classification_report(y_test, best_predictions)
    REPORT_PATH.write_text(
        f"Best model: {best_name}\n\n{report}",
        encoding="utf-8",
    )
    save_confusion_matrix(y_test, best_predictions, labels)

    print(f"Training complete. Best model: {best_name}")
    print(metrics_df.to_string(index=False))
    print(f"Saved model to: {MODEL_PATH}")
    print(f"Saved metrics to: {METRICS_PATH}")
    print(f"Saved classification report to: {REPORT_PATH}")
    print(f"Saved confusion matrix to: {CONFUSION_MATRIX_PATH}")


if __name__ == "__main__":
    main()
