import pandas as pd

df = pd.read_csv('./datasets/Titanic.csv')

# Reading Data head
print("Reading Data: \n\n",df.head())

# Reading Data From Index
print("From Index 2 to 5: \n\n",df.iloc[2:6])

# Reading By Selecting Column
print("Column PassengerId and Name: \n\n", df[['PassengerId','Name']])

# Sorting the Data
print("Data Sorted by Age: \n\n", df.sort_values(by='Age'))

# Describing the Data
print("Describing the data: \n\n",df.describe(include='all'))

# Checking Datatypes of Each Column
print("Datatype of Each Column: \n\n",df.dtypes)