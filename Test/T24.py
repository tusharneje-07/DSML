import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('./datasets/Ecommerce Customers.csv')

print(df.nunique())
# print(df.dtypes)
print(df.isnull().sum() / len(df) * 100)

numeric_types = df.select_dtypes(['int','float']).columns
object_types = df.select_dtypes(['object','category']).columns
boolean_types = df.select_dtypes(['bool']).columns

for col in numeric_types:
    df[numeric_types] = df[numeric_types].fillna(df[numeric_types].mean())

print(df.isnull().sum())