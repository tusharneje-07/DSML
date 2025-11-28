import pandas as pd
import re

df = pd.read_csv('./datasets/House Data.csv')

# Extract only numeric part of price
df['price_clean'] = df['price'].str.replace(r'[^0-9]', '', regex=True).astype(float)

# Clean area
df['area_clean'] = df['GrossSquareMeters'].str.replace(r'[^0-9]', '', regex=True)
df['area_clean'] = pd.to_numeric(df['area_clean'])

# Group by district and compute statistics
group_stats = df.groupby('district')[['price_clean','area_clean']].agg(['mean','median','min','max','std'])
print(group_stats)
