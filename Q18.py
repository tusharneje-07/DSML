import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv('./datasets/House Data.csv')
print(list(df.columns))

df.groupby("Category")["price"].agg(["mean","median","min","max","std"])
