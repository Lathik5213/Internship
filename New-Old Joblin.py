import joblib
import pandas as pd
import numpy as np  # Added for infinite value filtering
from sklearn.metrics import r2_score, mean_absolute_error

# 1. LOAD DATA
model = joblib.load(r"D:\GDrive\Data\Codes\chiller1_IKWTR_predictive_model.joblib")
df_new = pd.read_parquet(r"D:\GDrive\Data\Codes\Chiller_Final_Predictions_March29.parquet")


# 2. CLEAN INDEX & RENAME
df_new = df_new.reset_index(drop=True)

# Map suffixes if they exist in your parquet file
rename_map = {
    'wetbulb - f64': 'wetbulb',
    'Load% - f64': 'Load%',
    'et - f64': 'et',
    'lt - f64': 'lt',
    'flow - f64': 'flow',
    'IKWTR - f64': 'IKWTR',
}
df_new.rename(columns=rename_map, inplace=True)


# 3. FEATURE ENGINEERING
df_new['timestamp'] = pd.to_datetime(df_new['timestamp'])
df_new['month'] = df_new['timestamp'].dt.month
df_new['hour'] = df_new['timestamp'].dt.hour


# 4. COLUMN VERIFICATION (Prevents KeyError)
features = ['wetbulb', 'Load%', 'et', 'lt', 'flow', 'delta_t', 'month', 'hour']
target_col = 'IKWTR'

# Check if every feature actually exists in the dataframe
missing_cols = [c for c in features if c not in df_new.columns]
if missing_cols:
    print(f"CRITICAL ERROR: The following columns are missing: {missing_cols}")
    print(f"Current columns in file: {df_new.columns.tolist()}")
else:
    # 5. DROP NA, ZEROS, NEGATIVES & INFINITIES
    # Use .copy() to avoid SettingWithCopyWarning
    df_new = df_new.dropna(subset=features + [target_col]).copy()
    
    # 🔹 A. Remove 0 and negative values from sensor columns
    value_columns = ['flow', 'et', 'lt', 'Load%', 'wetbulb', target_col]
    df_new = df_new[(df_new[value_columns] > 0).all(axis=1)]
    
    # 🔹 B. Remove infinite (inf) values from numeric columns that crash r2_score
    numeric_cols = df_new.select_dtypes(include=[np.number]).columns
    df_new = df_new[np.isfinite(df_new[numeric_cols]).all(axis=1)].copy()
    
    # Now safely extract target and features
    y_actual = df_new[target_col]
    X_new = df_new[features]
    
    # Run predictions
    y_pred = model.predict(X_new)


    # 6. METRICS & ANALYSIS
    new_r2 = r2_score(y_actual, y_pred)
    new_mae = mean_absolute_error(y_actual, y_pred)

    df_new['Predicted_IKWTR'] = y_pred
    df_new['Error_Gap'] = (df_new[target_col] - df_new['Predicted_IKWTR']).abs()

    # Find the culprit
    culprit_analysis = df_new[['Error_Gap', 'et', 'lt', 'flow', 'wetbulb', 'Load%', 'delta_t']].corr()['Error_Gap']

    print("\n" + "="*40)
    print("NEW DATASET PERFORMANCE")
    print(f"New R² Score: {new_r2:.4f}")
    print(f"New MAE:      {new_mae:.4f} IKWTR")
    print("-" * 40)
    print("SENSOR IMPACT ON ACTUAL IKWTR ERROR:")
    print(culprit_analysis.sort_values(ascending=False))
    print("="*40)


    # 7. SAVE RESULTS
    final_export = df_new[['timestamp', 'wetbulb', 'Load%', 'et', 'lt', 'flow', 'delta_t', target_col, 'Predicted_IKWTR', 'Error_Gap']].copy()
    final_export.rename(columns={target_col: 'Actual_IKWTR'}, inplace=True)
    
    output_filename = r"D:\GDrive\Data\Codes\EnsparUnits_Data 3-6 Fake.parquet"
    final_export.to_parquet(output_filename, index=False)
    print(f"SUCCESS: Results saved to {output_filename}")