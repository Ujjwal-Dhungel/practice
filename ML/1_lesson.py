from sklearn.linear_model import LinearRegression

# Input data (house sizes)
X = [[1000], [1500], [2000], [2500]]

# Output data (house prices)
y = [100000, 150000, 200000, 250000]

# Create model
model = LinearRegression()

# Train model
model.fit(X, y)

# Predict house price
prediction = model.predict([[3000]])

print(prediction)