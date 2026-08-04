import pandas as pd
import numpy as np

# ==================================
# 🔹 LOAD YOUR MAIN DATAFILE
# ==================================
df = pd.read_excel(
    r"C:\Users\lathi\OneDrive\Data\Codes\CH-3 PCP cal 31 1.xlsx"
)


cp_file = r"C:\Users\lathi\OneDrive\Data\Combined_performance_matrixU7.xlsx"

cp_df_0_to_6_5 = pd.read_excel(cp_file, sheet_name="6 deg C")
cp_df_6_5_to_7 = pd.read_excel(cp_file, sheet_name="6.5 deg C")
cp_df_7_to_7_5 = pd.read_excel(cp_file, sheet_name="7 deg C")
cp_df_7_5_to_8 = pd.read_excel(cp_file, sheet_name="7.5 deg C")


# ==================================
# 🔹 FUNCTION TO CALCULATE COMMITTED PERFORMANCE
# ==================================
def get_committed_performance(set_point, wet_bulb, load):

        # Select correct CP table based on set point
    if 5.5 <= set_point <= 6.5:
        cp_df = cp_df_0_to_6_5
    elif 6.5 < set_point <= 7:
        cp_df = cp_df_6_5_to_7
    elif 7 < set_point <= 7.5:
        cp_df = cp_df_7_to_7_5
    elif 7.5 < set_point <= 8:
        cp_df = cp_df_7_5_to_8
    else:
        return np.nan

    # Row axis → Wet Bulb
    row_vals = pd.to_numeric(
        cp_df.iloc[:, 0],
        errors="coerce"
    ).to_numpy()

    # Column axis → Load (TR %)
    col_vals = pd.to_numeric(
        cp_df.columns[1:],
        errors="coerce"
    ).to_numpy()

    # Find nearest indices
    row_idx = np.abs(row_vals - wet_bulb).argmin()
    col_idx = np.abs(col_vals - load).argmin()

    # Extract committed performance
    return cp_df.iloc[row_idx, col_idx + 1]

# ==================================
# 🔹 APPLY FUNCTION TO YOUR DATAFRAME
# ==================================
df["Current Committed_Performance"] = df.apply(
    lambda x: get_committed_performance(
        x["Programming_CH_3_CHW_T_L_SP_LOCAL"],   # <-- must exist in YOUR df
        x["New_WB"],    # <-- must exist in YOUR df
        x["Load"]        # <-- must exist in YOUR df
    ),
    axis=1
)

print("✅ Current Committed_Performance calculated successfully")
print(df[["Programming_CH_3_CHW_T_L_SP_LOCAL", "New_WB", "Load", "Current Committed_Performance"]].head())

# ==================================
# 🔹 EXPORT RESULT
# ==================================
output_file = "CH-3 CCP cal 31 1.xlsx"
df.to_excel(output_file, index=False)

print("📁 File saved:", output_file)
