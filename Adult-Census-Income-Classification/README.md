# Adult Census Income Classification

## 📌 Overview

This project uses machine learning to predict whether an individual's annual income is greater than $50,000 based on demographic, educational, and employment-related information.

This is a binary classification problem using the Adult Census Income dataset.

## 🎯 Objective

The objective is to predict the income category of an individual:

- `<=50K`
- `>50K`

## 📊 Dataset

The project uses the Adult Census Income dataset.

Dataset source:

https://www.kaggle.com/datasets/mosapabdelghany/adult-income-prediction-dataset

The dataset contains 32,561 records and 14 input features.

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Jupyter Notebook

## 🔄 Project Workflow

1. Data Loading
2. Exploratory Data Analysis
3. Missing Value Handling
4. Feature and Target Separation
5. One-Hot Encoding
6. Train-Test Split
7. Model Training
8. Model Evaluation
9. Model Comparison
10. Random Forest Hyperparameter Tuning
11. Feature Importance Analysis
12. Final Prediction

## 🤖 Machine Learning Models

The following models were tested:

- Logistic Regression
- Decision Tree
- Random Forest
- Tuned Random Forest

## 🏆 Results

The tuned Random Forest model achieved approximately:

**Accuracy: 86.23%**

The tuned Random Forest performed better than the Decision Tree and the original Random Forest model.

## 🔍 Important Features

The feature importance analysis showed that several features contributed significantly to income prediction, including:

- Capital Gain
- Marital Status
- Education
- Age
- Relationship
- Hours per Week
- Capital Loss
- Occupation

## 📁 Project Structure

```text
Adult-Census-Income-Classification/
│
├── adult_census_income_classification.ipynb
├── adult_income_model.pkl
├── adult_income_preprocessor.pkl
└── README.md