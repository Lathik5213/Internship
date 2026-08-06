import pandas as pd
import numpy as np
import joblib
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import r2_score, mean_absolute_error

# ==================================
# LOAD PARQUET DATA
# ==================================
df = pd.read_parquet("D:\GDrive\Data\Codes\chiller1_cleaned.parquet")

print("Data loaded successfully")
print(df.head())

# --- 2. ADD THE MONTH CODE HERE ---
# This must happen BEFORE you define 'features'
df['timestamp'] = pd.to_datetime(df['timestamp']) # Convert to date format
df['month'] = df['timestamp'].dt.month           # Create Month column
df['hour'] = df['timestamp'].dt.hour             # Create Hour column

# 2. FEATURE ENGINEERING: Calculate Delta T
# This represents the temperature drop across the evaporator
df['delta_t'] = df['et'] - df['lt']
# ==================================
# FEATURES AND TARGET
#features = ['wetbulb', 'Load%', 'et', 'lt', 'flow']
X = df[["wetbulb", "Load%" , "et" , "lt" , "flow" , "delta_t" , "month", "hour"]]
y = df["IKWTR"]

# ==================================
# TRAIN TEST SPLIT (80/20)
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
# RANDOM FOREST MODEL
# ==================================
model_IKWTR = RandomForestRegressor(
    n_estimators=100,
    max_depth=20,
    n_jobs=-1,
    random_state=42
)

model_IKWTR.fit(X_train, y_train)


# ==================================
# PREDICTION
# ==================================
predicted_IKWTR = model_IKWTR.predict(X_test)

# ==================================
# MODEL EVALUATION
# ==================================
r2 = r2_score(y_test, predicted_IKWTR)
mae = mean_absolute_error(y_test, predicted_IKWTR)

print("R² Score:", r2)
print("Mean Absolute Error:", mae)

# ==================================
# RESULTS DATAFRAME (WITH TIMESTAMP)
# ==================================
# We pull the timestamp from the original 'df' using the X_test index
results_IKWTR = df.loc[X_test.index, ["timestamp", "wetbulb", "Load%" , "et" , "lt" , "flow" , "delta_t" , "month", "hour"]].copy()

results_IKWTR["IKWTR"] = y_test
results_IKWTR["Predicted_IKWTR"] = predicted_IKWTR

# Sorting by timestamp makes the time-series data logical for plotting
results_IKWTR.sort_values("timestamp", inplace=True)

print(results_IKWTR.head())

# ==================================
# ROOT CAUSE ANALYSIS (For Manager)
# ==================================
# 1. Calculate the absolute gap between Actual and Predicted
results_IKWTR['Error_Gap'] = (results_IKWTR['IKWTR'] - results_IKWTR['Predicted_IKWTR']).abs()

# 2. Check which feature is most correlated with the Error
# A high positive correlation means that sensor is likely "damaging" the Actual calculation
culprit_analysis = results_IKWTR[['Error_Gap', 'et', 'lt', 'flow', 'wetbulb', 'Load%']].corr()['Error_Gap']

print("\n--- SENSOR IMPACT ON ACTUAL IKWTR ERROR ---")
print(culprit_analysis.sort_values(ascending=False))

joblib.dump(model_IKWTR, r"D:\GDrive\Data\Codes\chiller1_IKWTR_predictive_model.joblib")
# --------------------------

print("IKWTR prediction model trained and saved as joblib")

print("IKWTR prediction model trained")
# ==================================
# SAVE RESULTS
# ==================================
results_IKWTR.to_parquet("chiller1_RF_IKWTR_predictions With DT Full.parquet", index=False)

print("Predictions saved to ""chiller1_RF_IKWTR_predictions With DT Full.parquet")


import datetime

# 1. TYPE YOUR PREFERRED FILE NAME HERE FOR EVERY RUN
# Change this name each time you run the code
my_custom_name = "chiller1_RF_IKWTR_predictions With DT Full Results.txt"

# 2. Prepare the data to be saved
report_time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

summary_text = f"""
==================================================
MANUAL REPORT: {my_custom_name}
==================================================
Generated: {report_time}
Total Rows in Data: {len(df)}

INPUTS: "wetbulb", "Load%" , "et" , "lt" , "flow" , "delta_t" , "month", "hour"
SETTINGS: 100 Trees, 25 Depth

ACCURACY:
---------
R² Score: {r2_score(y_test, predicted_IKWTR):.4f}
MAE: {mean_absolute_error(y_test, predicted_IKWTR):.2f} IKWTR
==================================================
"""

# 3. Save the results to that specific name
with open(my_custom_name, "w") as f:
    f.write(summary_text)

print(f"Successfully saved results to: {my_custom_name}")
