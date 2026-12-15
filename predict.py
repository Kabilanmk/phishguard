
import pandas as pd
import joblib

from url_features import extract_features

# Step 1: Load the saved ML model
saved_data = joblib.load("phishguard_model.pkl")

model = saved_data["model"]
feature_names = saved_data["features"]

# Step 2: Get URL from user
url = input("Enter a URL: ").strip()

# Step 3: Extract URL features
features = extract_features(url)

# Step 4: Arrange features in training order
input_data = pd.DataFrame(
    [features],
    columns=feature_names
)

# Step 5: Make prediction
prediction = model.predict(input_data)[0]

# Step 6: Display result
print("\n--- PhishGuard Analysis ---")

if prediction == 0:
    print("Prediction: PHISHING")
    print("Warning: This URL has suspicious characteristics.")
else:
    print("Prediction: LEGITIMATE")
    print("This URL appears legitimate according to the model.")

print("\nNumber of features used:", len(features))
