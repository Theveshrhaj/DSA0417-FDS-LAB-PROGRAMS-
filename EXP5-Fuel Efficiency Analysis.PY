import numpy as np

n = int(input("Enter number of car models: "))

fuel = []
for i in range(n):
    mpg = float(input(f"Enter fuel efficiency of car {i+1}: "))
    fuel.append(mpg)

fuel = np.array(fuel)

print("Average Fuel Efficiency:", np.mean(fuel))

i1 = int(input("Enter first car index (starting from 0): "))
i2 = int(input("Enter second car index (starting from 0): "))

improvement = ((fuel[i2] - fuel[i1]) / fuel[i1]) * 100

print("Percentage Improvement:", improvement, "%")