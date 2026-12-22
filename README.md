# 📊 Customer Churn Prediction Using Machine Learning

## 📌 Project Overview

Customer Churn Prediction is a Machine Learning project that aims to identify customers who are likely to stop using a company's services.

The project uses customer data from the telecommunications industry to analyze customer behavior, identify churn patterns, and predict potential customer churn.

The main goal is to help businesses understand customer churn and develop strategies to improve customer retention.

## 🎯 Problem Statement

Telecom companies face challenges in retaining customers. Losing customers can negatively impact business revenue.

This project addresses three important questions:

- Which customers are likely to leave?
- What factors are associated with customer churn?
- What strategies can help improve customer retention?

## 📂 Dataset Information

**Dataset:** IBM Telco Customer Churn Dataset

| Attribute | Details |
|---|---|
| Total Records | 7,043 |
| Total Columns | 21 |
| Industry | Telecommunications |
| Target Variable | Churn |
| Problem Type | Binary Classification |

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Jupyter Notebook

## ⚙️ Project Workflow

1. Data Collection
2. Data Understanding
3. Data Preprocessing
4. Exploratory Data Analysis (EDA)
5. Feature Preparation
6. Model Building
7. Model Evaluation
8. Model Selection
9. Customer Churn Prediction

## 🔍 Exploratory Data Analysis – Key Findings

The analysis identified the following churn patterns:

| Customer Category | Churn Rate |
|---|---:|
| Overall Customers | 26.5% |
| Month-to-Month Contracts | 42.7% |
| Two-Year Contracts | 2.8% |
| First 12 Months | 47.4% |
| More Than 48 Months | 9.5% |
| Fiber Optic Users | 41.9% |
| Electronic Check Payers | 45.3% |

### Key Insights

- Customers with month-to-month contracts have higher churn rates.
- New customers are more likely to leave the company.
- Fiber optic users show relatively higher churn.
- Electronic check payment users have higher churn rates.

## 🤖 Machine Learning Algorithms

Two classification algorithms were evaluated:

1. Logistic Regression
2. Random Forest Classifier

## 📈 Model Performance

The models were evaluated using Accuracy, Precision, Recall, and ROC-AUC.

| Metrics | Logistic Regression | Random Forest |
|---|---:|---:|
| Accuracy | 73.8% | 76.4% |
| Precision | 50.4% | 53.9% |
| Recall | 78.3% | 77.5% |
| ROC-AUC | 84.2% | 84.1% |

### 🏆 Final Model Selection

**Logistic Regression** was selected as the final model because:

- It achieved slightly higher recall.
- It produced a similar ROC-AUC score.
- It is easier to interpret and explain.

## 💡 Business Recommendations

Based on the analysis, the following recommendations can be tested:

1. Offer discounts to encourage customers to move from monthly to yearly contracts.
2. Provide better onboarding and customer support during the first year.
3. Review fiber optic service quality and pricing.
4. Encourage customers to use automatic payment methods.

## ⚠️ Project Limitations

- The dataset represents customer information from one point in time.
- Approximately half of the customers predicted as churners actually stay.
- The identified relationships are associations and do not establish causation.

## 🚀 How to Run the Project

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Navigate to the Project Folder

```bash
cd Customer-Churn-Prediction
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Run the Project

```bash
python churn_analysis.py
```

Charts will be saved in the `images/` folder, and scored customer results will be saved in the `outputs/` folder.

## 📁 Project Structure

```text
Customer-Churn-Prediction/
│
├── churn_analysis.py
├── requirements.txt
├── README.md
│
├── images/
│   └── EDA charts
│
└── outputs/
    └── Scored customer results
```

## 🎓 Learning Outcomes

- Understanding customer churn analysis.
- Performing data analysis using
