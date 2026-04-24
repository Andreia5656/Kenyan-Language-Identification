# Defense Notes

## Simple Summary

This project is a language identification system. It takes a short text and predicts whether the text is written in Swahili, English, Sheng, or Luo.

## Why I Chose These Languages

I chose these languages because they are common in Kenya and are often used in short messages, social media, and informal communication.

## Why the Dataset Must Be Balanced

A balanced dataset means each language has the same number of examples. In this project, each class has 40 samples.

This is important because:

- it reduces bias toward one language
- it makes the model comparison fair
- it improves the reliability of evaluation results

## Why I Used MySQL

I used MySQL because:

- it stores the dataset in a proper database
- it is better than keeping everything only in a flat file
- it allows prediction logs to be stored later
- it makes the project look more like a real system

## Why I Used Preprocessing

Preprocessing removes noise from text before training.

I used:

- lowercasing
- punctuation removal
- extra space removal
- simple Sheng normalization

This helps the model focus on meaningful text patterns.

## Why I Used TF-IDF Character n-grams

I used TF-IDF character n-grams because they work very well for language identification.

They are useful because:

- short texts have few words
- character patterns show language style clearly
- they handle spelling variation better than word-only features
- they work well for informal text like Sheng

## Why I Trained More Than One Model

The rubric asks for at least two models, so I trained three:

- Naive Bayes
- Logistic Regression
- Linear SVM

This helps compare performance and choose the best model fairly.

## Why I Used These Evaluation Metrics

I used:

- Accuracy to measure overall correctness
- Precision to measure how correct the predictions are
- Recall to measure how many true examples are found
- F1-score to balance precision and recall
- Confusion matrix to show which languages are confused with others

## Why Sheng Is Harder

Sheng is harder because it mixes vocabulary from Swahili and English. Because of that, some Sheng samples can look similar to the other two languages.

## Questions You May Be Asked

### What is language identification?

It is the task of automatically detecting which language a text belongs to.

### Why did you use character n-grams instead of only words?

Because short text may have very few words, but character patterns still carry strong language information.

### Why did you use MySQL if the dataset started in CSV?

The CSV was used only as starter input. The working system stores the final data in MySQL, which is better for structured storage and logging.

### Why compare different models?

To see which model performs best and to satisfy the project requirement of model comparison.

### What does the confusion matrix show?

It shows how many samples were predicted correctly and where the model confused one language with another.

### What is the main limitation of your system?

The dataset is still small, and real-world code-mixed text can be harder than the starter samples.

### How can the project be improved?

- add more real data
- add more local languages
- handle code-mixed text directly
- use deep learning models

## One-Minute Answer If Asked To Summarize The Whole Project

My project is a language identification system for short Kenyan text. It predicts whether a message is written in Swahili, English, Sheng, or Luo. I stored the data in MySQL, cleaned the text using preprocessing, extracted TF-IDF character n-gram features, and trained three machine learning models: Naive Bayes, Logistic Regression, and Linear SVM. I evaluated the models using accuracy, precision, recall, F1-score, and a confusion matrix, then deployed the system with Streamlit so a user can enter text and see the predicted language.
