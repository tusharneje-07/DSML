import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv('./datasets/IRIS.csv')

numeric_type = df.select_dtypes(include=['number','int','float']).columns
object_type = df.select_dtypes(include=['object']).columns
boolean_type = df.select_dtypes(include=['bool']).columns

print(numeric_type,object_type,boolean_type)

for column in numeric_type:
    plt.figure(figsize=(10,6))
    plt.hist(df[column].dropna(),bins=30)
    plt.title(f'Histogram of {column}')
    plt.xlabel(column)
    plt.ylabel('Frequency')
    plt.show()