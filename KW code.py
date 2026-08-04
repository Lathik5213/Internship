import pandas as pd
import numpy as np
from statsmodels.tsa.statespace.sarimax import SARIMAX
from sklearn.metrics import r2_score, mean_squared_error, mean_absolute_error

# ==================================
# 🔹 LOAD DATA
# ==================================
file_path = r"C:\Users\lathi\OneDrive\Data\Codes\JCIHistorian_CH1_CH2_WetBulb_RowRemoved_LT10.xlsx"

df = pd.read_excel(file_path, sheet_name="CH1_and_WetBulb")

print("✅ Data loaded")
print("Initial shape:", df.shape)

# ==================================
# 🔹 PREPARE DATA
# ==================================
df["DateTime"] = pd.to_datetime(df["DateTime"])

df = df[
    ["DateTime",
     "Programming_CH_1_CH_1_KW",
     "Programming_Local_Application_WET_BULB"]
].dropna()

# ==================================
# 🔹 RANDOMLY SELECT 25,000 DATA POINTS
# ==================================
sample_size = 25000

if len(df) > sample_size:
    df = df.sample(n=sample_size, random_state=42)
    print("✅ Random 25,000 samples selected")
else:
    print("⚠ Using all available data")

# ==================================
# 🔹 SORT BACK BY TIME (CRITICAL)
# ==================================
df = df.sort_values("DateTime")
df.set_index("DateTime", inplace=True)

# ==================================
# 🔹 TIME-BASED TRAIN / TEST SPLIT
# ==================================
train_size = int(len(df) * 0.8)

train = df.iloc[:train_size]
test  = df.iloc[train_size:]

y_train = train["Programming_CH_1_CH_1_KW"]
y_test  = test["Programming_CH_1_CH_1_KW"]

X_train = train[["Programming_Local_Application_WET_BULB"]]
X_test  = test[["Programming_Local_Application_WET_BULB"]]

# ==================================
# 🔹 SARIMAX MODEL
# ==================================
model = SARIMAX(
    y_train,
    exog=X_train,
    order=(1, 1, 1),
    seasonal_order=(1, 1, 1, 24),  # daily seasonality (hourly data)
    enforce_stationarity=False,
    enforce_invertibility=False
)

results = model.fit(disp=False)
print("✅ SARIMAX model fitted")

# ==================================
# 🔹 PREDICTION
# ==================================
y_pred = results.predict(
    start=test.index[0],
    end=test.index[-1],
    exog=X_test
)

# ==================================
# 🔹 ACCURACY METRICS
# ==================================
r2 = r2_score(y_test, y_pred)
rmse = np.sqrt(mean_squared_error(y_test, y_pred))
mae = mean_absolute_error(y_test, y_pred)

print("\n📊 SARIMAX ACCURACY RESULTS (RANDOM DATA)")
print(f"R² Score : {r2:.4f}")
print(f"RMSE     : {rmse:.4f} kW")
print(f"MAE      : {mae:.4f} kW")
