import numpy as np

sales = np.array([
    [120, 150, 130],
    [200, 210, 190],
    [350, 340, 360]
])

avg_price = np.mean(sales)

print("Sales data:")
print(sales)
print("Average price of all products sold:", round(avg_price, 2))
