import pandas as pd
import matplotlib.pyplot as plt

# ==================================
# 🔹 LOAD EXCEL (SHEET WITH 50)
# ==================================
file_path = r"C:\Users\lathi\OneDrive\Data\Codes\U3B1 ELE and Load.xlsx"

df = pd.read_excel(
    file_path,
    sheet_name="ELE_PLANEL_KW"
)

print("✅ Data loaded")
print("Shape:", df.shape)

# ==================================
# 🔹 ENSURE DATETIME
# ==================================
df["Date and Time"] = pd.to_datetime(df["Date and Time"])

# ==================================
# 🔹 PLOT 50 vs DATE & TIME
# ==================================
plt.figure(figsize=(14, 5))

plt.plot(
    df["Date and Time"],
    df["Programming_Local_Application_BLOCK_1_ELE_PLANEL_KW"],
    linewidth=0.8
)

plt.xlabel("DateTime")
plt.ylabel("ELE")
plt.title("Graph Of ELE vs DateTime")

plt.grid(True, linestyle="--", alpha=0.5)
plt.tight_layout()
plt.show()
