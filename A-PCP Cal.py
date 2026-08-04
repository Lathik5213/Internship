import numpy as np
import pandas as pd

input_file = r"C:\Users\lathi\OneDrive\Data\Extraction Files\CH-3 IKWTR Calculated File 31 1.xlsx"
df = pd.read_excel(input_file)

# ===============================
# COLUMN NAMES (CHANGE ONLY IF NEEDED)
# ===============================
IKWTR = "IKWTR"
PREV_CP_COL  = "Previous Committed_Performance"
CURR_CP_COL  = "Current Committed_Performance"

# ===============================
# SAFETY: ENSURE NUMERIC
# ===============================
df[IKWTR] = pd.to_numeric(df[IKWTR], errors="coerce")
df[PREV_CP_COL]  = pd.to_numeric(df[PREV_CP_COL], errors="coerce")
df[CURR_CP_COL]  = pd.to_numeric(df[CURR_CP_COL], errors="coerce")

# ===============================
# CALCULATE NEW COLUMNS
# ===============================
df["A-PCP"] = df[IKWTR] - df[PREV_CP_COL]
df["A-CCP"] = df[IKWTR] - df[CURR_CP_COL]

# ===============================
# CHECK RESULT
# ===============================
print("✅ A-PCP and A-CCP calculated successfully")
print(df[[IKWTR, PREV_CP_COL, CURR_CP_COL, "A-PCP", "A-CCP"]].head())


output_file = r"C:\Users\lathi\OneDrive\Data\Extraction Files\CH-3_A-PCP_C-CCP_Extracted 31 1.xlsx"
df.to_excel(output_file, index=False)

print("📁 Extraction file created:")
print(output_file)