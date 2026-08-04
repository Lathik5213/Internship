import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# ==================================
# 🔹 LOAD CLEANED DATA (WITH Load_%)
# ==================================
file_path = r"C:\Users\lathi\OneDrive\Data\Extraction Files\CH-3 TR_LOAD Calculated.xlsx"

df = pd.read_excel(file_path)

print("✅ Data loaded")
print("Shape:", df.shape)

# ==================================
# 🔹 CHECK Load_% COLUMN EXISTS
# ==================================
if "Load_%" not in df.columns:
    raise ValueError("❌ Load_% column not found. Run calculation code first.")

# ==================================
# 🔹 CREATE LOAD % BINS
# ==================================
bin_width = 10
max_load = df["Load_%"].max()

bins = np.arange(0, max_load + bin_width, bin_width)

df["Load_Bin"] = pd.cut(df["Load_%"], bins=bins, right=False)

# ==================================
# 🔹 FREQUENCY COUNT
# ==================================
load_distribution = (
    df["Load_Bin"]
    .value_counts()
    .sort_index()
    .reset_index()
)

load_distribution.columns = ["Load_%_Range", "Frequency"]

print(load_distribution)

# ==================================
# 🔹 PLOT GRAPH
# ==================================
plt.figure(figsize=(12, 5))

plt.bar(
    load_distribution["Load_%_Range"].astype(str),
    load_distribution["Frequency"]
)

plt.xlabel("Load % Range")
plt.ylabel("Number of Occurrences")
plt.title("Load % vs Frequency of Occurrence CH-3")

plt.xticks(rotation=45)
plt.grid(axis="y", linestyle="--", alpha=0.6)
plt.tight_layout()
plt.show()
