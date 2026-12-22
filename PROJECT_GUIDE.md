# How the project works (study this before interviews)

## Steps
1. **Question.** Churn means a customer leaving. The goal is to spot them early.
2. **Load.** pandas reads the CSV: one row per customer.
3. **Clean.** TotalCharges was stored as text with 11 blanks. These are new customers, so I filled 0.
4. **Explore.** I compared churn % across contract, tenure, internet service and payment method.
5. **Prepare.** Removed the ID, scaled numbers, one-hot encoded text columns. Split 80% train, 20% test.
6. **Model.** `class_weight="balanced"` gives more importance to churners, the smaller group.
7. **Evaluate.** Out of 374 real churners in the test set, the model caught 293 and missed 81. It also wrongly flagged 288 loyal customers.
8. **Explain.** Tenure and two-year contracts lower risk. Fiber and month-to-month raise it.
9. **Act.** Among current customers, 666 are High risk and 1,153 Medium.

## Power BI dashboard
1. Get Data > CSV > `outputs/churn_predictions.csv`
2. New measure: `Churn % = DIVIDE(SUM(churn_predictions[ChurnFlag]), COUNTROWS(churn_predictions))`
3. Cards: total customers, Churn %, High-risk current customers (filter Churn = No).
4. Bar charts: Churn % by Contract, TenureGroup, PaymentMethod.
5. Table: High-risk current customers. Slicer: Contract.

## Interview questions
**Why not only accuracy?** Predicting "nobody leaves" scores about 73% and is useless.

**Why recall?** Missing a leaving customer usually costs more than one extra offer.

**Precision vs recall?** Precision: how many flagged customers really left. Recall: how many leavers we caught.

**Why is the MonthlyCharges coefficient negative when leavers pay more?** It overlaps with internet service and total charges, so single coefficients need care.

**What would you improve?** Cross-validation, tuning the risk threshold, testing XGBoost, and an A/B test of the offers.
