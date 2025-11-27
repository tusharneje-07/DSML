import pandas as pd

df = pd.read_csv('./datasets/Telecom Churn.csv')

# Minimum and Maximum Values
print("Minimum Values: \n\n",df.min(numeric_only=True))
print("Maximum Values: \n\n",df.max(numeric_only=True))

# Mean, Median, and Mode
print("Mean Values: \n\n",df.mean(numeric_only=True))
print("Median Values: \n\n",df.median(numeric_only=True))
print("Mode Values: \n\n",df.mode().iloc[0]) 

# Standard Deviation and Variance
print("Standard Deviation: \n\n",df.std(numeric_only=True))
print("Variance: \n\n",df.var(numeric_only=True))

print("Quartiles: \n\n", df.quantile(0.25, numeric_only=True))  # Quartiles
