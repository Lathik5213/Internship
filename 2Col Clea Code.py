import pandas as pd

# ==================================
# 🔹 LOAD FILE
# ==================================
input_file = r"D:\GDrive\Data\Codes\EnsparUnits_Data 3-6.xlsx"
df = pd.read_excel(input_file)

print("✅ File loaded")
print("Initial rows:", df.shape[0])

# ==================================
# 🔹 COLUMN NAMES
# ==================================
ET = "Programming_CH_1_CHW_R_T"
LT = "Programming_CH_1_CHW_L_T"
FLOW = "Programming_CH_01_CHW_FLOW"
# ==================================
# 🔹 REMOVE ROWS WHERE ET or LT < 0 OR > 30
# ==================================
df_cleaned = df[
    (df[ET] >= 0) & (df[ET] <= 15) &
    (df[LT] >= 0) & (df[LT] <= 15) &
    (df[FLOW] < 40)
]

print("🧹 Rows removed:", df.shape[0] - df_cleaned.shape[0])
print("✅ Rows remaining:", df_cleaned.shape[0])

# ==================================
# 🔹 SAVE TO NEW FILE
# ==================================
output_file = r"D:\GDrive\Data\Codes\EnsparUnits_Data 3-6 Cleaned.xlsx"

df_cleaned.to_excel(output_file, index=False)

print("📁 Cleaned file saved at:", output_file)
