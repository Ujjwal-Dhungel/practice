import pandas as pd

from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error, r2_score

# Create dataset
data = {
    "Size": [500, 700, 900, 1100, 1300, 1500, 1700, 1900],
    "Price": [10, 14, 18, 22, 26, 30, 34, 38]
}

df = pd.DataFrame(data)

# Separate features and target
X = df[["Size"]]
y = df["Price"]

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42
)

# Create model
model = LinearRegression()

# Train model
model.fit(X_train, y_train)

# Predictions
y_pred = model.predict(X_test)

# Model parameters
print("Weight:", model.coef_)
print("Bias:", model.intercept_)

# Evaluation
print("MSE:", mean_squared_error(y_test, y_pred))
print("R2 Score:", r2_score(y_test, y_pred))

# New prediction
new_house = pd.DataFrame({"Size": [2000]})

prediction = model.predict(new_house)

print("Predicted Price:", prediction[0])