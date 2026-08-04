import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# ==================================
# FILE PATH
# ==================================
file_path = r"C:\Users\lathi\OneDrive\Data\3 Chillers Unit 7 Load vs Date.xlsx"

# ==================================
# LOAD CLEANED DATA
# ==================================
df_ch1 = pd.read_excel(file_path, sheet_name="CH1_Cleaned")
df_ch2 = pd.read_excel(file_path, sheet_name="CH2_Cleaned")
df_ch3 = pd.read_excel(file_path, sheet_name="CH3_Cleaned")

# ==================================
# FINANCIAL YEAR RANGE
# ==================================
start_date = pd.to_datetime("2024-04-01")
end_date   = pd.to_datetime("2025-03-31")

# ==================================
# MONTHLY AVERAGE LOAD FUNCTION
# ==================================
def monthly_avg_load(df):
    df = df.copy()

    # Convert Date & Time
    df["DateTime"] = pd.to_datetime(df["Date and Time"])

    # Filter FY
    df = df[(df["DateTime"] >= start_date) & (df["DateTime"] <= end_date)]

    # Extract Month
    df["Month"] = df["DateTime"].dt.to_period("M").astype(str)

    # 🔥 MONTHLY AVERAGE (KEY CHANGE)
    return df.groupby("Month")["Load_%"].mean()

# ==================================
# CALCULATE MONTHLY AVERAGE LOAD
# ==================================
ch1 = monthly_avg_load(df_ch1)
ch2 = monthly_avg_load(df_ch2)
ch3 = monthly_avg_load(df_ch3)

monthly_df = pd.concat([ch1, ch2, ch3], axis=1)
monthly_df.columns = ["CH1", "CH2", "CH3"]
monthly_df = monthly_df.fillna(0).sort_index()

# ==================================
# STACKED BAR GRAPH
# ==================================
months = monthly_df.index
x = np.arange(len(months))

plt.figure(figsize=(14, 7))

plt.bar(x, monthly_df["CH1"], label="Chiller 1")
plt.bar(x, monthly_df["CH2"], bottom=monthly_df["CH1"], label="Chiller 2")
plt.bar(
    x,
    monthly_df["CH3"],
    bottom=monthly_df["CH1"] + monthly_df["CH2"],
    label="Chiller 3"
)

# ==================================
# VALUES INSIDE BARS (AVERAGE LOAD)
# ==================================
for i in range(len(months)):
    if monthly_df.iloc[i, 0] > 0:
        plt.text(i,
                 monthly_df.iloc[i, 0] / 2,
                 f"{monthly_df.iloc[i, 0]:.1f}",
                 ha="center", va="center", fontsize=9)

    if monthly_df.iloc[i, 1] > 0:
        plt.text(i,
                 monthly_df.iloc[i, 0] + monthly_df.iloc[i, 1] / 2,
                 f"{monthly_df.iloc[i, 1]:.1f}",
                 ha="center", va="center", fontsize=9)

    if monthly_df.iloc[i, 2] > 0:
        plt.text(i,
                 monthly_df.iloc[i, 0] + monthly_df.iloc[i, 1] + monthly_df.iloc[i, 2] / 2,
                 f"{monthly_df.iloc[i, 2]:.1f}",
                 ha="center", va="center", fontsize=9)

# ==================================
# TOTAL AVERAGE LOAD ON TOP
# ==================================
totals = monthly_df.sum(axis=1)

for i, total in enumerate(totals):
    plt.text(i,
             total,
             f"{total:.1f}",
             ha="center", va="bottom",
             fontsize=10, fontweight="bold")

# ==================================
# FINAL FORMATTING
# ==================================
plt.xlabel("Month (Date & Time)")
plt.ylabel("Average Load (%)")
plt.title("Monthly Average Load % Usage of 3 Chillers (FY 2024–25)")
plt.xticks(x, months, rotation=45)
plt.legend()
plt.grid(axis="y")

plt.tight_layout()
plt.show()
