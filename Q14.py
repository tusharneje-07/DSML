import pandas as pd
df = pd.read_csv('./datasets/Covid Vaccine Statewise.csv')

print(df['Male (Doses Administered)'].sum())
print(df['Female (Doses Administered)'].sum())
