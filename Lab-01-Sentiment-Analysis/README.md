
# Lab 01 – Sentiment Analysis Using Traditional Machine Learning

## 1. Objective

The objective of this laboratory session was to practise basic Natural Language Processing (NLP) techniques and implement sentiment classification using traditional machine learning models.

## 2. Technologies and Libraries Used

- Python
- Jupyter Notebook
- Visual Studio Code
- Pandas
- NumPy
- NLTK
- Scikit-learn
- Matplotlib
- Seaborn

## 3. Dataset Description

The UCI Sentiment Labelled Sentences dataset was used for this laboratory activity. It contains labelled reviews from three different sources:

- Amazon – Product reviews
- IMDb – Movie reviews
- Yelp – Restaurant and business reviews

The combined dataset contains 3,000 reviews, consisting of 1,500 positive and 1,500 negative reviews.

Sentiment labels:

- 0 – Negative
- 1 – Positive

**Dataset source:** [UCI Machine Learning Repository – Sentiment Labelled Sentences](https://archive.ics.uci.edu/dataset/331/sentiment+labelled+sentences)

## 4. Tasks and Implementation

| Task | Implementation |
|---|---|
| 1. Dataset loading | Loaded, combined and validated the three datasets. |
| 2. Text preprocessing | Converted text to lowercase, removed unnecessary characters and punctuation, removed extra whitespace and created a cleaned text column. |
| 3. Exploratory data analysis | Examined sentiment distribution, review examples and frequently occurring words. |
| 4. Dataset splitting | Applied an 80:20 stratified training and testing split. |
| 5. Bag of Words | Converted review text into numerical features using CountVectorizer. |
| 6. Model training | Trained Logistic Regression and Linear SVM classifiers. |
| 7. Model evaluation | Evaluated both models using accuracy, precision, recall, F1-score and confusion matrices. |
| 8. Sentiment prediction | Tested both models using new sentences and developed a reusable prediction function. |

The complete implementation, code, explanations and outputs are available in the following notebook:

[View Lab 01 Jupyter Notebook](notebooks/Lab_01_Sentiment_Analysis.ipynb)

## 5. Results and Evidence

### 5.1 Sentiment Distribution

The dataset contained an equal number of positive and negative reviews, indicating a balanced sentiment distribution.

![Sentiment Distribution](screenshots/sentiment_distribution.png)

### 5.2 Word Frequency Analysis

Positive reviews frequently contained words such as "great", "good", "best" and "excellent", while negative reviews frequently contained words such as "not", "bad" and "no".

![Positive and Negative Word Frequencies](screenshots/positive_negative_word_frequencies.png)

### 5.3 Dataset Splitting and Feature Representation

| Description | Result |
|---|---:|
| Total reviews | 3,000 |
| Training reviews | 2,400 |
| Testing reviews | 600 |
| Vocabulary size | 4,731 |
| Training feature matrix | (2400, 4731) |
| Testing feature matrix | (600, 4731) |

The vocabulary was learned exclusively from the training data to prevent data leakage during vectorisation.

### 5.4 Model Evaluation

| Model | Accuracy | Precision | Recall | F1-score |
|---|---:|---:|---:|---:|
| Logistic Regression | 81.00% | 79.43% | 83.67% | 81.49% |
| Linear SVM | 81.67% | 79.87% | 84.67% | 82.20% |

Precision, recall and F1-score in this table refer to the positive sentiment class.

Linear SVM achieved slightly higher scores across all four evaluation metrics.

### 5.5 Confusion Matrices

Logistic Regression correctly classified 486 out of 600 testing reviews, while Linear SVM correctly classified 490 reviews.

![Confusion Matrices](screenshots/confusion_matrices.png)

### 5.6 Model Performance Comparison

![Model Performance Comparison](screenshots/model_performance_comparison.png)

### 5.7 Testing with New Sentences

Both models produced identical predictions for the ten new test sentences. All six sentences expressing clearly positive or negative sentiments were correctly classified.

However, both models incorrectly classified the sentence containing "not bad at all" as negative and failed to recognise the implicit dissatisfaction expressed in "I expected better quality for the price". The mixed-sentiment sentence was classified as positive by both models.

These results highlight the limitations of the Bag of Words representation in capturing contextual meaning.

The detailed prediction results are available in Section 8 of the Jupyter Notebook.

## 6. Challenges and Resolutions

During exploratory data analysis, unusually high frequencies of numeric tokens (0 and 1) were identified in negative reviews.

Further investigation revealed that the default quotation handling in the Pandas `read_csv()` function caused some reviews and their sentiment labels to be incorrectly combined.

This issue was resolved by disabling automatic quotation handling using `csv.QUOTE_NONE`. The datasets were then reloaded and the analysis was repeated.

**Before correction – Troubleshooting evidence only:**

[View the word frequency visualisation before correction](screenshots/troubleshooting/word_frequencies_BEFORE_correction.png.png)

The corrected visualisation is presented in Section 5.2. The pre-correction visualisation is retained solely as evidence of the troubleshooting process and does not represent the final analysis results.

## 7. Observations

- The balanced dataset supported an equal representation of positive and negative sentiments.
- Stratified sampling preserved the sentiment distribution in both training and testing sets.
- Linear SVM achieved marginally better performance than Logistic Regression on the testing dataset.
- Both models demonstrated higher recall for positive reviews than negative reviews.
- Bag of Words provided an effective numerical representation of text but did not preserve word order or contextual relationships.
- Testing with new sentences highlighted limitations in handling negation and implicit sentiment.
- Data validation was essential for identifying and resolving unexpected data-loading issues.

## 8. Learning Outcomes

Through this laboratory session, I gained practical experience in:

- Loading, combining and validating text datasets.
- Performing basic NLP text preprocessing.
- Conducting exploratory text data analysis.
- Applying stratified training and testing splits.
- Implementing Bag of Words feature extraction.
- Training traditional machine learning classifiers.
- Evaluating and comparing classification models.
- Developing a reusable sentiment prediction function.
- Identifying and resolving data quality issues.
- Understanding the limitations of traditional sentiment classification techniques.

## 9. Conclusion

This laboratory session successfully demonstrated sentiment analysis using traditional machine learning techniques.

Both models achieved over 80% accuracy, with Linear SVM obtaining the highest accuracy of 81.67%.

Although the models demonstrated effective sentiment classification, their limitations in understanding contextual meaning highlight the potential benefits of more advanced text representation techniques and contextual language models.

## 10. References

- UCI Machine Learning Repository. [Sentiment Labelled Sentences Dataset](https://archive.ics.uci.edu/dataset/331/sentiment+labelled+sentences).
- Scikit-learn. [Official Documentation](https://scikit-learn.org/stable/).
- Pandas. [Official Documentation](https://pandas.pydata.org/docs/).
