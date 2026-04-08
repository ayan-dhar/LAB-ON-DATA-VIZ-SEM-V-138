import pandas as pd


data = {
    "Name": ["Ayan", "Rahul", "Priya", "Neha"],
    "Age": [20, 21, 19, 22],
    "Graduation Percentage": [85, 78, 92, 88]
}

df = pd.DataFrame(data)


print("DataFrame:\n", df)

avg_age = df["Age"].mean()
print("\nAverage Age:", avg_age)

avg_percentage = df["Graduation Percentage"].mean()
print("Average Percentage:", avg_percentage)

print("\nStatistical Summary:\n", df.describe())