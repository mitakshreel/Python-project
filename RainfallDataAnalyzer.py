import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

np.random.seed(42)
months = pd.date_range(start='2023-01-01', periods=12, freq='M')
rainfall_data = np.random.uniform(low=20, high=150, size=12)
df = pd.DataFrame({
    'Month': months,
    'Rainfall_mm': rainfall_data
})
display(df)
plt.figure(figsize=(10, 6))
plt.bar(df['Month'].dt.strftime('%b'), df['Rainfall_mm'], color='skyblue')
plt.xlabel('Month')
plt.ylabel('Rainfall (mm)')
plt.title('Monthly Rainfall Data for 2023')
plt.grid(axis='y', linestyle='--', alpha=0.7)
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
