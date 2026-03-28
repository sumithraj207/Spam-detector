# SecureText — AI Spam Detector

> ML-powered spam detection with screenshot OCR support — paste a message or upload a screenshot to instantly detect spam, scams, and phishing attempts.

![Python](https://img.shields.io/badge/Python-3.9+-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-1.28+-red)
![Scikit-learn](https://img.shields.io/badge/Scikit--learn-ML-orange)
![OCR](https://img.shields.io/badge/EasyOCR-Screenshot_Support-green)
![License](https://img.shields.io/badge/License-MIT-lightgrey)

---

## Features

| Feature | Description |
|---|---|
| Text Analysis | Paste any message for instant spam detection |
| Screenshot OCR | Upload a screenshot — text auto-extracted using EasyOCR (pure Python, no system install needed) |
| 3 Models | Naive Bayes, Logistic Regression, Random Forest — best auto-selected by F1 score |
| TF-IDF + Bigrams | Better than CountVectorizer — catches multi-word patterns like "call now", "act now" |
| Risk Keywords | 44 scam/phishing keywords detected and highlighted |
| Message Signals | Detects URLs, caps ratio, exclamation count, number patterns |
| India-specific | Dataset covers KYC, UPI, OTP, lottery, loan, and crypto scam patterns |

---

## How it works

```
Message / Screenshot
       ↓
  EasyOCR (if image — pure Python, no Tesseract needed)
       ↓
  Text Preprocessing
  (lowercase, URLs → 'url', numbers → 'num', remove punctuation)
       ↓
  TF-IDF Vectorization (bigrams, 5000 features, English stopwords)
       ↓
  Best ML Model (auto-selected by F1 score)
       ↓
  Spam / Ham Prediction + Confidence Score + Risk Keyword Highlights
```

## Model Selection

```
Best model = argmax(F1 score) across:
  - Naive Bayes        (fast, strong baseline)
  - Logistic Regression (good on sparse TF-IDF vectors)
  - Random Forest       (ensemble, handles non-linearity)
```

F1 score is used over accuracy because the dataset is slightly imbalanced — F1 balances both precision and recall.

---

## Project Structure

```
securetext/
├── app.py                      # Streamlit web app (text + screenshot tabs)
├── model.py                    # ML pipeline + EasyOCR function
├── spam.csv                    # 198 labeled messages (India-specific)
├── SecureText_Notebook.ipynb   # Jupyter notebook — full analysis + charts
├── requirements.txt            # Python dependencies
├── .gitignore
└── README.md
```

---

## Run Locally

```bash
# 1. Clone the repo
git clone https://github.com/yourusername/securetext
cd securetext

# 2. Install all dependencies (no system installs needed)
pip install -r requirements.txt

# 3. Run the app
streamlit run app.py
```

> **Note on EasyOCR:** The first time you upload a screenshot, EasyOCR will download its English language model (~50MB). This takes about 30 seconds once — after that it's instant.

---

## Dataset

198 messages — 105 ham + 93 spam:

**Ham messages cover:** College life, work emails, family messages, reminders, deliveries, hostel updates

**Spam messages cover:** KYC/Aadhaar fraud, UPI/Paytm phishing, lottery scams (KBC, lucky draw), instant loan fraud, crypto investment scams, OTP theft, government scheme fraud, job offer scams

---

## Tech Stack

| Layer | Technology |
|---|---|
| Web UI | Streamlit |
| NLP Engine | Scikit-learn (TF-IDF + Cosine Similarity) |
| OCR | EasyOCR (pure Python) |
| Visualization | Matplotlib, Seaborn |
| Language | Python 3.9+ |

---

## Resume Bullets

> *"Built SecureText, an ML spam detector supporting both text input and screenshot upload — EasyOCR extracts text from images for instant analysis without any system dependencies"*

> *"Trained and compared 3 models (Naive Bayes, Logistic Regression, Random Forest) using TF-IDF + bigrams; best model auto-selected by F1 score to handle class imbalance"*

> *"Built India-specific spam dataset (198 messages) covering KYC, UPI, OTP, and lottery scam patterns — deployed on Hugging Face Spaces"*

---

Built by I. Sumith Raj · 2026
