import numpy as np

house_data = np.genfromtxt("house_data.csv", delimiter=",", skip_header=1)

houses = house_data[house_data[:, 0] > 4]
avg_price = np.mean(houses[:, 2])

print("Average sale price of houses with more than 4 bedrooms:", avg_price)
