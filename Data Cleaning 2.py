import pandas as pd

# ==================================
# 🔹 LOAD EXCEL (SHEET: 8_and_37)
# ==================================
input_file = r"C:\Users\lathi\OneDrive\Data\Extraction Files\Chillers_8_18_31_with_WetBulb_Apr2024_to_Mar2025.xlsx"

df = pd.read_excel(
    input_file,
    sheet_name="31_and_65"
)

print("✅ Sheet '31_and_65' loaded")
print("Initial shape:", df.shape)

# ==================================
# 🔹 ENSURE DATETIME
# ==================================
df["Date and Time"] = pd.to_datetime(df["Date and Time"])

# ==================================
# 🔹 REMOVE 0 & NULL VALUES
# ==================================
df[["31", "65"]] = df[["31", "65"]].replace(0, pd.NA)
df = df.dropna(subset=["31", "65"])

print("After 0 / NULL cleaning:", df.shape)

# ==================================
# 🔹 RANGE FILTER (10–40)
# ==================================
df = df[
    (df["31"] >= 10) & (df["31"] <= 40) &
    (df["65"] >= 10) & (df["65"] <= 40)
]

print("After range filtering:", df.shape)

# ==================================
# 🔹 CALCULATE APPROACH
# Approach = CEFT (8) - Wet Bulb (37)
# ==================================
df["Approach"] = df["31"] - df["65"]

print("✅ Approach column added")

# ==================================
# 🔹 EXPORT CLEANED DATA
# ==================================
output_file = r"C:\Users\lathi\OneDrive\Data\Extraction Files\CH1_19_37_Cleaned.xlsx"

df.to_excel(output_file, index=False)

print("✅ Cleaned data exported successfully")
print("📁 File saved at:", output_file)

