import pandas as pd

data = [10, 20, 30, 40, 50, 60, 70]

s = pd.Series(data)

range_value = s.max() - s.min()
print("Range:", range_value)

Q1 = s.quantile(0.25)
Q2 = s.quantile(0.50)  # Median
Q3 = s.quantile(0.75)

print("Q1 (25%):", Q1)
print("Q2 (Median):", Q2)
print("Q3 (75%):", Q3)