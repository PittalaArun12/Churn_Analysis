# Customer Churn Prediction

## Problem
A telecom company is losing customers. Who is likely to leave, why, and what can we do?

## Data
IBM's sample Telco Customer Churn dataset: 7,043 customers, 21 columns.

## How to run
    pip install -r requirements.txt
    python churn_analysis.py

Charts go to `images/`, scored customers to `outputs/`.

## Key findings
- 26.5% of customers churned.
- Month-to-month contracts: 42.7% churn. Two-year contracts: 2.8%.
- First 12 months: 47.4% churn. After 48 months: 9.5%.
- Fiber optic users: 41.9%. Electronic check payers: 45.3%.

## Model results (test set of 1,409 customers)
| Model | Accuracy | Precision | Recall | ROC-AUC |
|---|---|---|---|---|
| Logistic Regression | 0.738 | 0.504 | 0.783 | 0.842 |
| Random Forest | 0.764 | 0.539 | 0.775 | 0.841 |

I chose logistic regression: similar ROC-AUC, slightly higher recall, and easier to explain.

## Recommendations (ideas to test, not proven results)
1. Offer a discount for moving from monthly to yearly contracts.
2. Add onboarding calls and support during the first year.
3. Check fiber service quality and pricing.
4. Encourage automatic payments.

## Limitations
- Sample data from one point in time.
- About half of the customers flagged as churners actually stay (precision 0.50).
- These are associations, not proof of cause.
