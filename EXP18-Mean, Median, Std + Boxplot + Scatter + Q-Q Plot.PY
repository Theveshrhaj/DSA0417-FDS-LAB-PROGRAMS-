import pandas as pd
import matplotlib.pyplot as plt
import scipy.stats as stats

# Sample data (you can modify)
age = list(map(int, input("Enter ages: ").split()))
fat = list(map(float, input("Enter %fat values: ").split()))

df = pd.DataFrame({"Age": age, "Fat": fat})

print("\nMean:\n", df.mean())
print("\nMedian:\n", df.median())
print("\nStandard Deviation:\n", df.std())

# Boxplot
df.plot(kind="box")
plt.show()

# Scatter Plot
plt.scatter(df["Age"], df["Fat"])
plt.xlabel("Age")
plt.ylabel("%Fat")
plt.show()

# Q-Q Plot
stats.probplot(df["Fat"], dist="norm", plot=plt)
plt.show()