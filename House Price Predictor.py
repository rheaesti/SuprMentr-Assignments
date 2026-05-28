import numpy as np
from sklearn.linear_model import LinearRegression

area = np.array([500, 1000, 1500, 2000, 2500]).reshape(-1, 1)
price = np.array([100000, 200000, 300000, 400000, 500000])

model = LinearRegression()

model.fit(area, price)

new_area = int(input("Enter house area: "))
predicted_price = model.predict([[new_area]])

print("Predicted Price:", predicted_price[0])