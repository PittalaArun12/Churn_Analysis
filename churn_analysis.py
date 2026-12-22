# Customer Churn Prediction - Telco dataset
# Run from the project folder: python churn_analysis.py
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score, roc_auc_score, confusion_matrix

# 1. Load the data
df = pd.read_csv("data/telco_churn.csv")
print("Shape:", df.shape)

# 2. Clean: TotalCharges is text, with blanks for brand-new customers
df["TotalCharges"] = pd.to_numeric(df["TotalCharges"], errors="coerce")
print("Blank TotalCharges:", df["TotalCharges"].isna().sum())
df["TotalCharges"] = df["TotalCharges"].fillna(0)
df["ChurnFlag"] = (df["Churn"] == "Yes").astype(int)

# 3. Explore
print("Overall churn %:", round(df["ChurnFlag"].mean() * 100, 1))
df["TenureGroup"] = pd.cut(df["tenure"], [-1, 12, 24, 48, 72], labels=["0-12", "13-24", "25-48", "49-72"])
for col in ["Contract", "TenureGroup", "InternetService", "PaymentMethod"]:
    rate = df.groupby(col, observed=True)["ChurnFlag"].mean() * 100
    print(rate.round(1), "\n")
    rate.plot(kind="bar", title=f"Churn % by {col}", ylabel="Churn %")
    plt.tight_layout()
    plt.savefig(f"images/churn_by_{col}.png")
    plt.close()
print(df.groupby("Churn")["MonthlyCharges"].mean().round(2))

# 4. Prepare data for the model
X = df.drop(columns=["customerID", "Churn", "ChurnFlag", "TenureGroup"])
y = df["ChurnFlag"]
num_cols = ["SeniorCitizen", "tenure", "MonthlyCharges", "TotalCharges"]
cat_cols = [c for c in X.columns if c not in num_cols]
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
prep = ColumnTransformer([
    ("num", StandardScaler(), num_cols),
    ("cat", OneHotEncoder(handle_unknown="ignore"), cat_cols),
])

# 5. Train and compare two models
models = {
    "Logistic Regression": LogisticRegression(max_iter=1000, class_weight="balanced"),
    "Random Forest": RandomForestClassifier(n_estimators=300, min_samples_leaf=5, class_weight="balanced", random_state=42),
}
for name, model in models.items():
    pipe = Pipeline([("prep", prep), ("model", model)]).fit(X_train, y_train)
    pred = pipe.predict(X_test)
    prob = pipe.predict_proba(X_test)[:, 1]
    print(name,
          "accuracy", round(accuracy_score(y_test, pred), 3),
          "precision", round(precision_score(y_test, pred), 3),
          "recall", round(recall_score(y_test, pred), 3),
          "roc_auc", round(roc_auc_score(y_test, prob), 3))
    print(confusion_matrix(y_test, pred))
    if name == "Logistic Regression":
        final = pipe

# 6. What drives churn (logistic regression coefficients)
coef = pd.Series(final.named_steps["model"].coef_[0], index=final.named_steps["prep"].get_feature_names_out())
print(coef.sort_values().head(6).round(2))
print(coef.sort_values().tail(6).round(2))

# 7. Score every customer for the dashboard
# Note: this includes training rows, so use it for the dashboard, not to measure accuracy
df["ChurnProbability"] = final.predict_proba(X)[:, 1].round(3)
df["RiskLevel"] = pd.cut(df["ChurnProbability"], [-0.01, 0.4, 0.7, 1], labels=["Low", "Medium", "High"])
df.to_csv("outputs/churn_predictions.csv", index=False)
current = df[df["Churn"] == "No"]
print("Current customers by risk:\n", current["RiskLevel"].value_counts())
