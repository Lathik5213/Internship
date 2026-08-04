import pandas as pd
import numpy as np

# Load your existing file
df = pd.read_parquet(r'D:\GDrive\Data\Codes\chiller1_cleaned.parquet')

# 1. Calculate IKWTR
df['IKWTR'] = df['kw'] / df['TR']

# Clean up infinity and NaN values
df['IKWTR'] = df['IKWTR'].replace([np.inf, -np.inf], np.nan)
df = df.dropna(subset=['IKWTR'])

# 2. Reset the index to make it clean (0, 1, 2...) and drop the old disjointed one
df = df.reset_index(drop=True)

# 3. Save to a new file (or overwrite) WITHOUT the index column
# Added index=False to prevent the __index_level_0__ column
df.to_parquet(r'D:\GDrive\Data\Codes\chiller1_cleaned.parquet', index=False)

print("IKWTR calculated and saved successfully without the index column!")