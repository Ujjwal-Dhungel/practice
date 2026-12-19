from sklearn.datasets import load_iris

iris = load_iris()

X = iris.data
y = iris.target

print("Dataset shape:", X.shape)
print("Target shape:", y.shape)
print("Feature names:", iris.feature_names)


print("First 5 input records:")
print(X[:5])

print("First 5 target values:")
print(y[:5])
