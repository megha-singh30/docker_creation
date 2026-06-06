
from sklearn.datasets import load_iris
from sklearn.ensemble import RandomForestClassifier

# Tiny "training" so the example is fully self-contained
X, y = load_iris(return_X_y=True)
model = RandomForestClassifier(n_estimators=10, random_state=42)
model.fit(X, y)

# A new flower's measurements: [sepal_len, sepal_width, petal_len, petal_width]
sample = [[5.1, 3.5, 1.4, 0.2]]
pred = model.predict(sample)[0]
class_names = load_iris().target_names

print(f"Predicted flower type: {class_names[pred]}")
