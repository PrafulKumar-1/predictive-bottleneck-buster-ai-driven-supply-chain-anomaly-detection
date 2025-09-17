import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, confusion_matrix
import matplotlib.pyplot as plt
import seaborn as sns

# Generate synthetic supply chain data
np.random.seed(42)
n_samples = 1000

data = {
    'lead_time': np.random.randint(1, 30, n_samples),
    'order_quantity': np.random.randint(10, 100, n_samples),
    'supplier_reliability': np.random.rand(n_samples),
    'transportation_cost': np.random.randint(50, 500, n_samples),
    'demand_forecast': np.random.randint(20, 120, n_samples),
    'storage_capacity': np.random.randint(500, 1500, n_samples),
    'bottleneck': np.random.choice([0, 1], n_samples, p=[0.9, 0.1]) # 0: No Bottleneck, 1: Bottleneck
}

df = pd.DataFrame(data)

# Create more complex bottleneck scenarios based on feature interactions
df['bottleneck'] = 0  # Initialize all as no bottleneck

# Scenario 1: High lead time and low supplier reliability
df.loc[(df['lead_time'] > 20) & (df['supplier_reliability'] < 0.3), 'bottleneck'] = 1

# Scenario 2: High order quantity and low storage capacity
df.loc[(df['order_quantity'] > 80) & (df['storage_capacity'] < 700), 'bottleneck'] = 1

# Scenario 3: High demand forecast and high transportation cost
df.loc[(df['demand_forecast'] > 100) & (df['transportation_cost'] > 400), 'bottleneck'] = 1

# Split data into features (X) and target (y)
X = df[['lead_time', 'order_quantity', 'supplier_reliability', 'transportation_cost', 'demand_forecast', 'storage_capacity']]
y = df['bottleneck']

# Split data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)

# Train a Random Forest Classifier model
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# Make predictions on the test set
y_pred = model.predict(X_test)

# Evaluate the model
print("Classification Report:\n", classification_report(y_test, y_pred))
print("Confusion Matrix:\n", confusion_matrix(y_test, y_pred))

# Feature Importance
feature_importances = model.feature_importances_
features = X.columns
importance_df = pd.DataFrame({'Feature': features, 'Importance': feature_importances})
importance_df = importance_df.sort_values('Importance', ascending=False)

print("\nFeature Importances:\n", importance_df)

# Visualize Feature Importances
plt.figure(figsize=(10, 6))
sns.barplot(x='Importance', y='Feature', data=importance_df)
plt.title('Feature Importances')
plt.show()

# Example prediction on new data
new_data = pd.DataFrame({
    'lead_time': [25],
    'order_quantity': [90],
    'supplier_reliability': [0.2],
    'transportation_cost': [450],
    'demand_forecast': [110],
    'storage_capacity': [600]
})

prediction = model.predict(new_data)
print("\nPrediction for new data:", prediction)
if prediction[0] == 1:
    print("Potential Bottleneck Detected!")
else:
    print("No Bottleneck Detected.")