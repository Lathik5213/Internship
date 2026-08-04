import pandas as pd
import numpy as np

# ===============================
# LOAD EXCEL FILE
# ===============================
input_file = r"C:\Users\lathi\OneDrive\Data\Extraction Files\CH-3_A-PCP_C-CCP_Extracted 31 1.xlsx"
df = pd.read_excel(input_file)

# ===============================
# COLUMN NAMES (CHANGE ONLY IF NEEDED)
# ===============================
AP_COL = "A-PCP"   # AP = A-PCP
AC_COL = "A-CCP"   # AC = A-CCP

# ===============================
# ENSURE NUMERIC
# ===============================
df[AP_COL] = pd.to_numeric(df[AP_COL], errors="coerce")
df[AC_COL] = pd.to_numeric(df[AC_COL], errors="coerce")

# ===============================
# CALCULATIONS
# ===============================
# (AP - AC) / AP
df["(AP-AC)/AP"] = (df[AP_COL] - df[AC_COL]) / df[AP_COL].replace(0, np.nan)

# (AP - AC) / AC
df["(AP-AC)/AC"] = (df[AP_COL] - df[AC_COL]) / df[AC_COL].replace(0, np.nan)

print("✅ Relative difference columns calculated")
print(df[[AP_COL, AC_COL, "(AP-AC)/AP", "(AP-AC)/AC"]].head())

# ===============================
# EXPORT / EXTRACTION FILE
# ===============================
output_file = r"C:\Users\lathi\OneDrive\Data\Extraction Files\CH-3 Final Difference 31 1.xlsx"
df.to_excel(output_file, index=False)

print("📁 Extraction file created:")
print(output_file)
