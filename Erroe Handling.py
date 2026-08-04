import pandas as pd
from sklearn.metrics import r2_score, mean_absolute_error

# 1. LOAD THE DATA
# Using 'r' before the path helps avoid errors with backslashes
file_path = r"D:\GDrive\Data\Codes\Chiller1_March29_Final_Comparison.parquet"
df = pd.read_parquet(file_path)

# --- FINAL DATA EXPORT & COLUMN RENAMING ---

# 1. Applying the filters using your specific lowercase column names
# We remove non-operational time and sensor glitches
df_refined = df[
    (df['flow'] > 0) &             # Keeps the ~963 points of active operation
    (df['Actual_IKWTR'] < 1.0) &   # Removes the '08:56 AM' type spikes
    (df['delta_t'] > 2.0)          # Removes sensor hunting noise
].copy()

# 2. Renaming the column from Actual_IKWTR to IKWTR
# This ensures it matches the format of your original input/training files
df_refined = df_refined.rename(columns={'Actual_IKWTR': 'IKWTR'})

# 3. Saving the high-quality dataset to a new Parquet file
output_path = r"D:\GDrive\Data\Codes\Chiller1_March29_Refined_Analysis.parquet"
df_refined.to_parquet(output_path)

print("-" * 30)
print("SUCCESS: Refined file saved to D: drive.")
print(f"Renamed 'Actual_IKWTR' to 'IKWTR'")
print(f"Final Count for Review 4: {len(df_refined)} points.")
print("-" * 30)