
import streamlit as st
import pandas as pd
import joblib

from url_features import extract_features

# Page configuration
st.set_page_config(
    page_title="PhishGuard",
    page_icon="🛡️",
    layout="wide"
)

# Load trained model
saved_data = joblib.load("phishguard_model.pkl")

model = saved_data["model"]
feature_names = saved_data["features"]

# Dashboard title
st.title("🛡️ PhishGuard")
st.subheader("AI-Based Phishing URL Detector")

st.write(
    "Analyze website URLs using Machine Learning "
    "to identify potential phishing threats."
)

st.divider()

# URL input
url = st.text_input(
    "Enter Website URL",
    placeholder="https://example.com/login"
)

# Analyze button
if st.button("Analyze URL", type="primary"):

    if not url.strip():
        st.warning("Please enter a URL.")

    else:
        try:
            # Extract features
            features = extract_features(url)

            # Arrange features in training order
            input_data = pd.DataFrame(
                [features],
                columns=feature_names
            )

            # Prediction
            prediction = model.predict(input_data)[0]

            st.divider()
            st.subheader("Analysis Result")

            if prediction == 0:
                st.error("⚠️ PHISHING URL DETECTED")
            else:
                st.success("✅ LEGITIMATE URL PREDICTED")

            # Display extracted features
            st.subheader("URL Features")

            feature_df = pd.DataFrame(
                list(features.items()),
                columns=["Feature", "Value"]
            )

            st.dataframe(
                feature_df,
                use_container_width=True,
                hide_index=True
            )

        except Exception as error:
            st.error(f"Unable to analyze this URL: {error}")

st.divider()

st.caption(
    "PhishGuard is an educational ML-based detection tool. "
    "Predictions are not guarantees of website safety."
)