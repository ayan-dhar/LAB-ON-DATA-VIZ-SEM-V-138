import pandas as pd

df = pd.read_csv("iris.csv")

species_count = df["species"].value_counts()

print("Number of records for each species:\n")
print(species_count)