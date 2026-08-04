import pandas as pd
import matplotlib.pyplot as plt

# ==================================
# OUTPUT FILE PATH
# ==================================
output_file = r"C:\Users\lathi\OneDrive\Data\Chiller_Combinations_Feb2025 2.xlsx"

# ==================================
# READ SUMMARY SHEET
# ==================================
summary_df = pd.read_excel(
    output_file,
    sheet_name="Minutes_By_Combination"
)

# ==================================
# FIX: PRESERVE 'None' COMBINATION
# ==================================
summary_df["Combination"] = summary_df["Combination"].fillna("None")
summary_df["Combination"] = summary_df["Combination"].astype(str)

# (Optional) sort by hours descending
summary_df = summary_df.sort_values("Hours", ascending=False)

# ==================================
# BAR GRAPH: Combination vs Hours
# ==================================
plt.figure(figsize=(12, 6))

bars = plt.bar(
    summary_df["Combination"],
    summary_df["Hours"]
)

plt.xlabel("Chiller Combination")
plt.ylabel("Hours")
plt.title("Chiller Operating Hours by Combination")

plt.xticks(rotation=45)
plt.grid(axis="y")

# ==================================
# ADD HOURS LABELS ON TOP
# ==================================
for bar in bars:
    height = bar.get_height()
    plt.text(
        bar.get_x() + bar.get_width() / 2,
        height,
        f"{height:.2f} hrs",
        ha="center",
        va="bottom",
        fontsize=9,
        fontweight="bold"
    )

plt.tight_layout()
plt.show()
