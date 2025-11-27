import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('./datasets/Covid Vaccine Statewise.csv')

print(df.describe().astype('int'))

print(list(df.columns))

first_dose = df.groupby('State')['First Dose Administered'].sum().astype('int').sort_values(ascending=False)
second_dose = df.groupby('State')['Second Dose Administered'].sum().astype('int').sort_values(ascending=False)
print(first_dose)
print(second_dose)