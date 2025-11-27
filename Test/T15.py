import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
# sns.set(style="whitegrid")

df = pd.read_csv('datasets/Titanic.csv')

# Survival Rate by Age
sns.countplot(data=df, x='Age',hue="Survived")
plt.title("Survival Rate By Age")
plt.show()

# Survival Rate by Passanger Class
sns.countplot(data=df, x='Pclass', hue="Survived")
plt.title("Survival Rate By Age")
plt.show()

# Survival Rate by Gender
sns.countplot(data=df, x='Sex', hue="Survived")
plt.title("Survival Rate By Gender")
plt.show()

# Survival Rate by Port of Embark
sns.countplot(data=df, x='Embarked', hue="Survived")
plt.title("Survival Rate By Port of Embarked")
plt.show()

# PairPlot
sns.pairplot(df[["Survived", "Pclass", "Age", "Fare"]], hue="Survived")
plt.show()


