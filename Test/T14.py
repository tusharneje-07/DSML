import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('./datasets/Covid Vaccine Statewise.csv')


male = df['Male (Doses Administered)'].sum().astype('int')
female = df['Female (Doses Administered)'].sum().astype('int')


print(male)
print(female)