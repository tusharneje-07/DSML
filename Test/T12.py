import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('./datasets/IRIS.csv')

numeric_types = df.select_dtypes(['int','float']).columns   
object_types = df.select_dtypes(['object','category']).columns
boolean_types = df.select_dtypes(['bool']).columns

for col in numeric_types:
    plt.figure(figsize=(10,5))
    plt.boxplot(df[col])
    plt.title(f"Boxplot for {col}")
    plt.xlabel(col)
    plt.ylabel("Frequency")
    plt.show()