import pandas as pd

# ==================================
# 🔹 FILE PATH
# ==================================
file_path = r"C:\Users\lathi\OneDrive\Data\Codes\PP and CWP.xlsx"

# ==================================
# 🔹 SHEET + COLUMN DETAILS
# ==================================
sheet1_name = "PP"
sheet1_value_col = "Programming_COMM_PP_TOTAL_KW"   # <-- change this

sheet2_name = "CWP"
sheet2_value_col = "Programming_COMM_CWP_TOTAL_KW"   # <-- change this

# ==================================
# 🔹 READ SHEETS
# ==================================
df1 = pd.read_excel(file_path, sheet_name=sheet1_name)
df2 = pd.read_excel(file_path, sheet_name=sheet2_name)

# ==================================
# 🔹 CLEANING LOGIC
# ==================================
def clean_single_column(df, value_col):
    # Convert value column to numeric
    df[value_col] = pd.to_numeric(df[value_col], errors="coerce")

    # Remove rows where value <= 0
    df_clean = df[df[value_col] > 0]

    return df_clean

# ==================================
# 🔹 APPLY CLEANING
# ==================================
df1_clean = clean_single_column(df1, sheet1_value_col)
df2_clean = clean_single_column(df2, sheet2_value_col)

# ==================================
# 🔹 CHECK RESULT
# ==================================
print(f"{sheet1_name} : Before = {df1.shape}, After = {df1_clean.shape}")
print(f"{sheet2_name} : Before = {df2.shape}, After = {df2_clean.shape}")


# ==================================
# 🔹 SAVE CLEANED OUTPUT FILE
# ==================================
output_file_path = r"C:\Users\lathi\OneDrive\Data\Extraction Files\PP and CWP Cleaned.xlsx"

with pd.ExcelWriter(output_file_path, engine="openpyxl") as writer:
    df1_clean.to_excel(writer, sheet_name="PP_Cleaned", index=False)
    df2_clean.to_excel(writer, sheet_name="CWP_Cleaned", index=False)

print("✅ Cleaned output file created successfully!")
print("📁 File saved at:", output_file_path)
