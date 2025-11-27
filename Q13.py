import pandas as pd
df = pd.read_csv('./datasets/Covid Vaccine Statewise.csv')

df = df[df["State"] == 'India']
first_dose = df.groupby('State')['First Dose Administered'].sum().astype(int).sort_values(ascending=False).to_frame("First Dose Vaccinated")
second_dose = df.groupby('State')['Second Dose Administered'].sum().astype(int).sort_values(ascending=False).to_frame("Second Dose Vaccinated")

print("Total First Dose Administered by State: \n\n", first_dose[['First Dose Vaccinated']])