import pandas as pd
import numpy as np
import gc # Garbage collector to keep your i5 RAM clean

# 1. Load the existing 1.5-year cleaned Parquet file
# Parquet is much faster than CSV for files this big
input_file = r"D:\GDrive\Data\Codes\chiller1_cleaned.parquet"
output_file = r"D:\GDrive\Data\Codes\chiller1_cleaned flow less than 40.csv"

try:
    print("Step 1: Loading 1.5 years of data...")
    df = pd.read_parquet(input_file)
    
    # 2. APPLY THE FILTER (Keep only Flow < 40)
    print("Step 2: Filtering to keep ONLY low-flow data (Flow < 40)...")
    df_low_flow = df[df['flow'] < 40].copy()
    
    # 3. REPORT THE RESULTS
    print(f"Original Row Count: {len(df)}")
    print(f"Low-Flow Row Count: {len(df_low_flow)}")

    # 4. SAVE TO EXCEL-READY CSV
    print("Step 3: Saving to CSV...")
    df_low_flow.to_csv(output_file, index=False)
    
    print("-" * 30)
    print(f"SUCCESS: Low-flow data saved to {output_file}")
    print("-" * 30)

    # Free up memory for your i5 laptop
    del df
    del df_low_flow
    gc.collect()

except Exception as e:
    print(f"An error occurred: {e}")