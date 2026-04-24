# Presentation Script

## Opening

Good day. My project is called Language Identification System for Short Text in Swahili, English, Sheng, and Luo.

The aim of this project is to build a system that can accept a short text and automatically predict its language.

## Problem

In Kenya, many people use short informal messages in different languages, especially on social media, chats, and SMS. This creates a challenge for NLP systems because the text is short, noisy, and sometimes mixed.

## Data

For this project, I prepared a balanced dataset with 160 samples in total. Each language has 40 samples. The four language classes are Swahili, English, Sheng, and Luo.

The data is finally stored in MySQL, and the labels are kept consistent for all samples.

## Preprocessing

Before training the model, I cleaned the data by converting text to lowercase, removing punctuation, removing extra spaces, and normalizing some common Sheng slang words.

## Features

For feature extraction, I used TF-IDF with character n-grams from 2 to 5. I chose this because character patterns are very effective for short text language identification.

## Models

I trained and compared three models:

- Naive Bayes
- Logistic Regression
- Linear SVM

## Evaluation

I evaluated the models using accuracy, precision, recall, F1-score, and confusion matrix.

The current results show that the models perform well, with an accuracy of 87.5 percent on the current dataset.

## Deployment

I deployed the system using Streamlit. The user enters a short text, clicks the prediction button, and the system displays the predicted language. The system can also log prediction activity into MySQL.

## Demo

Now I will demonstrate the system using sample texts:

- Niko soko leo
- Wacha tuende base
- An gi tich matek
- We are meeting after class

## Closing

In conclusion, this project shows a complete NLP workflow from data preparation to deployment. It can be improved further by adding more local languages, more real data, and code-mixed text handling.
