import pandas as pd

df = pd.read_csv('./datasets/IRIS.csv')

species_list = ["Iris-setosa", "Iris-versicolor", "Iris-virginica"]

for species in species_list:
    species_data = df[df['species'] == species]
    
    print(f"\nStatistics for {species}:")
    
    print(species_data.describe(include=['int','float']))