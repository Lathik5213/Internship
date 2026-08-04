import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# ==================================
# 🔹 LOAD DATA (WITH Load_% COLUMN)
# ==================================
file_path = r"C:\Users\lathi\OneDrive\Data\Extraction Files\CH-3 TR_LOAD Cleaned.xlsx"
sheet_name = "Sheet2_27_29_28_Final"

df = pd.read_excel(file_path, sheet_name=sheet_name)

print("✅ Data loaded")
print("Shape:", df.shape)

# ==================================
# 🔹 DEFINE COLUMN NAMES (FILL THESE)
# ==================================
LOAD_COL = "Load_%"           # already calculated
COL_65   = "Programming_Local_Application_WET_BULB"   # ← put column 65 name here

# ==================================
# 🔹 CHECK REQUIRED COLUMNS
# ==================================
for col in [LOAD_COL, COL_65]:
    if col not in df.columns:
        raise ValueError(f"Missing column: {col}")

# ==================================
# 🔹 CREATE LOAD % BINS
# ==================================
bin_width = 10
max_load = df[LOAD_COL].max()

bins = np.arange(0, max_load + bin_width, bin_width)

df["Load_Bin"] = pd.cut(df[LOAD_COL], bins=bins, right=False)

# ==================================
# 🔹 AGGREGATE COLUMN 65 (MEAN PER BIN)
# ==================================
bar_data = (
    df.groupby("Load_Bin")[COL_65]
    .mean()
    .reset_index()
)

bar_data["Load_Bin"] = bar_data["Load_Bin"].astype(str)

print(bar_data)

# ==================================
# 🔹 BAR GRAPH
# ==================================
plt.figure(figsize=(12, 5))

plt.bar(
    bar_data["Load_Bin"],
    bar_data[COL_65]
)

plt.xlabel("Load % Range")
plt.ylabel(COL_65)
plt.title(f"Load % vs {COL_65} (Average per Load Bin)")

plt.xticks(rotation=45)
plt.grid(axis="y", linestyle="--", alpha=0.6)
plt.tight_layout()
plt.show
