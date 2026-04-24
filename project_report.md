# Project Report

## Title

Language Identification System for Short Text in Swahili, English, Sheng, and Luo

## 1. Introduction

This project builds a Natural Language Processing system that identifies the language of a short text message. The system focuses on four language classes that are common in the Kenyan context:

- Swahili
- English
- Sheng
- Luo

The aim is to support real-world tasks such as chatbot routing, social media monitoring, and digital assistants that receive short and informal user text.

## 2. Objective

The objective of this project is to create a system that:

- accepts a short text input from a user
- predicts the language automatically
- displays the output through a simple interface

## 3. Rubric Alignment

This project was organized to match the marking criteria directly:

- Data Collection: balanced dataset, relevant samples, enough examples per class
- Data Labelling: consistent language labels for all records
- Preprocessing: lowercasing, punctuation removal, spacing cleanup, token-based Sheng normalization
- Feature Extraction: TF-IDF with character n-grams
- Model Training: at least two models trained and compared
- Model Evaluation: accuracy, precision, recall, F1-score, confusion matrix
- Deployment: working Streamlit interface with text input and prediction output

## 4. Data Collection

The project uses a balanced dataset of short text samples. The starter dataset contains:

- 40 Swahili samples
- 40 English samples
- 40 Sheng samples
- 40 Luo samples

This gives a total of 160 short text samples. The balanced structure is important because it prevents the model from favoring one language more than the others during training.

The samples were prepared in CSV format and then imported into a MySQL database table called `language_samples`. The project therefore keeps the final working data in MySQL, which is better aligned with a proper database-backed system.

## 5. Data Labelling

Each record is labeled with one correct language. The main fields used are:

- `text_sample`
- `language_label`

Example records:

```text
text_sample: Ninakupenda sana | language_label: Swahili
text_sample: Wacha tuende base | language_label: Sheng
text_sample: An gi tich matek | language_label: Luo
text_sample: We are meeting after class | language_label: English
```

The labels are consistent across all records, which is important because inconsistent labels reduce model quality.

## 6. Preprocessing

Before training, the text passes through a preprocessing function. The following steps are applied:

- lowercasing all text
- removing punctuation
- removing extra spaces
- simple token-level normalization of common Sheng slang terms

Examples of Sheng normalization include:

- `doo` becomes `pesa`
- `msee` becomes `mtu`
- `mat` becomes `matatu`

These steps help reduce noise and make similar words easier for the model to learn.

## 7. Feature Extraction

The system uses TF-IDF with character n-grams from 2 to 5 characters.

This method was chosen because language identification works well with character-level patterns. Character n-grams capture:

- spelling style
- prefixes and suffixes
- short word fragments
- orthographic differences between languages

This is especially useful for short text and informal writing such as Sheng.

## 8. Model Training

Three machine learning models were trained and compared:

- Naive Bayes
- Logistic Regression
- Linear SVM

All models use the same cleaned data and the same TF-IDF character n-gram features, which makes the comparison fair.

The training data is loaded from MySQL, then split into training and testing sets using stratified sampling. Stratified sampling ensures that each language keeps the same class proportion in both train and test data.

## 9. Model Evaluation

The system is evaluated using the required metrics:

- Accuracy
- Precision
- Recall
- F1-score
- Confusion Matrix

The evaluation results saved by the system include:

- `outputs/model_comparison.csv`
- `outputs/best_model_classification_report.txt`
- `outputs/confusion_matrix.csv`

Current recorded results:

| Model | Accuracy | Precision | Recall | F1-score |
|---|---:|---:|---:|---:|
| Naive Bayes | 0.8750 | 0.9058 | 0.8750 | 0.8631 |
| Logistic Regression | 0.8750 | 0.9058 | 0.8750 | 0.8631 |
| Linear SVM | 0.8750 | 0.9058 | 0.8750 | 0.8631 |

The confusion matrix shows that Sheng is the hardest class among the four because it shares vocabulary with Swahili and English. This is a realistic challenge in Kenyan short text.

## 10. Deployment

The deployed interface is built with Streamlit. The app allows a user to:

- type a short message
- click a prediction button
- see the predicted language

The application can also display:

- model comparison results
- the confusion matrix table

The app can log user predictions into the MySQL `prediction_logs` table, which makes the system more complete from a database point of view.

## 11. Database Design

The project uses MySQL with two main tables:

### `language_samples`

- stores labeled training samples
- used when training the machine learning model

### `prediction_logs`

- stores user inputs and predicted outputs
- used to keep a simple history of system usage

This design separates training data from live prediction activity, which is a good practice in system design.

## 12. Challenges

The main challenges in this project are:

- limited data for local Kenyan languages
- noisy and informal short-text spelling
- overlap between Sheng, Swahili, and English
- code-mixing in real conversations

Even with these challenges, the system still performs well because character n-grams are strong features for this kind of task.

## 13. Conclusion

This project successfully implements a short-text language identification system for Swahili, English, Sheng, and Luo. It covers the full workflow expected in the rubric:

- data collection
- data labelling
- preprocessing
- feature extraction
- model training
- model evaluation
- deployment

The final system is practical, easy to demonstrate, and suitable for an undergraduate NLP project.

## 14. Future Improvement

The following improvements can be added later:

- more samples from real social media and public datasets
- more Kenyan local languages
- explicit handling of code-mixed text
- deep learning models such as LSTM or BERT
- online deployment for public access
