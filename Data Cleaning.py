import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import math

# =========================================================
# 🔹 LOAD DATA
# =========================================================
file_path = r"C:\Users\lathi\OneDrive\Data\Extraction Files\JCIHistorian_OneYear_Apr2024_to_Mar2025.xlsx"

df = pd.read_excel(file_path)

print("✅ Data loaded")
print("Initial shape:", df.shape)

# Ensure datetime
df["Date and Time"] = pd.to_datetime(df["Date and Time"])

# =========================================================
# 🔹 COMMON CLEANING + ANALYSIS FUNCTION
# =========================================================
def process_chiller(df, chiller_col, label):

    df = df.copy()

    # ----------------------------
    # CLEAN DATA
    # ----------------------------
    df[[chiller_col, "37"]] = df[[chiller_col, "37"]].replace(0, pd.NA)
    df = df.dropna(subset=[chiller_col, "37"])

    df = df[
        (df[chiller_col] >= 10) & (df[chiller_col] <= 40) &
        (df["37"] >= 10) & (df["37"] <= 40)
    ]

    # Numeric safety
    df[chiller_col] = pd.to_numeric(df[chiller_col], errors="coerce")
    df["37"] = pd.to_numeric(df["37"], errors="coerce")
    df = df.dropna(subset=[chiller_col, "37"])

    # ----------------------------
    # CALCULATE APPROACH
    # ----------------------------
    df["Approach"] = df[chiller_col] - df["37"]
    df = df[(df["Approach"] >= 0) & (df["Approach"] <= 10)]

    print(f"✅ {label} cleaned shape:", df.shape)

    # =====================================================
    # 🔹 GRAPH: CEFT vs APPROACH
    # =====================================================
    slope, intercept = np.polyfit(df["Approach"], df[chiller_col], 1)

    plt.figure(figsize=(9, 6))
    plt.scatter(df["Approach"], df[chiller_col], s=20, alpha=0.4)
    x_vals = np.linspace(df["Approach"].min(), df["Approach"].max(), 100)
    y_vals = slope * x_vals + intercept
    plt.plot(x_vals, y_vals, linewidth=2)

    plt.xlabel("Approach (CEFT − Wet Bulb)")
    plt.ylabel(f"CEFT ({label})")
    plt.title(f"Effect of Approach on CEFT – {label}")
    plt.grid(True, linestyle="--", alpha=0.6)
    plt.tight_layout()
    plt.show()

    # =====================================================
    # 🔹 TOP-5 CEFT RANGES PER APPROACH BIN
    # =====================================================
    df["Approach_Bin"] = np.floor(df["Approach"]).astype(int)

    rows = []

    for a_bin, group in df.groupby("Approach_Bin"):
        min_ceft = math.floor(group[chiller_col].min())
        max_ceft = math.ceil(group[chiller_col].max())

        for ceft in range(min_ceft, max_ceft):
            count = group[
                (group[chiller_col] >= ceft) &
                (group[chiller_col] < ceft + 1)
            ].shape[0]

            if count > 0:
                rows.append({
                    "Approach_Range": f"{a_bin}–{a_bin+1}",
                    "CEFT_Range": f"{ceft}–{ceft+1}",
                    "Data_Points": count
                })

    result = pd.DataFrame(rows)

    top5 = (
        result
        .sort_values(["Approach_Range", "Data_Points"], ascending=[True, False])
        .groupby("Approach_Range")
        .head(5)
        .reset_index(drop=True)
    )

    print(f"✅ Top-5 calculated for {label}")
    return top5


# =========================================================
# 🔹 RUN FOR CHILLER-1 & CHILLER-2
# =========================================================
top5_ch1 = process_chiller(df, "8", "Chiller-1")
top5_ch2 = process_chiller(df, "19", "Chiller-2")

# =========================================================
# 🔹 EXPORT TO EXCEL
# =========================================================
output_file = r"C:\Users\lathi\OneDrive\Data\Extraction Files\Top5_CEFT_Chiller1_Chiller2.xlsx"

with pd.ExcelWriter(output_file, engine="openpyxl") as writer:
    top5_ch1.to_excel(writer, sheet_name="Chiller_1_Top5", index=False)
    top5_ch2.to_excel(writer, sheet_name="Chiller_2_Top5", index=False)

print("✅ Excel exported successfully")
print("📁 File:", output_file)
print("📄 Sheets: Chiller_1_Top5, Chiller_2_Top5")
