import matplotlib.pyplot as plt

n = int(input("Enter number of months: "))

months = []
temperature = []
rainfall = []

for i in range(n):
    month = input("Enter month: ")
    temp = float(input("Enter temperature: "))
    rain = float(input("Enter rainfall: "))
    
    months.append(month)
    temperature.append(temp)
    rainfall.append(rain)

# Line Plot for Temperature
plt.figure()
plt.plot(months, temperature, marker='o')
plt.title("Monthly Temperature")
plt.show()

# Scatter Plot for Rainfall
plt.figure()
plt.scatter(months, rainfall)
plt.title("Monthly Rainfall")
plt.show()