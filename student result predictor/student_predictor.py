# Import libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error, r2_score
import joblib

# -------------------------------
# 📊 Embedded Dataset
# -------------------------------
import pandas as pd

data = pd.read_excel("student_data_1200.xlsx")
data_dict = {
    "study_hours": [1,2,2,3,3,4,4,5,5,6,6,7,7,8,8,9,9,10,1,2,3,4,5,6,7,8,9,10,2,3,4,5,6,7,8,9,10,3,4,5,6,7,8,9,10,2,3,4,5],
    "previous_score": [40,45,50,55,60,62,65,68,70,72,75,78,80,82,85,88,90,92,35,42,48,55,60,65,70,75,80,85,38,45,50,55,60,65,70,75,80,52,58,63,68,73,78,83,88,47,53,59,64],
    "sleep_hours": [5,6,6,6,7,6,6,7,7,7,8,7,7,8,8,8,8,8,5,5,6,6,7,7,7,8,8,8,5,6,6,6,7,7,8,8,8,6,6,7,7,7,8,8,8,6,6,6,7],
    "attendance": [60,65,70,72,75,78,80,82,85,87,90,91,92,93,95,96,97,98,55,60,68,75,80,85,88,90,92,95,58,65,70,75,80,85,88,90,92,72,76,80,84,88,90,92,94,67,73,78,82],
    "assignments": [50,55,60,62,65,68,70,72,75,77,80,83,85,88,90,92,95,96,45,50,55,60,65,70,75,80,85,90,48,52,58,63,68,73,78,83,88,60,65,70,75,80,85,88,90,57,62,67,72],
    "score": [45,50,55,58,62,64,66,70,72,75,78,80,82,85,88,90,92,94,40,48,54,60,65,70,74,79,83,88,46,52,57,62,67,72,76,80,84,59,63,68,73,77,82,86,89,53,58,63,69]
}

data = pd.DataFrame(data_dict)

# -------------------------------
# Features & Target
# -------------------------------
X = data.drop("score", axis=1)
y = data["score"]

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# -------------------------------
# Model Training
# -------------------------------
lr_model = LinearRegression()
rf_model = RandomForestRegressor(n_estimators=100, random_state=42)

lr_model.fit(X_train, y_train)
rf_model.fit(X_train, y_train)

# Predictions
lr_pred = lr_model.predict(X_test)
rf_pred = rf_model.predict(X_test)

# -------------------------------
# Evaluation
# -------------------------------
print("📊 Linear Regression Results")
print("MSE:", mean_squared_error(y_test, lr_pred))
print("R2 Score:", r2_score(y_test, lr_pred))

print("\n📊 Random Forest Results")
print("MSE:", mean_squared_error(y_test, rf_pred))
print("R2 Score:", r2_score(y_test, rf_pred))

# Choose best model
best_model = rf_model if r2_score(y_test, rf_pred) > r2_score(y_test, lr_pred) else lr_model

# Save model
joblib.dump(best_model, "student_model.pkl")
print("\n✅ Best model saved as student_model.pkl")

# -------------------------------
# Visualization
# -------------------------------
plt.scatter(y_test, rf_pred)
plt.xlabel("Actual Scores")
plt.ylabel("Predicted Scores")
plt.title("Actual vs Predicted Scores")
plt.show()

# Feature Importance
if isinstance(best_model, RandomForestRegressor):
    importance = best_model.feature_importances_
    features = X.columns

    plt.barh(features, importance)
    plt.title("Feature Importance")
    plt.show()

# -------------------------------
# Custom Prediction
# -------------------------------
print("\n🔍 Test Prediction")
sample = np.array([[5, 70, 7, 85, 75]])
prediction = best_model.predict(sample)

print("Predicted Score:", prediction[0])