import pandas as pd
data = [10, 20, 20, 30, 40, 50]

s = pd.Series(data)

print("Mean:", s.mean())

# Median
print("Median:", s.median())

print("Mode:", s.mode()[0])

print("Variance:", s.var())