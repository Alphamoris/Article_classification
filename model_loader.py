import os

import joblib
import streamlit as st

from config import (
    AWS_ACCESS_KEY,
    AWS_REGION,
    AWS_SECRET_KEY,
    DL_TOKENIZER_FILE,
    LABEL_ENCODER_FILE,
    ML_VECTORIZER_FILE,
    MODEL_DIR,
    MODEL_REGISTRY,
    S3_BUCKET,
    S3_PREFIX,
    TRANSFORMER_TOKENIZER_DIR,
)


def _ensure_model_dir():
    os.makedirs(MODEL_DIR, exist_ok=True)


def _download_from_s3(s3_key, local_path):
    if os.path.exists(local_path):
        return True
    if not S3_BUCKET:
        return False
    try:
        import boto3

        session = boto3.Session(
            aws_access_key_id=AWS_ACCESS_KEY,
            aws_secret_access_key=AWS_SECRET_KEY,
            region_name=AWS_REGION,
        )
        s3 = session.client("s3")
        os.makedirs(os.path.dirname(local_path), exist_ok=True)
        s3.download_file(S3_BUCKET, s3_key, local_path)
        return True
    except Exception:
        return False


def _get_model_path(filename):
    _ensure_model_dir()
    local_path = os.path.join(MODEL_DIR, filename)
    if not os.path.exists(local_path):
        s3_key = f"{S3_PREFIX}{filename}"
        _download_from_s3(s3_key, local_path)
    return local_path


@st.cache_resource
def load_ml_model(model_name):
    info = MODEL_REGISTRY[model_name]
    path = _get_model_path(info["file"])
    return joblib.load(path)


@st.cache_resource
def load_dl_model(model_name):
    import tensorflow as tf

    info = MODEL_REGISTRY[model_name]
    path = _get_model_path(info["file"])
    return tf.keras.models.load_model(path)


@st.cache_resource
def load_transformer_model(model_name):
    import tensorflow as tf

    info = MODEL_REGISTRY[model_name]
    path = _get_model_path(info["file"])
    model = tf.keras.models.load_model(path)
    return model


@st.cache_resource
def load_tfidf_vectorizer():
    path = _get_model_path(ML_VECTORIZER_FILE)
    return joblib.load(path)


@st.cache_resource
def load_dl_tokenizer():
    path = _get_model_path(DL_TOKENIZER_FILE)
    return joblib.load(path)


@st.cache_resource
def load_label_encoder():
    path = _get_model_path(LABEL_ENCODER_FILE)
    return joblib.load(path)


@st.cache_resource
def load_transformer_tokenizer():
    from transformers import AutoTokenizer

    tokenizer_dir = os.path.join(MODEL_DIR, TRANSFORMER_TOKENIZER_DIR)
    if not os.path.exists(tokenizer_dir):
        os.makedirs(tokenizer_dir, exist_ok=True)
        tokenizer_files = [
            "tokenizer (1).json",
            "tokenizer_config (1).json",
            "special_tokens_map.json",
            "vocab (1).txt",
        ]
        for f in tokenizer_files:
            src = _get_model_path(f)
            target_name = f.replace(" (1)", "")
            target = os.path.join(tokenizer_dir, target_name)
            if os.path.exists(src) and not os.path.exists(target):
                import shutil
                shutil.copy2(src, target)
    return AutoTokenizer.from_pretrained(tokenizer_dir)
