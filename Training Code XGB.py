import pandas as pd
import numpy as np
import os
from sklearn.model_selection import train_test_split
from sklearn.metrics import r2_score, mean_absolute_error, mean_squared_error
from xgboost import XGBRegressor

# ==================================
# 1. LOAD DATA
# ==================================
file_path = r"D:\GDrive\Data\Codes\chiller1_cleaned.parquet"

if os.path.exists(file_path):
    df = pd.read_parquet(file_path)
    

    
    # Drop rows with missing values
    df = df.dropna(subset=["wetbulb", "Load%", "kw"])

    # ==================================
    # 2. FEATURES AND TARGET
    # ==================================
    # Added delta_t and et to provide more context
    X = df[["wetbulb", "Load%"]]
    y = df["kw"]

    # ==================================
    # 3. TRAIN TEST SPLIT
    # ==================================
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, 
        train_size=0.80, 
        random_state=42
    )

    # ==================================
    # 4. XGBOOST MODEL
    # ==================================
    # n_estimators: Number of trees
    # learning_rate: How fast the model learns (lower is usually more accurate but slower)
    # max_depth: Complexity of each tree
    model_xgb = XGBRegressor(
        n_estimators=1000,
        learning_rate=0.05,
        max_depth=None,
        random_state=42,
        n_jobs=-1
    )

    model_xgb.fit(X_train, y_train)
    print("XGBoost model trained successfully")

    # ==================================
    # 5. PREDICTION & EVALUATION
    # ==================================
    predicted_kw = model_xgb.predict(X_test)

    r2 = r2_score(y_test, predicted_kw)
    mae = mean_absolute_error(y_test, predicted_kw)
    mse = mean_squared_error(y_test, predicted_kw)
    rmse = np.sqrt(mse)

    print(f"\n--- XGBoost Performance for Chiller 1 ---")
    print(f"R² Score: {r2:.4f}")
    print(f"MAE:      {mae:.2f} kW")
    print(f"MSE:      {mse:.2f}")
    print(f"RMSE:     {rmse:.2f} kW")

    # ==================================
    # 6. SAVE RESULTS (WITH TIMESTAMP)
    # ==================================
    results_kw = df.loc[X_test.index, ["timestamp", "wetbulb", "Load%"]].copy()
    results_kw["Actual_KW"] = y_test
    results_kw["Predicted_KW"] = predicted_kw
    
    results_kw.sort_values("timestamp", inplace=True)
    results_kw.to_parquet("chiller1_xgb_predictions.parquet", index=False)
    print(f"\nPredictions saved to 'chiller1_xgb_predictions.parquet'")

else:
    print(f"Error: {file_path} not found.")