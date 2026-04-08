import pandas as pd

# Load dataset
df = pd.read_csv("iris.csv")


print("First 5 Records:\n")
print(df.head())

print("\nLast 5 Records:\n")
print(df.tail())

print("\nRandom 10 Records:\n")
print(df.sample(10))