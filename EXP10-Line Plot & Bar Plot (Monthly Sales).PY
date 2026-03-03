import matplotlib.pyplot as plt

n = int(input("Enter number of months: "))

months = []
sales = []

for i in range(n):
    month = input("Enter month name: ")
    value = float(input("Enter sales value: "))
    months.append(month)
    sales.append(value)

# Line Plot
plt.figure()
plt.plot(months, sales, marker='o')
plt.title("Monthly Sales - Line Plot")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.show()

# Bar Plot
plt.figure()
plt.bar(months, sales)
plt.title("Monthly Sales - Bar Plot")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.show()