# Lab 01 – Sentiment Analysis Using Traditional Machine Learning

## Objective
Practise basic NLP tasks: text preprocessing, Bag of Words representation, and training traditional machine learning models to classify sentences as positive or negative.

## Dataset
[Sentiment Labelled Sentences](https://archive.ics.uci.edu/dataset/331/sentiment+labelled+sentences) (UCI): 3,000 sentences from Amazon, IMDb and Yelp reviews, 1,500 positive and 1,500 negative.
Citation: Kotzias et al., "From Group to Individual Labels using Deep Features", KDD 2015.

## What I did
1. Loaded and combined the three review files.
2. Preprocessed the text: lowercase, removed punctuation, numbers and extra whitespace.
3. Explored the data and compared the most frequent words in positive and negative reviews.
4. Split the data 80/20 (stratified).
5. Created Bag of Words features with `CountVectorizer`, fitted on the training data only to avoid data leakage.
6. Trained Logistic Regression, Linear SVM and Multinomial Naive Bayes.
7. Evaluated with accuracy, precision, recall, F1 and a confusion matrix.
8. Tested the best model on new sentences.

## Results

| Model | Accuracy | F1-score |
|-------|----------|----------|
| **Logistic Regression** | **0.822** | **0.827** |
| Naive Bayes | 0.812 | 0.814 |
| Linear SVM | 0.810 | 0.818 |

![Most frequent words](screenshots/word_frequency_charts.png)

![Confusion matrix](screenshots/confusion_matrix.png)

The model classified 4 of 5 new sentences correctly. It failed on "Not bad at all." because Bag of Words ignores word order, so it cannot handle negation.

## How to run
Open `notebook/lab01_sentiment.ipynb` in Jupyter Notebook and run all cells. The data is included in `notebook/data/`, and the first cells can also download it again.

## Files
- `notebook/lab01_sentiment.ipynb` – full notebook with outputs
- `notebook/data/` – the dataset
- `screenshots/` – result plots
