# Language Identification System for Short Text

This project implements a short-text language identification system for:

- Swahili
- English
- Sheng
- Luo

It includes:

- A MySQL database for storing language samples and prediction logs
- Text preprocessing for noisy short text
- Feature extraction with TF-IDF character n-grams
- Multiple machine learning models for comparison
- Evaluation reports and confusion matrix output
- A simple Streamlit web app for prediction

## Project Structure

```text
.
├── app.py
├── .env.example
├── requirements.txt
├── data
│   └── language_samples.csv
├── models
├── outputs
├── report
│   └── project_report.md
├── sql
│   └── schema.sql
└── src
    ├── database.py
    ├── predict.py
    ├── preprocessing.py
    ├── seed_db.py
    └── train.py
```

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Create a `.env` file based on `.env.example` and enter your MySQL credentials.

## Prepare the MySQL Database

1. Create the database and tables using [schema.sql](/Users/art/Documents/Codex/2026-04-23-csc423-special-topics-nlp-term-project/sql/schema.sql), or run:

```bash
python3 src/seed_db.py
```

2. The script will create:

- `language_samples` for training data
- `prediction_logs` for app prediction history

3. It will also import the starter dataset from `data/language_samples.csv` into MySQL.

## Train the Models

```bash
python3 src/train.py
```

This command will:

- load labeled text samples from MySQL
- preprocess the dataset
- train Naive Bayes, Logistic Regression, and Linear SVM models
- compare them using accuracy, precision, recall, and F1-score
- save the best model to `models/language_identifier.joblib`
- save metrics to `outputs/model_comparison.csv`
- save a confusion matrix table to `outputs/confusion_matrix.csv`

## Run the Demo App

```bash
streamlit run app.py
```

## Notes

- The included CSV file is now only used as a starter import source for MySQL seeding.
- For higher accuracy in a final submission, expand the dataset with more real-world samples from trusted sources.
- Character n-grams are especially useful for short multilingual texts and slang-heavy text such as Sheng.
