import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('./datasets/House Data.csv')

df['GrossSquareMeters'] = df['GrossSquareMeters'].replace('m2', '', regex=True).astype(float)

for column in df.select_dtypes(include=['number','float']).columns:
    plt.figure(figsize=(10,6))
    plt.hist(df[column].dropna(), bins='auto')
    plt.title(f'Histogram of {column}')
    plt.xlabel(column)
    plt.ylabel('Frequency')
    plt.show()