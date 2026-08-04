import pandas as pd

# ==================================
# FILE PATHS
# ==================================
input_file = r"C:\Users\lathi\OneDrive\Graphs\Unit7 3 Chillers Load vs Date.xlsx"
output_file = r"C:\Users\lathi\OneDrive\Data\Chiller_Combinations_Feb2025 2.xlsx"

# ==================================
# TARGET MONTH (YYYY-MM)
# ==================================
TARGET_MONTH = "2025-02"

# ==================================
# SHEET NAMES
# ==================================
SHEETS = {
    "C1": "CH1_Cleaned",
    "C2": "CH2_Cleaned",
    "C3": "CH3_Cleaned",
}

# ==================================
# LOAD & FILTER EACH CHILLER
# ==================================
dfs = {}
datetime_series = {}

for ch, sheet in SHEETS.items():
    df = pd.read_excel(input_file, sheet_name=sheet)

    # Convert Date and Time
    df["DateTime"] = pd.to_datetime(df["Date and Time"])

    # Filter for target month
    df["Month"] = df["DateTime"].dt.to_period("M").astype(str)
    df = df[df["Month"] == TARGET_MONTH].reset_index(drop=True)

    # Store DateTime once (from C1)
    if ch == "C1":
        datetime_series["DateTime"] = df["DateTime"]

    # Keep only Load_% column
    dfs[ch] = df[["Load_%"]].rename(columns={"Load_%": ch})

# ==================================
# ALIGN ROW COUNTS (INDEX-BASED)
# ==================================
min_len = min(len(dfs["C1"]), len(dfs["C2"]), len(dfs["C3"]))

for ch in dfs:
    dfs[ch] = dfs[ch].iloc[:min_len]

datetime_series["DateTime"] = datetime_series["DateTime"].iloc[:min_len]

# ==================================
# BUILD COMBINATION DATAFRAME
# ==================================
df_comb = pd.concat(
    [
        datetime_series["DateTime"],
        dfs["C1"],
        dfs["C2"],
        dfs["C3"]
    ],
    axis=1
)

df_comb["C1_ON"] = df_comb["C1"] > 20
df_comb["C2_ON"] = df_comb["C2"] > 20
df_comb["C3_ON"] = df_comb["C3"] > 20

# ==================================
# COMBINATION LABEL
# ==================================
def get_combination(row):
    active = []
    if row["C1_ON"]: active.append("C1")
    if row["C2_ON"]: active.append("C2")
    if row["C3_ON"]: active.append("C3")
    return ",".join(active) if active else "None"

df_comb["Combination"] = df_comb.apply(get_combination, axis=1)

# ==================================
# COUNT MINUTES (1 ROW = 1 MINUTE)
# ==================================
summary = (
    df_comb.groupby("Combination")
           .size()
           .reset_index(name="Minutes")
           .sort_values("Minutes", ascending=False)
)

# ✅ ADD HOURS COLUMN
summary["Hours"] = (summary["Minutes"] / 60).round(2)

# ==================================
# SAVE OUTPUT FILE
# ==================================
with pd.ExcelWriter(output_file, engine="openpyxl") as writer:
    summary.to_excel(writer, sheet_name="Minutes_By_Combination", index=False)
    df_comb.to_excel(writer, sheet_name="Row_Wise_Check", index=False)

print("✅ Output file created successfully")
print("📁 File saved at:", output_file)
