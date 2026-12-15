
import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score, confusion_matrix

# Step 1: Load dataset
data = pd.read_csv("datasets/cleaned_dataset.csv")

# Step 2: Select 13 features
X = data.drop(columns=[
    "URL",
    "ClassLabel",
    "token_count",
    "tld_popularity",
    "suspicious_file_extension"
])

y = data["ClassLabel"]

print("Number of Features:", X.shape[1])
print("Feature Names:", X.columns.tolist())

# Step 3: Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

# Step 4: Train model
model = DecisionTreeClassifier(
    random_state=42,
    max_depth=10
)

model.fit(X_train, y_train)

# Step 5: Evaluate model
y_pred = model.predict(X_test)

accuracy = accuracy_score(y_test, y_pred)

print("\nModel Accuracy:", round(accuracy * 100, 4), "%")
print("\nConfusion Matrix:")
print(confusion_matrix(y_test, y_pred, labels=[0, 1]))

# Step 6: Save model and feature names
joblib.dump(
    {
        "model": model,
        "features": X.columns.tolist()
    },
    "phishguard_model.pkl"
)

print("\nModel saved successfully!")
