import pandas as pd

# ==================================
# 🔹 LOAD FILE (ALREADY CLEANED FILE)
# ==================================
input_file = r"C:\Users\lathi\OneDrive\Data\Extraction Files\CH3 New Extraction File 31 1.xlsx"
df = pd.read_excel(input_file)

# ==================================
# 🔹 COLUMN NAMES
# ==================================
ET   = "Programming_CH_3_CHW_R_T"
LT   = "Programming_CH_3_CHW_L_T"
FLOW = "Programming_CH_3_CHW_FLOW"
CEFT = "Programming_CH_3_CEFT_TEMP"
WB   = "Programming_Local_Application_WET_BULB"

# ==================================
# 🔹 CALCULATIONS
# ==================================

# 1️⃣ Delta T = ET - LT
df["Delta_T"] = df[ET] - df[LT]

# 2️⃣ TR = (ET - LT) * Flow / 3.024
df["TR"] = df["Delta_T"] * df[FLOW] / 3.024

# 3️⃣ Load = TR / 1000
df["Load"] = df["TR"] / 1000

# 4️⃣ Load % = Load * 100
df["Load_%"] = df["Load"] * 100

# 5️⃣ Approach = CEFT - WB
df["Approach"] = df[CEFT] - df[WB]

# 6️⃣ Considered Approach (constant)
df["Considered_Approach"] = -12.22

# 7️⃣ New WB = CEFT - Considered Approach
df["New_WB"] = df[CEFT] - df["Considered_Approach"]

print("✅ Calculations completed")
print(df[[
    "Delta_T",
    "TR",
    "Load",
    "Load_%",
    "Approach",
    "Considered_Approach",
    "New_WB"
]].head())

# ==================================
# 🔹 SAVE TO NEW FILE
# ==================================
output_file = r"C:\Users\lathi\OneDrive\Data\Extraction Files\CH-3 New Calculated File 31 1.xlsx"
df.to_excel(output_file, index=False)

print("📁 File saved at:", output_file)
