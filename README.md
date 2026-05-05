Fake Job Posting Detector

A machine learning web application that detects fraudulent job postings using Natural Language Processing and Logistic Regression.
Built for Synent Technologies Data Science Internship — Task 9

Problem Statement :
Every year thousands of job seekers fall victim to fake job postings. These fraudulent listings steal personal information, money, and precious time. This project builds an intelligent system that analyzes job postings and instantly predicts whether they are **Real ✅ or Fake ❌

Dataset:
Source:Kaggle — [Real or Fake Job Posting Prediction](https://www.kaggle.com/datasets/shivamb/real-or-fake-job-posting-prediction)
Total Records: 17,880 job postings
Real Jobs: 17,014
Fake Jobs: 866

Approach:
1. Data Collection
Downloaded dataset from Kaggle containing real and fake job postings.

2. Data Cleaning
Filled missing values with empty strings
Combined title, description, company profile and requirements into one text column

3. NLP Preprocessing
Converted text to lowercase
Removed punctuation and special characters
Removed stopwords using NLTK
Applied stemming using PorterStemmer

4. Feature Extraction
Applied TF-IDF Vectorization
Extracted top 5,000 features

5. Model Training
Algorithm: Logistic Regression
Train/Test Split: 80/20
Training samples: 14,304
Testing samples: 3,576

6. Deployment
Built interactive web app using Streamlit
5 pages: Home, Detector, How It Works, Insights, About

Results :

Accuracy - 97.23% 
Precision - 99% 
Recall - 46% 
F1 Score - 63% 

Author
Name: Gogula Siri chandana - Siri6281
Internship: Synent Technologies — Data Science
Task: Task 9 — End-to-End Data Science Project