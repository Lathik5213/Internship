import pandas as pd
import matplotlib.pyplot as plt

# ==================================
# 🔹 LOAD CLEANED DATA
# ==================================
file_path = r"C:\Users\lathi\OneDrive\Data\Extraction Files\CH1_19_37_Cleaned.xlsx"
df = pd.read_excel(file_path)

df["Date and Time"] = pd.to_datetime(df["Date and Time"])

print("✅ Data loaded")
print("Shape:", df.shape)

# ==================================
# 🔹 CREATE DATE COLUMN (DAILY)
# ==================================
df["Date"] = df["Date and Time"].dt.date

# ==================================
# 🔹 DAILY AGGREGATION (MEAN APPROACH)
# ==================================
daily = (
    df.groupby("Date")[["Approach"]]
    .mean()
    .reset_index()
)

# ==================================
# 1️⃣ DAILY LINE PLOT – APPROACH
# ==================================
plt.figure(figsize=(12, 5))

plt.plot(
    daily["Date"],
    daily["Approach"],
    linewidth=1.5,
    color="tab:green"
)

plt.xlabel("Date")
plt.ylabel("Daily Average Approach")
plt.title("Daily Trend – Approach CH-3")
plt.grid(True, linestyle="--", alpha=0.6)
plt.tight_layout()
plt.show()


