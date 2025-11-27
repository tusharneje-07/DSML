import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('./datasets/Titanic.csv')

print(df['Fare'].describe())

plt.figure(figsize=(10,6))
plt.boxplot(df['Fare'].dropna(), vert=False)
plt.title('Boxplot of Fare')
plt.xlabel('Fare')
plt.ylabel('Frequency')
plt.show()