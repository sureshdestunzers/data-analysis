# 1. Imports
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score
import numpy as np

# 2. Load mpg data (similar to ggplot2::mpg in R)

mpg = pd.read_csv("mpg.csv")

# 3. Quick exploration
print(mpg.head())
print(mpg.describe())

plt.scatter(mpg["trans"], mpg["cty"])
plt.title("Transmission vs City MPG")
plt.xlabel("Transmission Type")
plt.ylabel("City MPG")
plt.show()

# 4. Train/test split (75% train, 25% test)
X = mpg[["trans"]]       # predictor
y = mpg["cty"]           # target

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=123
)

# 5. Fit linear regression model
model = LinearRegression()
model.fit(X_train, y_train)

print("Intercept:", model.intercept_)
print("Slope for trans:", model.coef_[0])

# 6. Predictions
y_train_pred = model.predict(X_train)
y_test_pred = model.predict(X_test)

# 7. Evaluation: RMSE and R^2
train_rmse = np.sqrt(mean_squared_error(y_train, y_train_pred))
test_rmse = np.sqrt(mean_squared_error(y_test, y_test_pred))
train_r2 = r2_score(y_train, y_train_pred)
test_r2 = r2_score(y_test, y_test_pred)

print("Training RMSE:", train_rmse)
print("Test RMSE:", test_rmse)
print("Training R-squared:", train_r2)
print("Test R-squared:", test_r2)

# 8. Plot predictions vs actual (test set)
plt.scatter(y_test, y_test_pred)
plt.xlabel("Actual City MPG")
plt.ylabel("Predicted City MPG")
plt.title("Predictions on Test Set")
# 45-degree reference line
lims = [
    min(min(y_test), min(y_test_pred)),
    max(max(y_test), max(y_test_pred)),
]
plt.plot(lims, lims, "b-", linewidth=2)
plt.show()