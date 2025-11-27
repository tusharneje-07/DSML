import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('./datasets/Diabetes.csv')



df["Age"] = pd.cut(
    df["Age"],
    bins=[20,40,60],
    labels=['Middle Age','Old']
)

categorical_cols = df.select_dtypes(['object','category']).columns
numerical_cols = df.select_dtypes(['int','float']).columns

print(
    df.groupby('Age')["Outcome"].describe()
)

for col in numerical_cols:
    print(col , " => \n",df.groupby('Age', observed=True)[col].describe()
)