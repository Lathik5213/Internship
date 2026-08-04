import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score, mean_squared_error

# ==================================
# LOAD PARQUET FILE
# ==================================
df = pd.read_parquet("D:\GDrive\Data\Codes\chiller1_cleaned.parquet")

print("Data loaded")

# ==================================
# SELECT ONLY REQUIRED COLUMNS
# ==================================
df = df[["timestamp","wetbulb","Load%","kw"]]

# ==================================
# FEATURES AND TARGET
# ==================================
X = df[["wetbulb","Load%"]]
y = df["kw"]

# ==================================
# TRAIN TEST SPLIT (80 / 20)
# ==================================
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    train_size=0.80,
    test_size=0.20,
    random_state=42
)

print("Training rows:", len(X_train))
print("Testing rows:", len(X_test))

# ==================================
# LINEAR REGRESSION MODEL
# ==================================
model = LinearRegression()

model.fit(X_train, y_train)

print("Model trained")

# ==================================
# PREDICTION
# ==================================
predicted_kw = model.predict(X_test)

# ==================================
# MODEL PERFORMANCE
# ==================================
r2 = r2_score(y_test, predicted_kw)
mse = mean_squared_error(y_test, predicted_kw)

print("R² Score:", r2)
print("MSE:", mse)

# ==================================
# CREATE RESULTS WITH TIMESTAMP
# ==================================
results = df.loc[X_test.index, ["timestamp","wetbulb","Load%"]].copy()

results["Actual_KW"] = y_test
results["Predicted_KW"] = predicted_kw

print(results.head())

# ==================================
# SAVE RESULTS
# ==================================
results.to_parquet("chiller1_LR_predictions.parquet", index=False)

print("Predictions saved to 'chiller1_LR_predictions.parquet")