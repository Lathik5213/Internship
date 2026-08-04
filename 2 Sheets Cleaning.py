import pandas as pd

# ==================================
# 🔹 INPUT FILE & SHEET NAMES
# ==================================
input_file = r"C:\Users\lathi\OneDrive\Data\Extraction Files\CH-3 TR_LOAD Calculated.xlsx"

SHEET_1 = "50_65"        # needs rows removed
SHEET_2 = "27_29_28"   # already cleaned (MASTER)

# ==================================
# 🔹 LOAD BOTH SHEETS
# ==================================
df1 = pd.read_excel(input_file, sheet_name=SHEET_1)
df2 = pd.read_excel(input_file, sheet_name=SHEET_2)

print("Sheet 1 shape before sync:", df1.shape)
print("Sheet 2 shape (master):", df2.shape)

# ==================================
# 🔹 ENSURE DATETIME
# ==================================
df1["Date and Time"] = pd.to_datetime(df1["Date and Time"])
df2["Date and Time"] = pd.to_datetime(df2["Date and Time"])

# ==================================
# 🔹 SYNC REMOVAL
# Sheet-2 controls which rows survive
# ==================================
valid_times = df2["Date and Time"]

df1_synced = df1[
    df1["Date and Time"].isin(valid_times)
]

print("Sheet 1 shape after sync:", df1_synced.shape)

# ==================================
# 🔹 EXPORT FINAL SYNCED SHEETS
# ==================================
output_file = r"C:\Users\lathi\OneDrive\Data\Extraction Files\CH-3 TR_LOAD Cleaned.xlsx"

with pd.ExcelWriter(output_file, engine="openpyxl") as writer:
    df1_synced.to_excel(writer, sheet_name="Sheet1_50_65_Final", index=False)
    df2.to_excel(writer, sheet_name="Sheet2_27_29_28_Final", index=False)

print("✅ Sync completed successfully")
print("📁 File saved at:", output_file)
print("📄 Sheets created:")
print("   - Sheet1_50_65_Final")
print("   - Sheet2_27_29_28_Final")
