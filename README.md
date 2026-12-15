# 🛡️ PhishGuard – Machine Learning-Based Phishing URL Detector

## Project Overview

PhishGuard is a machine learning-based cybersecurity application designed to analyze website URLs and identify potential phishing threats.

Users can enter a URL into the Streamlit application, and a trained Decision Tree model predicts whether the URL is potentially phishing or legitimate.

## Objectives

- Detect potentially malicious phishing URLs.
- Extract important characteristics from website URLs.
- Apply Machine Learning for URL classification.
- Provide an easy-to-use web interface.

## Technologies Used

- Python
- Pandas
- Scikit-learn
- Joblib
- TLDExtract
- Streamlit

## Machine Learning

| Detail | Description |
|---|---|
| Algorithm | Decision Tree Classifier |
| Features | 13 URL characteristics |
| Dataset | LegitPhish dataset |
| Training/Test Split | 80% / 20% |
| Test Accuracy | 99.9009% |

The accuracy shown is from a stratified random test split of the selected dataset. It does not guarantee the same performance on real-world URLs.

## Application Features

- URL input and analysis.
- Automatic extraction of 13 URL features.
- Machine Learning-based prediction.
- Phishing or legitimate classification.
- URL feature information displayed in the dashboard.

## Project Screenshots

### PhishGuard Dashboard

![PhishGuard Dashboard](screenshots/dashboard.png)

### Prediction Result

![PhishGuard Prediction Result](screenshots/prediction_result.png)

## Project Structure

```text
phishguard/
│
├── app.py
├── predict.py
├── url_features.py
├── train_model.py
├── phishguard_model.pkl
├── requirements.txt
├── README.md
├── .gitignore
│
└── screenshots/
    ├── dashboard.png
    └── prediction_result.png
```

## Installation and Usage

### 1. Clone the repository

```bash
git clone https://github.com/Kabilanmk/phishguard.git
```

### 2. Open the project folder

```bash
cd phishguard
```

### 3. Install the required libraries

```bash
pip install -r requirements.txt
```

### 4. Run the Streamlit application

```bash
streamlit run app.py
```

### 5. Analyze a URL

Open the local Streamlit address shown in your terminal, enter a URL, and click **Analyze URL**.

**Note:** The trained model file `phishguard_model.pkl` is included in this repository. The application can run without downloading the original training dataset.

## Model Evaluation

The model was evaluated using a stratified random 80/20 train-test split.

| Evaluation Metric | Result |
### Model Evaluation

- Accuracy: 99.9009%
- Correctly identified phishing URLs: 12,693
- Missed phishing URLs: 6
- Correctly identified legitimate URLs: 7,462
- Legitimate URLs incorrectly flagged: 14|---|---:|
| Test Accuracy | 99.9009% |
| Correctly Detected Phishing URLs | 12,693 |
| Missed Phishing URLs | 6 |
| Correctly Classified Legitimate URLs | 7,462 |
| Legitimate URLs Incorrectly Flagged | 14 |

### Confusion Matrix

| Actual / Predicted | Phishing | Legitimate |
|---|---:|---:|
| Phishing | 12,693 | 6 |
| Legitimate | 14 | 7,462 |

## Limitations

- Model performance was evaluated using a random test split from the selected dataset.
- High dataset accuracy does not guarantee the same performance on real-world URLs.
- The model may produce false positives and false negatives.
- The application analyzes URL characteristics and does not verify the actual safety of a website.
- PhishGuard is an educational project, not a production-grade security solution.

## Disclaimer

PhishGuard is an educational cybersecurity project. Its predictions are based on patterns learned from the selected dataset and do not guarantee that a website is safe or malicious.

Never rely only on this application to decide whether a website is safe.

## Developer

Developed as an individual academic and cybersecurity portfolio project.

**GitHub Repository:** https://github.com/Kabilanmk/phishguard