import os
from dotenv import load_dotenv

load_dotenv()

DB_HOST = os.getenv("DB_HOST", "localhost")
DB_PORT = os.getenv("DB_PORT", "5432")
DB_NAME = os.getenv("DB_NAME", "article_classifier")
DB_USER = os.getenv("DB_USER", "postgres")
DB_PASSWORD = os.getenv("DB_PASSWORD", "postgres")
DB_ENGINE = os.getenv("DB_ENGINE", "sqlite")

S3_BUCKET = os.getenv("S3_BUCKET", "")
S3_PREFIX = os.getenv("S3_PREFIX", "models/")
AWS_REGION = os.getenv("AWS_REGION", "ap-south-1")
AWS_ACCESS_KEY = os.getenv("AWS_ACCESS_KEY_ID", "")
AWS_SECRET_KEY = os.getenv("AWS_SECRET_ACCESS_KEY", "")

MODEL_DIR = os.getenv("MODEL_DIR", os.path.join(os.path.dirname(__file__), "models"))

SECRET_KEY = os.getenv("SECRET_KEY", "change-me-in-production-!@#$%")

CATEGORY_LABELS = {
    0: "World",
    1: "Sports",
    2: "Business",
    3: "Sci/Tech",
}

CATEGORY_ICONS = {
    "World": "🌍",
    "Sports": "⚽",
    "Business": "💼",
    "Sci/Tech": "🔬",
}

MODEL_REGISTRY = {
    "Logistic Regression": {
        "file": "logistic_regression.pkl",
        "type": "ml",
        "description": "A fast linear classifier using TF-IDF features. Great baseline with high interpretability.",
    },
    "Random Forest": {
        "file": "random_forest.pkl",
        "type": "ml",
        "description": "An ensemble of decision trees using TF-IDF features. Robust and handles noisy data well.",
    },
    "XGBoost": {
        "file": "xgboost_model (4).pkl",
        "type": "ml",
        "description": "Gradient-boosted trees with TF-IDF features. Excellent performance on structured data.",
    },
    "LSTM": {
        "file": "lstm_model.keras",
        "type": "dl",
        "description": "Long Short-Term Memory network. Captures sequential patterns and long-range dependencies in text.",
    },
    "GRU": {
        "file": "gru_model.keras",
        "type": "dl",
        "description": "Gated Recurrent Unit network. Similar to LSTM but with fewer parameters and faster training.",
    },
    "BERT": {
        "file": "bert_model.keras",
        "type": "transformer",
        "description": "Bidirectional Encoder Representations from Transformers. State-of-the-art contextual understanding.",
    },
    "DistilBERT": {
        "file": "distilbert_model.keras",
        "type": "transformer",
        "description": "A lighter, faster version of BERT retaining 97% of its performance with 40% fewer parameters.",
    },
}

ML_VECTORIZER_FILE = "tfidf_vectorizer (1).pkl"
DL_TOKENIZER_FILE = "dl_tokenizer.pkl"
LABEL_ENCODER_FILE = "label_encoder.pkl"
TRANSFORMER_TOKENIZER_DIR = "transformer_tokenizer"

DL_MAX_SEQUENCE_LENGTH = 200
TRANSFORMER_MAX_SEQUENCE_LENGTH = 128


def get_database_url():
    if DB_ENGINE == "sqlite":
        db_path = os.path.join(os.path.dirname(__file__), "local.db")
        return f"sqlite:///{db_path}"
    return f"postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
