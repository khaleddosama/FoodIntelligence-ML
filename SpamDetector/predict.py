import re
import string
from pathlib import Path

import joblib
from nltk.corpus import stopwords
from nltk.stem.porter import PorterStemmer


models_dir = Path(__file__).resolve().parent / "models"
model = joblib.load(models_dir / "logistic_regression.pkl")
vectorizer = joblib.load(models_dir / "vectorizer.pkl")
english_stopwords = set(stopwords.words("english"))
stemmer = PorterStemmer()
punctuation_table = str.maketrans("", "", string.punctuation)
class_names = {0: "Ham", 1: "Spam"}


def preprocess_text(text):
    text = text.lower()
    text = text.replace("\r\n", " ")
    text = re.sub(r"<[^>]*>", "", text)
    text = re.sub(r"\d+", "", text)
    words = text.translate(punctuation_table).split()
    return " ".join(stemmer.stem(word) for word in words if word not in english_stopwords)


def predict_spam(text):
    cleaned_text = preprocess_text(text)
    features = vectorizer.transform([cleaned_text])
    label = model.predict(features)[0]
    return class_names[label]
