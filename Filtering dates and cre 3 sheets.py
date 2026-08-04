import pandas as pd

# ==================================
# 🔹 LOAD EXTRACTED DATA
# ==================================
input_file = r"C:\Users\lathi\OneDrive\Data\Extraction Files\JCIHistorian_Hourly_Pivot 2.xlsx"

df = pd.read_excel(input_file)

print("✅ Data loaded")
print("Columns:", df.columns.tolist())

# ==================================
# 🔹 ENSURE DATETIME
# ==================================
df["Date and Time"] = pd.to_datetime(df["Date and Time"])

# ==================================
# 🔹 FILTER DATE RANGE
# ==================================
start_date = "2024-04-01"
end_date   = "2025-03-31 23:59:59"

df = df[
    (df["Date and Time"] >= start_date) &
    (df["Date and Time"] <= end_date)
]

# ==================================
# 🔹 CREATE 3 SHEETS (STRING COLUMNS)
# ==================================
chiller_1 = df[["Date and Time", "8", "65"]].copy()
chiller_2 = df[["Date and Time", "18", "65"]].copy()
chiller_3 = df[["Date and Time", "31", "65"]].copy()

# ==================================
# 🔹 EXPORT TO EXCEL
# ==================================
output_file = (
    r"C:\Users\lathi\OneDrive\Data\Extraction Files\\"
    r"Chillers_8_18_31_with_WetBulb_Apr2024_to_Mar2025.xlsx"
)

with pd.ExcelWriter(output_file, engine="openpyxl") as writer:
    chiller_1.to_excel(writer, sheet_name="8_and_65", index=False)
    chiller_2.to_excel(writer, sheet_name="18_and_65", index=False)
    chiller_3.to_excel(writer, sheet_name="31_and_65", index=False)

print("✅ Excel workbook created successfully")
print("📄 Sheets: 8_and_65, 18_and_65, 31_and_65")
