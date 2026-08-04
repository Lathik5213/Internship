import pandas as pd

# 1. SET YOUR PATHS
# Path to your existing refined Parquet file
parquet_file = r"D:\GDrive\Data\Codes\chiller1_cleaned.parquet"

# Path where you want to save the new Excel file
excel_output = r"D:\GDrive\Data\Codes\chiller1_cleaned.xlsx"


print("Reading Parquet file...")
# 2. READ THE PARQUET FILE
df = pd.read_parquet(parquet_file)

print(f"Converting {len(df):,} rows to Excel... Please wait...")
# 3. EXPORT TO EXCEL
# index=False prevents pandas from creating an extra column for row numbers
df.to_excel(excel_output, index=False)

print("-" * 50)
print(f"SUCCESS: File converted and saved!")
print(f"Excel Path: {excel_output}")
print("-" * 50)