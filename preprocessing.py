import re
import string

import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize

nltk.download("punkt", quiet=True)
nltk.download("punkt_tab", quiet=True)
nltk.download("stopwords", quiet=True)

_stop_words = set(stopwords.words("english"))

_HTML_PATTERN = re.compile(r"<[^>]+>")
_URL_PATTERN = re.compile(r"https?://\S+|www\.\S+")
_EMOJI_PATTERN = re.compile(
    "["
    "\U0001F600-\U0001F64F"
    "\U0001F300-\U0001F5FF"
    "\U0001F680-\U0001F6FF"
    "\U0001F1E0-\U0001F1FF"
    "\U00002702-\U000027B0"
    "\U000024C2-\U0001F251"
    "]+",
    flags=re.UNICODE,
)
_WHITESPACE_PATTERN = re.compile(r"\s+")


def clean_text(text):
    if not text or not isinstance(text, str):
        return ""
    text = _HTML_PATTERN.sub(" ", text)
    text = _URL_PATTERN.sub(" ", text)
    text = _EMOJI_PATTERN.sub(" ", text)
    text = text.lower()
    text = text.translate(str.maketrans("", "", string.punctuation))
    text = _WHITESPACE_PATTERN.sub(" ", text).strip()
    return text


def remove_stopwords(text):
    tokens = word_tokenize(text)
    return " ".join([t for t in tokens if t not in _stop_words])


def preprocess_for_ml(text, vectorizer):
    cleaned = clean_text(text)
    cleaned = remove_stopwords(cleaned)
    return vectorizer.transform([cleaned])


def preprocess_for_dl(text, tokenizer, max_len=200):
    from tensorflow.keras.preprocessing.sequence import pad_sequences

    cleaned = clean_text(text)
    sequence = tokenizer.texts_to_sequences([cleaned])
    padded = pad_sequences(sequence, maxlen=max_len, padding="post", truncating="post")
    return padded


def preprocess_for_transformer(text, tokenizer, max_len=128):
    cleaned = clean_text(text)
    encoded = tokenizer(
        cleaned,
        max_length=max_len,
        padding="max_length",
        truncation=True,
        return_tensors="np",
    )
    return encoded
