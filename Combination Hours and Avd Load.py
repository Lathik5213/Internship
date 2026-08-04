import pandas as pd
import numpy as np

# ==================================
# FILE PATHS
# ==================================
input_file = r"C:\Users\lathi\OneDrive\Data\Unit7 3 Chillers Load vs Date.xlsx"
output_file = r"C:\Users\lathi\OneDrive\Data\Chiller_Combination_Runtime_With_AvgLoad Jan,Feb 10-02-26.xlsx"

# ==================================
# TARGET MONTHS
# ==================================
TARGET_MONTHS = ["2025-01", "2025-02"]

# ==================================
# SHEETS
# ==================================
SHEETS = {
    "C1": "CH1_Cleaned",
    "C2": "CH2_Cleaned",
    "C3": "CH3_Cleaned",
}

# ==================================
# LOAD DATA
# ==================================
raw = {}

for ch, sheet in SHEETS.items():
    df = pd.read_excel(input_file, sheet_name=sheet)
    df["DateTime"] = pd.to_datetime(df["Date and Time"])
    df["Month"] = df["DateTime"].dt.to_period("M").astype(str)
    raw[ch] = df[["Month", "Load_%"]].reset_index(drop=True)

# ==================================
# PROCESS MONTHS
# ==================================
all_results = []

for month in TARGET_MONTHS:

    dfs = {}
    for ch in raw:
        dfs[ch] = raw[ch][raw[ch]["Month"] == month].reset_index(drop=True)

    min_len = min(len(dfs["C1"]), len(dfs["C2"]), len(dfs["C3"]))
    if min_len == 0:
        continue

    df = pd.DataFrame({
        "C1": dfs["C1"]["Load_%"].iloc[:min_len],
        "C2": dfs["C2"]["Load_%"].iloc[:min_len],
        "C3": dfs["C3"]["Load_%"].iloc[:min_len],
    })

    # ON flags
    df["C1_ON"] = df["C1"] > 20
    df["C2_ON"] = df["C2"] > 20
    df["C3_ON"] = df["C3"] > 20

    # Combination
    def combination(row):
        a = []
        if row["C1_ON"]: a.append("C1")
        if row["C2_ON"]: a.append("C2")
        if row["C3_ON"]: a.append("C3")
        return ",".join(a) if a else "None"

    df["Combination"] = df.apply(combination, axis=1)

    # Load only when ON (else NaN)
    df["Load_C1"] = np.where(df["C1_ON"], df["C1"], np.nan)
    df["Load_C2"] = np.where(df["C2_ON"], df["C2"], np.nan)
    df["Load_C3"] = np.where(df["C3_ON"], df["C3"], np.nan)

    # SUMMARY (THIS IS THE KEY CHANGE)
    summary = (
        df.groupby("Combination")
          .agg(
              Minutes=("Combination", "count"),
              Avg_Load_C1=("Load_C1", "mean"),
              Avg_Load_C2=("Load_C2", "mean"),
              Avg_Load_C3=("Load_C3", "mean"),
          )
          .reset_index()
    )

    summary["Hours"] = (summary["Minutes"] / 60).round(2)
    summary["Avg_Load_C1"] = summary["Avg_Load_C1"].round(2)
    summary["Avg_Load_C2"] = summary["Avg_Load_C2"].round(2)
    summary["Avg_Load_C3"] = summary["Avg_Load_C3"].round(2)
    summary["Month"] = month

    all_results.append(summary)

# ==================================
# FINAL OUTPUT
# ==================================
final_df = pd.concat(all_results, ignore_index=True)
final_df = final_df[
    ["Month", "Combination", "Minutes", "Hours",
     "Avg_Load_C1", "Avg_Load_C2", "Avg_Load_C3"]
]

with pd.ExcelWriter(output_file, engine="openpyxl") as writer:
    final_df.to_excel(writer, sheet_name="Summary", index=False)

print("✅ Correct output generated")
print("📁 File saved at:", output_file)
