import pandas as pd  # type: ignore

from sklearn.model_selection import train_test_split # type: ignore
from sklearn.compose import ColumnTransformer # type: ignore
from sklearn.pipeline import Pipeline # type: ignore
from sklearn.preprocessing import OneHotEncoder # type: ignore
from sklearn.impute import SimpleImputer # type: ignore
from sklearn.tree import DecisionTreeClassifier # type: ignore
from sklearn.metrics import (  # type: ignore
    accuracy_score,
    classification_report,
    confusion_matrix
)

# 1. Load Dataset

file_path = r"C:\3rd year\1st term\First Term\Slides\Business Intelligent\BI\Global Superstore Dataset_Strategy Analytica.xls"

orders = pd.read_excel(file_path, sheet_name="Orders")
returns = pd.read_excel(file_path, sheet_name="Returns")


# 2. Create Target Variable

returned_orders = set(returns["Order ID"].dropna())

orders["Returned"] = orders["Order ID"].isin(
    returned_orders
).astype(int)


# 3. Feature Engineering

orders["Order Date"] = pd.to_datetime(orders["Order Date"])
orders["Ship Date"] = pd.to_datetime(orders["Ship Date"])

orders["Ship_Days"] = (
    orders["Ship Date"] - orders["Order Date"]
).dt.days

orders["Order_Month"] = orders["Order Date"].dt.month


# 4. Aggregate Data (One Row per Order)

agg = {
    "Returned": ("Returned", "max"),
    "Total_Sales": ("Sales", "sum"),
    "Total_Quantity": ("Quantity", "sum"),
    "Avg_Discount": ("Discount", "mean"),
    "Num_Items": ("Sales", "count"),
    "Ship_Days": ("Ship_Days", "first"),
    "Order_Month": ("Order_Month", "first"),
    "Ship_Mode": ("Ship Mode", "first"),
    "Region": ("Region", "first"),
    "Category": ("Category", "first")
}

order_df = (
    orders.groupby("Order ID")
    .agg(**agg)
    .reset_index()
)


# 5. Define Features and Target

numeric_features = [
    "Total_Sales",
    "Total_Quantity",
    "Avg_Discount",
    "Num_Items",
    "Ship_Days",
    "Order_Month"
]

categorical_features = [
    "Ship_Mode",
    "Region",
    "Category"
]

features = numeric_features + categorical_features

X = order_df[features]

y = order_df["Returned"]


# 6. Split Data into Training and Testing

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

print("Training Data:", len(X_train))
print("Testing Data:", len(X_test))


# 7. Data Preprocessing

numeric_transformer = Pipeline([
    ("imputer", SimpleImputer(strategy="median"))
])

categorical_transformer = Pipeline([
    ("imputer", SimpleImputer(strategy="most_frequent")),
    ("encoder", OneHotEncoder(handle_unknown="ignore"))
])

preprocessor = ColumnTransformer([
    ("num", numeric_transformer, numeric_features),
    ("cat", categorical_transformer, categorical_features)
])


# 8. Create Machine Learning Model

model = Pipeline([
    ("preprocessor", preprocessor),
    ("classifier", DecisionTreeClassifier(
        max_depth=5,
        min_samples_leaf=20,
        class_weight={0: 1, 1: 5},
        random_state=42
    ))
])


# 9. Train the Model

model.fit(X_train, y_train)


# 10. Make Predictions

y_pred = model.predict(X_test)


# 11. Evaluate the Model

print("\n========== MODEL EVALUATION ==========")

accuracy = accuracy_score(y_test, y_pred)

print("Accuracy:", round(accuracy, 4))

print("\nClassification Report:")

print(classification_report(
    y_test,
    y_pred,
    target_names=["Not Returned", "Returned"],
    zero_division=0
))

print("\nConfusion Matrix:")

print(confusion_matrix(y_test, y_pred))


# 12. Business Results

results = X_test.copy()

results["Actual_Returned"] = y_test.values

results["Predicted_Returned"] = y_pred

predicted_returns = results[
    results["Predicted_Returned"] == 1
]

print("\n========== BUSINESS RESULTS ==========")

print(
    "Total Orders Tested:",
    len(results)
)

print(
    "Predicted Returned Orders:",
    len(predicted_returns)
)

print(
    "Correctly Predicted Returns:",
    int(
        (
            (results["Actual_Returned"] == 1) &
            (results["Predicted_Returned"] == 1)
        ).sum()
    )
)

print(
    "Incorrect Return Predictions:",
    int(
        (
            (results["Actual_Returned"] == 0) &
            (results["Predicted_Returned"] == 1)
        ).sum()
    )
)

print("\nSample Predictions:")

print(results.head(10))
