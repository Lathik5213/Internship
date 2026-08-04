import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.ticker import MaxNLocator

# ==================================
# 🔴 HARD RESET MATPLOTLIB STATE
# ==================================
plt.close("all")
plt.rcdefaults()

# ==================================
# 🔹 FILE PATH
# ==================================
file_path = r"C:\Users\lathi\OneDrive\Data\3 Chillers Unit 7 Load vs Date.xlsx"


# ==================================
# 🔹 LOAD CLEANED DATA
# ==================================
df_ch1 = pd.read_excel(file_path, sheet_name="CH1_Cleaned")
df_ch2 = pd.read_excel(file_path, sheet_name="CH2_Cleaned")
df_ch3 = pd.read_excel(file_path, sheet_name="CH3_Cleaned")

# ==================================
# 🔹 FINANCIAL YEAR RANGE
# ==================================
start_date = pd.Timestamp("2024-04-01")
end_date   = pd.Timestamp("2025-03-31")

# ==================================
# 🔹 MONTHLY RAW LOAD FUNCTION
# ==================================
def monthly_raw_load(df):
    df = df.copy()
    df["DateTime"] = pd.to_datetime(df["Date and Time"], errors="coerce")
    df = df[(df["DateTime"] >= start_date) & (df["DateTime"] <= end_date)]
    df["Month"] = df["DateTime"].dt.strftime("%Y-%m")
    return df.groupby("Month", as_index=True)["Load_%"].sum()

# ==================================
# 🔹 CALCULATE MONTHLY LOAD
# ==================================
ch1 = monthly_raw_load(df_ch1)
ch2 = monthly_raw_load(df_ch2)
ch3 = monthly_raw_load(df_ch3)

monthly = pd.concat([ch1, ch2, ch3], axis=1)
monthly.columns = ["CH1", "CH2", "CH3"]
monthly = monthly.fillna(0).sort_index()

# ==================================
# 🔹 STACKED BAR PLOT (RAW VALUES)
# ==================================
months = monthly.index.tolist()
x = np.arange(len(months))

fig, ax = plt.subplots(figsize=(14, 7))

ax.bar(x, monthly["CH1"], label="Chiller 1")
ax.bar(x, monthly["CH2"], bottom=monthly["CH1"], label="Chiller 2")
ax.bar(
    x,
    monthly["CH3"],
    bottom=monthly["CH1"] + monthly["CH2"],
    label="Chiller 3"
)

# ==================================
# 🔹 LABELS INSIDE BARS (RAW NUMBERS)
# ==================================
for i in range(len(months)):
    if monthly.iloc[i, 0] > 0:
        ax.text(i, monthly.iloc[i, 0] / 2, f"{monthly.iloc[i, 0]:.2f}",
                ha="center", va="center", fontsize=9)

    if monthly.iloc[i, 1] > 0:
        ax.text(i,
                monthly.iloc[i, 0] + monthly.iloc[i, 1] / 2,
                f"{monthly.iloc[i, 1]:.2f}",
                ha="center", va="center", fontsize=9)

    if monthly.iloc[i, 2] > 0:
        ax.text(i,
                monthly.iloc[i, 0] + monthly.iloc[i, 1] + monthly.iloc[i, 2] / 2,
                f"{monthly.iloc[i, 2]:.2f}",
                ha="center", va="center", fontsize=9)

# ==================================
# 🔹 TOTAL ON TOP (RAW)
# ==================================
totals = monthly.sum(axis=1)
for i, t in enumerate(totals):
    ax.text(i, t, f"{t:.2f}", ha="center", va="bottom",
            fontsize=10, fontweight="bold")

# ==================================
# 🔹 FORCE RAW Y-AXIS (NO % EVER)
# ==================================
ax.yaxis.set_major_locator(MaxNLocator(integer=False))
ax.ticklabel_format(style="plain", axis="y", useOffset=False)

# ==================================
# 🔹 FINAL FORMATTING
# ==================================
ax.set_xticks(x)
ax.set_xticklabels(months, rotation=45)
ax.set_xlabel("Month (Date & Time)")
ax.set_ylabel("Load (RAW VALUES)")
ax.set_title("Monthly Load Usage of 3 Chillers (RAW DATA)")
ax.legend()
ax.grid(axis="y")

plt.tight_layout()
plt.show()
