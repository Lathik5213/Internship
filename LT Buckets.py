import pandas as pd

# =====================================================================
# 🛠️ CONFIGURATION BOX: CHANGE YOUR DETAILS HERE FOR EACH UNIT
# =====================================================================
# 1. Put the exact column name for the Leaving Temperature inside the quotes:
LT_COLUMN_NAME = "lt"

# 2. Put the full path to your Excel training file inside the quotes:
FILE_PATH = r"D:\GDrive\Data\Codes\Chiller1_March29_Final_Comparison.parquet"
# =====================================================================


print(f"Loading data from: {FILE_PATH}...")
# Load the Excel file
df = pd.read_parquet(FILE_PATH)

# Verify the column exists to prevent crash errors
if LT_COLUMN_NAME not in df.columns:
    raise KeyError(f"Error: The column '{LT_COLUMN_NAME}' was not found in the file. Please check the spelling in the configuration box.")

print(f"Analyzing temperature distribution for column: {LT_COLUMN_NAME}\n")

# Create 1-degree buckets from 0 to 15
bins = list(range(16))  # Generates [0, 1, 2, 3, ..., 15]
labels = [f"{bins[i]}-{bins[i+1]}" for i in range(len(bins)-1)] # ['0-1', '1-2', ..., '14-15']

# Bin the data dynamically using the configured column name
df['lt_bucket'] = pd.cut(df[LT_COLUMN_NAME], bins=bins, labels=labels, include_lowest=True)

# Calculate total counts and percentage share for each bucket
counts = df['lt_bucket'].value_counts().sort_index()
percentages = df['lt_bucket'].value_counts(normalize=True).sort_index() * 100

# Combine into a clean distribution report
distribution_report = pd.DataFrame({
    'Total Data Points': counts,
    'Percentage Share (%)': percentages.round(2)
})

# Print the final standardized report
print("=" * 60)
print(f"     CHILLER TEMPERATURE FREQUENCY REPORT")
print(f"     Target Column: {LT_COLUMN_NAME}")
print("=" * 60)
print(distribution_report)
print("=" * 60)
print(f"Total rows analyzed: {len(df):,}")
print("=" * 60)