import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# ==================================
# 🔹 FILE PATH
# ==================================
file_path = r"C:\Users\lathi\OneDrive\Data\Extraction_File_Cleaned.xlsx"

# ==================================
# 🔹 LOAD CLEANED DATA
# ==================================
df_ch1 = pd.read_excel(file_path, sheet_name="CH1_Cleaned")
df_ch2 = pd.read_excel(file_path, sheet_name="CH2_Cleaned")

# ==================================
# 🔹 FINANCIAL YEAR RANGE
# ==================================
start_date = pd.to_datetime("2024-04-01")
end_date   = pd.to_datetime("2025-03-31")

# ==================================
# 🔹 MONTHLY LOAD (RAW VALUES)
# ==================================
def monthly_sum(df):
    df["DateTime"] = pd.to_datetime(df["Date and Time"])
    df = df[(df["DateTime"] >= start_date) & (df["DateTime"] <= end_date)]
    df["Month"] = df["DateTime"].dt.to_period("M").astype(str)
    return df.groupby("Month")["Load_%"].sum()

# ==================================
# 🔹 CALCULATE MONTHLY LOAD
# ==================================
ch1_month = monthly_sum(df_ch1)
ch2_month = monthly_sum(df_ch2)

monthly_load = pd.concat([ch1_month, ch2_month], axis=1)
monthly_load.columns = ["CH1", "CH2"]
monthly_load = monthly_load.fillna(0).sort_index()

# ==================================
# 🔹 STACKED BAR PLOT
# ==================================
months = monthly_load.index
x = np.arange(len(months))

plt.figure(figsize=(14, 7))

bar1 = plt.bar(x, monthly_load["CH1"], label="Chiller 1")
bar2 = plt.bar(x, monthly_load["CH2"],
               bottom=monthly_load["CH1"], label="Chiller 2")

# ==================================
# 🔹 VALUES INSIDE BARS (RAW NUMBERS)
# ==================================
def add_labels(values, bottoms):
    for i, val in enumerate(values):
        if val > 0:
            plt.text(
                i,
                bottoms[i] + val / 2,
                f"{val:.2f}",   # 👈 NO %
                ha="center",
                va="center",
                fontsize=9
            )

add_labels(monthly_load["CH1"], np.zeros(len(months)))
add_labels(monthly_load["CH2"], monthly_load["CH1"])

# ==================================
# 🔹 TOTAL ON TOP (RAW)
# ==================================
totals = monthly_load.sum(axis=1)

for i, total in enumerate(totals):
    plt.text(
        i,
        total,
        f"{total:.2f}",   # 👈 NO %
        ha="center",
        va="bottom",
        fontsize=10,
        fontweight="bold"
    )

# ==================================
# 🔹 FINAL FORMATTING
# ==================================
plt.xlabel("Month (Date & Time)")
plt.ylabel("Load (raw value)")
plt.title("Monthly Load Usage of 2 Chillers (FY 2024–25)")
plt.xticks(x, months, rotation=45)
plt.legend()
plt.grid(axis="y")

plt.tight_layout()
plt.show()
