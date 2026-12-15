# 🛡️ PhishGuard – AI-Based Phishing URL Detector

## Project Overview

PhishGuard is a machine-learning-based cybersecurity application designed to analyze website URLs and identify potential phishing threats.

Users can enter a URL into the application, and the trained Machine Learning model predicts whether the URL is potentially phishing or legitimate.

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

**Algorithm:** Decision Tree Classifier

**Features:** 13 URL characteristics

**Dataset:** LegitPhish dataset

**Model Accuracy:** 99.9009% on a stratified random test split.

## Application Features

- URL input and analysis.
- Automatic extraction of 13 URL features.
- Machine Learning-based prediction.
- Phishing or legitimate classification.
- Feature information displayed in the dashboard.

## Project Structure

```text
phishguard/
├── datasets/
│   └── cleaned_dataset.csv
├── app.py
├── predict.py
├── url_features.py
├── train_model.py
├── phishguard_model.pkl
├── requirements.txt
└── README.md
```

## Installation and Usage

1. Clone or download this project.
2. Open the project folder in VS Code.
3. Install the required libraries:

```bash
pip install -r requirements.txt
```

4. Run the application:

```bash
streamlit run app.py
```

5. Enter a URL and click Analyze URL.

## Disclaimer

PhishGuard is an educational cybersecurity project. Its predictions are based on patterns learned from the selected dataset and do not guarantee that a website is safe or malicious. The model has not been validated as a production-grade phishing detection system.

## Developer

Developed as an individual academic and cybersecurity portfolio project.


## Model Evaluation

PhishGuard uses a Decision Tree Classifier trained with 13 URL features.

### Evaluation Results

| Metric | Result |
|---|---:|
| Algorithm | Decision Tree |
| Number of Features | 13 |
| Training/Test Split | 80% / 20% |
| Test Accuracy | 99.9009% |
| Correctly Detected Phishing URLs | 12,693 |
| Missed Phishing URLs | 6 |
| Correctly Classified Legitimate URLs | 7,462 |
| Legitimate URLs Incorrectly Flagged | 14 |

### Confusion Matrix

```text
                 Predicted
                 Phishing  Legitimate

Actual Phishing    12693       6
Actual Legitimate     14    7462
```

### Project Limitations

- Model performance was evaluated using a random test split from the selected dataset.
- High dataset accuracy does not guarantee the same performance on real-world URLs.
- The model may produce false positives and false negatives.
- The application analyzes URL characteristics and does not verify the actual safety of a website.
- PhishGuard is an educational project, not a production-grade security solution.