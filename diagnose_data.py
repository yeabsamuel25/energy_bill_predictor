import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression

# Load your data
data = pd.read_csv('data/10k_cleaned_hourly_usage_with_bill.csv')

print("=== DATA DIAGNOSIS ===")

# Check if Bill is a linear combination of features
X = data.drop('Bill', axis=1)
y = data['Bill']

# Check for perfect multicollinearity
correlation_matrix = X.corr()
print("\nFeature Correlation Matrix:")
print(correlation_matrix)

# Check if fridge column is constant (it has std=0)
print(f"\nFridge column unique values: {data['fridge'].unique()}")
print(f"Fridge column value counts:\n{data['fridge'].value_counts()}")

# Try to find the exact formula
print("\n=== TRYING TO FIND THE FORMULA ===")

# Remove fridge since it's constant
X_no_fridge = X.drop('fridge', axis=1)

# Fit linear regression to see coefficients
lr = LinearRegression()
lr.fit(X_no_fridge, y)

print("Coefficients:")
for feature, coef in zip(X_no_fridge.columns, lr.coef_):
    print(f"{feature}: {coef:.2f}")
print(f"Intercept: {lr.intercept_:.2f}")

# Check predictions
y_pred = lr.predict(X_no_fridge)
perfect_match = np.allclose(y, y_pred)
print(f"\nPerfect prediction match: {perfect_match}")

# Calculate the actual formula
if perfect_match:
    print("\n🎯 DISCOVERED FORMULA:")
    formula = f"Bill = {lr.intercept_:.2f}"
    for feature, coef in zip(X_no_fridge.columns, lr.coef_):
        formula += f" + {coef:.2f}*{feature}"
    print(formula)