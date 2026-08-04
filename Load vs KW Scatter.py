import pandas as pd
import matplotlib.pyplot as plt

# ==================================
# 🔹 LOAD DATA (WITH Load_% COLUMN)
# ==================================
file_path = r"C:\Users\lathi\OneDrive\Data\Extraction Files\CH-3 TR_LOAD Cleaned.xlsx"
sheet_name = "Sheet2_27_29_28_Final"   # change if required

df = pd.read_excel(file_path, sheet_name=sheet_name)

print("✅ Data loaded")
print("Shape:", df.shape)

# ==================================
# 🔹 DEFINE COLUMN NAMES (FILL THESE)
# ==================================
LOAD_COL = "Load_%"          # already calculated
COL_65   = "Programming_Local_Application_WET_BULB"  # ← put column 65 name here

# ==================================
# 🔹 BASIC CHECK
# ==================================
required_cols = [LOAD_COL, COL_65]
missing = [c for c in required_cols if c not in df.columns]
if missing:
    raise ValueError(f"Missing columns: {missing}")

# ==================================
# 🔹 GRAPH: LOAD % vs COLUMN 65
# ==================================
plt.figure(figsize=(10, 5))

plt.scatter(
    df[LOAD_COL],
    df[COL_65],
    alpha=0.5,
    s=20
)

plt.xlabel("Load %")
plt.ylabel(COL_65)
plt.title(f"{COL_65} vs Load %")

plt.grid(True, linestyle="--", alpha=0.5)
plt.tight_layout()
plt.show()
