import pandas as pd
from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split
import pickle
import os

# ---------------------------------------------------
# Load dataset
# ---------------------------------------------------
data_path = os.path.join('data', 'loan_dataset.csv')
data = pd.read_csv(data_path)

# ✅ Make sure your CSV has these columns:
# income, credit_score, loan_amount, loan_term, employment_type, dependents, loan_status

# Convert employment type to numeric values
data['employment_type'] = data['employment_type'].map({
    'unemployed': 0,
    'salaried': 1,
    'self_employed': 2
})

# Handle missing or invalid data
data = data.dropna()

# ---------------------------------------------------
# Split features (X) and target (y)
# ---------------------------------------------------
X = data[['income', 'credit_score', 'loan_amount', 'loan_term', 'employment_type', 'dependents']]
y = data['loan_status']

# Split into train & test
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# ---------------------------------------------------
# Train model
# ---------------------------------------------------
model = DecisionTreeClassifier(random_state=42)
model.fit(X_train, y_train)

# ---------------------------------------------------
# Save model to /model/ folder
# ---------------------------------------------------
os.makedirs('model', exist_ok=True)
model_path = os.path.join('model', 'decision_tree_model.pkl')

with open(model_path, 'wb') as file:
    pickle.dump(model, file)

print("✅ Model trained and saved successfully at:", model_path)
