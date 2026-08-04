import pandas as pd

# ==================================
# 🔹 LOAD ORIGINAL EXCEL FILE
# ==================================
input_file = r"D:\GDrive\Data\Codes\EnsparUnits_Data 3-6.xlsx"
df = pd.read_excel(input_file)

print("✅ File loaded")
print("Initial shape:", df.shape)

# ==================================
# 🔹 COLUMNS TO CHECK FOR NEGATIVES
# ==================================
value_columns = [
    "flow",
    "et",
    "lt",
    "kw",
    "wetbulb"
]

# ==================================
# 🔹 STEP 1: REMOVE ROWS WITH ANY NEGATIVE VALUES
# ==================================
# Use > instead of >= to exclude 0
df = df[(df[value_columns] > 0).all(axis=1)]

print("🧹 After negative filter:", df.shape)

# ==================================
# 🔹 COLUMN NAMES FOR RANGE FILTER
# ==================================
ET = "et"
LT = "lt"
FLOW = "flow"
# ==================================
# 🔹 REMOVE ROWS WHERE ET or LT < 0 OR > 30 or FLOW < 40
# ==================================
df_cleaned = df[
    (df[ET] >= 0) & (df[ET] <= 15) &
    (df[LT] >= 0) & (df[LT] <= 15) &
    (df[FLOW] < 40)
]

print("🧹 After ET & LT range filter:", df.shape)

# ==================================
# 🔹 SAVE FINAL CLEANED FILE
# ==================================
output_file = r"D:\GDrive\Data\Codes\EnsparUnits_Data 3-6 Cleaned.xlsx"
df.to_excel(output_file, index=False)

print("✅ Final cleaned file saved")
print("📁 Location:", output_file)
