import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Load your file
df = pd.read_parquet(r"D:\GDrive\Data\Codes\Chiller1_March29_Final_Comparison.parquet")

# Ensure column names are correct
sensor_column = 'lt'      
error_column = 'Error_Gap'

# 2. CREATE THE LINE GRAPH
plt.figure(figsize=(12, 6))

# Plotting the Error Gap as a line over time/index
sns.lineplot(data=df, y=error_column, x=df.index, color='red', label='Error Magnitude', alpha=0.8)

# Adding the LT sensor on a second axis to show how they move together
ax2 = plt.twinx()
sns.lineplot(data=df, y=sensor_column, x=df.index, color='blue', label='LT Sensor Reading', ax=ax2, alpha=0.5)

plt.title('Time-Series Proof: LT Sensor vs. Error Fluctuation', fontsize=14)
plt.xlabel('Time (Data Points)', fontsize=12)
plt.ylabel('Error Magnitude', color='red')
ax2.set_ylabel('LT Sensor Reading (°C)', color='blue')

# Final formatting
plt.grid(True, alpha=0.3)
plt.savefig('Line_Graph_Proof_Review4.png', dpi=300)
plt.show()

# 4. STATISTICAL PROOF
corr_value = df[sensor_column].corr(df[error_column])
print(f"The mathematical correlation is: {corr_value:.4f}")