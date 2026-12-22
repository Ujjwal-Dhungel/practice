import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression

# Step 1: Create dataset
data = {
    'Hours_study': [2, 3, 4, 5, 6, 7, 8, 9, 10],
    'Exam_score': [50, 60, 70, 75, 80, 85, 90, 92, 95]
}

# Step 2: Convert into DataFrame
df = pd.DataFrame(data)
print(df)

# Step 3: Separate features and target
X = df[['Hours_study']]
y = df[['Exam_score']]

# Step 4: Split the dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Step 5: Create the model
model = LinearRegression()

# Step 6: Train the model
model.fit(X_train, y_train)

# Step 7: User input testing
user_input = float(input("Enter the number of hours you study: "))

# Step 8: Predict exam score
predicted_score = model.predict(
    pd.DataFrame({'Hours_study': [user_input]})
)

# Step 9: Print output
print(f"Predicted Exam Score: {predicted_score[0][0]:.2f}")