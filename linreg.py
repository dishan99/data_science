import numpy as np
from sklearn.linear_model import LinearRegression
import matplotlib.pyplot as plt


X = np.array([[1], [2], [3], [4], [5]])
y = np.array([1, 2, 1.3, 3.5, 2.5])


model = LinearRegression()
model.fit(X, y)


X_new = np.array([[6], [7], [8]])
y_pred = model.predict(X_new)

print("Predictions:", y_pred)


plt.scatter(X, y, color="blue", label="Data points")
plt.plot(X, model.predict(X), color="red", label="Regression line")
plt.scatter(X_new, y_pred, color="green", label="Predictions")
plt.xlabel("Hours studied")
plt.ylabel("Exam score")
plt.legend()
plt.show()
