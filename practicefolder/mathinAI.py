
import numpy as np

from sklearn.linear_model import LinearRegression

# Training data
# House sizes in square feet
X = np.array([[500], [1000], [1500], [2000]])

# House prices in dollars
y = np.array([50000, 100000, 150000, 200000])

# Create AI model
model = LinearRegression()

# Train the AI model
model.fit(X, y)

# Predict price of a 1200 sq. ft. house
prediction = model.predict([[1200]])

print("Predicted house price:", prediction[0])
