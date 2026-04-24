# Presentation Outline

## Slide 1: Title

Language Identification System for Short Text in Swahili, English, Sheng, and Luo

## Slide 2: Problem Statement

- Short text in Kenya is often multilingual and informal.
- Traditional NLP systems struggle with low-resource and slang-heavy language.
- Automatic language identification helps chatbots, moderation systems, and digital assistants.

## Slide 3: Project Objective

- Accept a short text input
- Predict the language automatically
- Display the predicted language to the user

## Slide 4: Target Languages

- Swahili
- English
- Sheng
- Luo

## Slide 5: Dataset

- Balanced labeled dataset
- 40 samples per language
- 160 total short text samples
- Imported into MySQL database

## Slide 6: Preprocessing

- Lowercasing
- Removing punctuation
- Removing extra spaces
- Normalizing selected Sheng slang words
- Example: `doo` becomes `pesa`

## Slide 7: Feature Extraction

- TF-IDF
- Character n-grams from 2 to 5
- Good for short and noisy text

## Slide 8: Models Compared

- Naive Bayes
- Logistic Regression
- Linear SVM

## Slide 9: Evaluation Metrics

- Accuracy
- Precision
- Recall
- F1-score
- Confusion matrix

## Slide 10: Deployment

- Streamlit web app
- User enters text
- System returns predicted language
- Predictions can be logged in MySQL

## Slide 11: Sample Inputs

- `Niko soko leo` -> Swahili
- `Wacha tuende base` -> Sheng
- `An gi tich matek` -> Luo

## Slide 12: Challenges and Future Work

- Limited local-language datasets
- Code-mixed text is harder to classify
- Future work: add more local languages
- Future work: expand real-world dataset
- Future work: test deep learning models

## Slide 13: Conclusion

- The project demonstrates a complete NLP workflow
- It supports multilingual Kenyan short-text classification
- It can be extended for better accuracy and broader use
