import pandas as pd

# ==================================
# 🔹 LOAD DATA
# ==================================
file_path = r"C:\Users\lathi\OneDrive\Data\Extraction Files\JCIHistorian_MinuteWise_5_Columns_Apr2024_to_Mar2025.xlsx"
sheet_name = "27_29_28"   # change if needed

df = pd.read_excel(file_path, sheet_name=sheet_name)

print("✅ Data loaded")
print("Initial shape:", df.shape)

# ==================================
# 🔹 DEFINE COLUMN NAMES (FILL THESE)
# ==================================
COL_27 = "Programming_CH_3_CHW_FLOW"   # treat 0 or negative as NULL
COL_29 = "Programming_CH_3_CHW_R_T"   # valid range: 0–15
COL_28 = "Programming_CH_3_CHW_L_T"   # valid range: 0–15

# ==================================
# 🔹 ROW-LEVEL CLEANING
# ==================================

df = df[
    (df[COL_27] > 0) &                      # Column 2 must be > 0
    (df[COL_29] >= 0) & (df[COL_29] <= 15) & # Column 4 valid range
    (df[COL_28] >= 0) & (df[COL_28] <= 15)   # Column 3 valid range
]

print("After cleaning:", df.shape)

# ==================================
# 🔹 CALCULATED COLUMNS
# ==================================

# 1️⃣ TR Calculation
df["TR"] = (df[COL_29] - df[COL_28]) * df[COL_27] / 3.024

# 2️⃣ Load Calculation
df["Load"] = df["TR"] / 1000

# 3️⃣ Load Percentage Calculation
df["Load_%"] = df["Load"] * 100

print("✅ Calculated columns added: TR, Load, Load_%")

# ==================================
# 🔹 PREVIEW RESULT
# ==================================
print(df[[COL_29, COL_28, COL_27, "TR", "Load", "Load_%"]].head())

# ==================================
# 🔹 OPTIONAL EXPORT
# ==================================
output_file = r"C:\Users\lathi\OneDrive\Data\Extraction Files\CH-3 TR_LOAD Calculated.xlsx"
df.to_excel(output_file, index=False)

print("📁 File saved at:", output_file)
