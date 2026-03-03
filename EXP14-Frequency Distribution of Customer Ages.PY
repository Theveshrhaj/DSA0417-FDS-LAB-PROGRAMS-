import pandas as pd

n = int(input("Enter number of customers: "))

ages = []

for i in range(n):
    age = int(input("Enter age: "))
    ages.append(age)

df = pd.DataFrame({"Age": ages})

frequency = df["Age"].value_counts()

print("Age Frequency Distribution:")
print(frequency)