import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
sns.set(style="whitegrid")

df = pd.read_csv('./datasets/Titanic.csv')

print(list(df.columns))

# Survival Rate by Gender
df["FamilySize"] = df["SibSp"] + df["Parch"] + 1
sns.pairplot(df[["Survived", "Pclass", "Age", "Fare"]], hue="Sex")
plt.title("Survival Count by Gender")
plt.show()