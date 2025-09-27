import pandas as pd
from sklearn.linear_model import LinearRegression
import pickle

# Example training data
data = pd.DataFrame({
    'bmi': [22.5, 28.1, 31.2, 26.7, 29.4],
    'age_group': [0, 1, 2, 1, 2],  # 0: child, 1: adult, 2: middle-aged, 3: senior
    'lifestyle_risk': [0, 1, 2, 1, 0],  # 0: low, 1: medium, 2: high
    'charges': [1000, 2000, 3000, 1500, 2500],
    'premium': [1200, 2200, 3500, 1700, 2700]
})

# Features and target
X = data[['bmi', 'age_group', 'lifestyle_risk', 'charges']]
y = data['premium']

# Train model
model = LinearRegression()
model.fit(X, y)

# Save model
with open('model.pkl', 'wb') as f:
    pickle.dump(model, f)

print("Model trained and saved as model.pkl")