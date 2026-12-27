import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score, mean_absolute_error, mean_squared_error

# ==========================
# Load Dataset
# ==========================
df = pd.read_excel("house_prices.xlsx")

# Features and Target
X = df.drop(columns=["House_ID", "Price"])
y = df["Price"]

# Train-Test Split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.20, random_state=42
)

# ==========================
# Train Model
# ==========================
model = LinearRegression()
model.fit(X_train, y_train)

# Predictions
train_pred = model.predict(X_train)
test_pred = model.predict(X_test)

# ==========================
# Performance Evaluation
# ==========================
def evaluate(y_true, y_pred, dataset_name):
    r2 = r2_score(y_true, y_pred)
    mae = mean_absolute_error(y_true, y_pred)
    mse = mean_squared_error(y_true, y_pred)
    rmse = np.sqrt(mse)

    print(f"\n{dataset_name} Performance")
    print("-" * 30)
    print(f"R² Score : {r2:.4f}")
    print(f"MAE      : {mae:.2f}")
    print(f"MSE      : {mse:.2f}")
    print(f"RMSE     : {rmse:.2f}")

evaluate(y_train, train_pred, "Training")
evaluate(y_test, test_pred, "Testing")
1

# ==========================
# Visualization 1:
# Actual vs Predicted (Training)
# ==========================
plt.figure(figsize=(8,6))
plt.scatter(y_train, train_pred)
plt.plot(
    [y_train.min(), y_train.max()],
    [y_train.min(), y_train.max()]
)
plt.xlabel("Actual Price")
plt.ylabel("Predicted Price")
plt.title("Training Data: Actual vs Predicted")
plt.show()

# ==========================
# Visualization 2:
# Actual vs Predicted (Testing)
# ==========================
plt.figure(figsize=(8,6))
plt.scatter(y_test, test_pred)
plt.plot(
    [y_test.min(), y_test.max()],
    [y_test.min(), y_test.max()]
)
plt.xlabel("Actual Price")
plt.ylabel("Predicted Price")
plt.title("Testing Data: Actual vs Predicted")
plt.show()

# ==========================
# Visualization 3:
# Feature Importance
# ==========================
coef_df = pd.DataFrame({
    "Feature": X.columns,
    "Coefficient": model.coef_
})

coef_df = coef_df.sort_values(
    by="Coefficient",
    key=abs,
    ascending=False
)

plt.figure(figsize=(10,6))
plt.barh(coef_df["Feature"], coef_df["Coefficient"])
plt.xlabel("Coefficient Value")
plt.ylabel("Feature")
plt.title("Feature Importance")
plt.show()

# ==========================
# User Prediction Section
# ==========================
print("\nEnter details of a new house")

square_feet = float(input("Square Feet: "))
bedrooms = int(input("Bedrooms: "))
bathrooms = int(input("Bathrooms: "))
floors = int(input("Floors: "))
year_built = int(input("Year Built: "))
garage_spaces = int(input("Garage Spaces: "))
has_pool = int(input("Has Pool? (1=Yes, 0=No): "))
distance = float(input("Distance to City Center (Miles): "))

new_house = pd.DataFrame({
    'Square_Feet': [square_feet],
    'Bedrooms': [bedrooms],
    'Bathrooms': [bathrooms],
    'Floors': [floors],
    'Year_Built': [year_built],
    'Garage_Spaces': [garage_spaces],
    'Has_Pool': [has_pool],
    'Distance_To_Center_Miles': [distance]
})

predicted_price = model.predict(new_house)

print("\nPredicted House Price")
print("-" * 30)
print(f"${predicted_price[0]:,.2f}")
