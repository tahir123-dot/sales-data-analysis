import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score

# --------------------------
# 1. Load & Clean Data
# --------------------------
df = pd.read_csv("Advertising.csv")

# Drop extra column
if "Unnamed: 0" in df.columns:
    df = df.drop(columns=["Unnamed: 0"])

print("Dataset Preview:")
print(df.head(), "\n")

# --------------------------
# 2. Train-Test Split
# --------------------------
X = df.iloc[:, :-1]   # Features (TV, Radio, Newspaper)
y = df.iloc[:, -1]    # Target (Sales)

x_train, x_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

print("Shapes:", x_train.shape, x_test.shape, y_train.shape, y_test.shape, "\n")

# --------------------------
# 3. Train Model
# --------------------------
lr = LinearRegression()
lr.fit(x_train, y_train) # 80% first then 20%

# --------------------------
# 4. Predictions & Evaluation
# --------------------------
y_pred = lr.predict(x_test)

mse = mean_squared_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)

print("Model Performance:")
print("Mean Squared Error:", mse)
print("R² Score:", r2, "\n")

# --------------------------
# 5. Model Coefficients
# --------------------------
print("Intercept (β0):", lr.intercept_)
print("Coefficients (β1, β2, β3):", lr.coef_, "\n")
print("Equation: Sales = {:.2f} + {:.2f}*TV + {:.2f}*Radio + {:.2f}*Newspaper\n"
      .format(lr.intercept_, lr.coef_[0], lr.coef_[1], lr.coef_[2]))

# --------------------------
# 6. Visualization
# --------------------------
plt.scatter(y_test, y_pred, color="blue", edgecolor="k")
plt.xlabel("Actual Sales")
plt.ylabel("Predicted Sales")
plt.title("Actual vs Predicted Sales")
plt.plot([y.min(), y.max()], [y.min(), y.max()], 'r--')  # Perfect prediction line
plt.show()

# --------------------------
# 7. Cross Validation
# --------------------------
scores = cross_val_score(lr, X, y, cv=5, scoring="r2")
print("Cross Validation R² Scores:", scores)
print("Average R²:", scores.mean(), "\n")

# --------------------------
# 8. Custom Prediction Function
# --------------------------
def predictSales(tv_budget, radio_budget, newsPapge_budget):
    features = np.array([[tv_budget, radio_budget, newsPapge_budget]])
    result = lr.predict(features)
    return result[0]

# Example Prediction
print("Prediction Example: TV=200, Radio=30, Newspaper=50 → Sales =", 
      predictSales(200, 30, 50))
