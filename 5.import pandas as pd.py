import pandas as pd

# Load dataset (Iris dataset)
df = pd.read_csv("iris.csv")

print("Maximum Values:\n")
print(df.max(numeric_only=True))

print("\nMinimum Values:\n")
print(df.min(numeric_only=True))