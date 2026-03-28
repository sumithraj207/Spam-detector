import pandas as pd
import os
import re
import string
import streamlit as st
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score

# ---------------- SCAM KEYWORDS ----------------
SCAM_KEYWORDS = [
    "win", "winner", "won", "free", "prize", "claim", "click", "offer",
    "money", "urgent", "lottery", "reward", "congratulations", "selected",
    "guaranteed", "cash", "discount", "limited", "expire", "verify",
    "account", "suspend", "confirm", "password", "bank", "credit",
    "loan", "call now", "act now", "risk free", "no cost", "bonus",
    "gift", "exclusive", "cheap", "buy now", "order now", "earn",
    "income", "investment", "crypto", "bitcoin", "otp", "kyc"
]

# ---------------- TEXT PREPROCESSING ----------------
def preprocess(text):
    """Clean and normalize message text."""
    text = str(text).lower()
    text = re.sub(r'http\S+|www\S+', ' url ', text)   # replace URLs
    text = re.sub(r'\d+', ' num ', text)               # replace numbers
    text = re.sub(r'[^\w\s]', ' ', text)               # remove punctuation
    text = re.sub(r'\s+', ' ', text).strip()           # collapse whitespace
    return text

# ---------------- LOAD & TRAIN (cached) ----------------
@st.cache_resource
def load_and_train():
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    file_path = os.path.join(BASE_DIR, "spam.csv")

    data = pd.read_csv(file_path, encoding='latin-1')

    # Fix columns
    if 'v1' in data.columns and 'v2' in data.columns:
        data = data[['v1', 'v2']]
        data.columns = ['label', 'message']
    elif 'label' in data.columns and 'message' in data.columns:
        data = data[['label', 'message']]
    else:
        data = data.iloc[:, :2]
        data.columns = ['label', 'message']

    # Clean labels
    data['label'] = data['label'].astype(str).str.strip().str.lower()
    data['label'] = data['label'].map({'ham': 0, 'spam': 1})
    data = data.dropna(subset=['label', 'message'])
    data['label'] = data['label'].astype(int)

    # Preprocess text
    data['clean_message'] = data['message'].apply(preprocess)

    # TF-IDF vectorizer (better than CountVectorizer)
    vectorizer = TfidfVectorizer(
        max_features=5000,
        ngram_range=(1, 2),   # unigrams + bigrams
        stop_words='english'
    )
    X = vectorizer.fit_transform(data['clean_message'])
    y = data['label']

    # Split
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )

    # Train models
    nb_model = MultinomialNB(alpha=0.1)
    lr_model = LogisticRegression(max_iter=1000, C=1.0)
    rf_model = RandomForestClassifier(n_estimators=100, random_state=42)

    nb_model.fit(X_train, y_train)
    lr_model.fit(X_train, y_train)
    rf_model.fit(X_train, y_train)

    # Evaluate all 3
    def evaluate(model):
        preds = model.predict(X_test)
        return {
            "accuracy":  round(accuracy_score(y_test, preds) * 100, 2),
            "precision": round(precision_score(y_test, preds, zero_division=0) * 100, 2),
            "recall":    round(recall_score(y_test, preds, zero_division=0) * 100, 2),
            "f1":        round(f1_score(y_test, preds, zero_division=0) * 100, 2),
        }

    metrics = {
        "Naive Bayes":        evaluate(nb_model),
        "Logistic Regression": evaluate(lr_model),
        "Random Forest":       evaluate(rf_model),
    }

    # Pick best model by F1 score (better for imbalanced data than accuracy)
    models = {
        "Naive Bayes":        nb_model,
        "Logistic Regression": lr_model,
        "Random Forest":       rf_model,
    }
    best_name = max(metrics, key=lambda m: metrics[m]["f1"])
    best_model = models[best_name]

    return vectorizer, best_model, best_name, metrics

# Load once
vectorizer, best_model, best_model_name, all_metrics = load_and_train()

# ---------------- PUBLIC FUNCTIONS ----------------

def predict_message(message):
    """Predict whether a message is spam or ham."""
    cleaned = preprocess(message)
    vector = vectorizer.transform([cleaned])
    prediction = best_model.predict(vector)[0]
    probability = best_model.predict_proba(vector)[0]
    return int(prediction), probability


def get_accuracy():
    return all_metrics[best_model_name]["accuracy"]


def get_best_model_name():
    return best_model_name


def get_model_comparison():
    """Return accuracy scores for sidebar display."""
    return {m: all_metrics[m]["accuracy"] for m in all_metrics}


def get_full_metrics():
    """Return full metrics (accuracy, precision, recall, F1) for all models."""
    return all_metrics


def get_scam_words(message):
    """Find scam/risk indicator words in the message."""
    message_lower = message.lower()
    found = []
    for keyword in SCAM_KEYWORDS:
        if keyword in message_lower:
            found.append(keyword)
    return found


def get_message_stats(message):
    """Return basic stats about the message."""
    words = message.split()
    return {
        "word_count":   len(words),
        "char_count":   len(message),
        "has_url":      bool(re.search(r'http\S+|www\S+', message, re.IGNORECASE)),
        "has_numbers":  bool(re.search(r'\d+', message)),
        "caps_ratio":   round(sum(1 for c in message if c.isupper()) / max(len(message), 1) * 100, 1),
        "exclamations": message.count('!'),
    }


def extract_text_from_image(image_file):
    """
    Extract text from an uploaded screenshot using easyocr.
    easyocr is pure Python — no system Tesseract install needed.
    Install: pip install easyocr
    """
    try:
        import easyocr
        import numpy as np
        from PIL import Image
        import io

        img = Image.open(io.BytesIO(image_file.read())).convert("RGB")
        img_array = np.array(img)

        reader = easyocr.Reader(['en'], gpu=False, verbose=False)
        results = reader.readtext(img_array, detail=0, paragraph=True)

        text = " ".join(results).strip()
        return text if text else None

    except ImportError:
        return "OCR_NOT_INSTALLED"
    except Exception:
        return None