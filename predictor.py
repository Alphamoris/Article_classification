import numpy as np

from config import (
    CATEGORY_LABELS,
    DL_MAX_SEQUENCE_LENGTH,
    MODEL_REGISTRY,
    TRANSFORMER_MAX_SEQUENCE_LENGTH,
)
from model_loader import (
    load_dl_model,
    load_dl_tokenizer,
    load_label_encoder,
    load_ml_model,
    load_tfidf_vectorizer,
    load_transformer_model,
    load_transformer_tokenizer,
)
from preprocessing import preprocess_for_dl, preprocess_for_ml, preprocess_for_transformer


def _get_category_name(index):
    return CATEGORY_LABELS.get(index, f"Unknown ({index})")


def _build_result(predicted_index, probabilities):
    category = _get_category_name(predicted_index)
    confidence = float(np.max(probabilities))
    all_scores = {}
    for i, prob in enumerate(probabilities):
        label = _get_category_name(i)
        all_scores[label] = round(float(prob) * 100, 2)
    return {
        "category": category,
        "confidence": round(confidence * 100, 2),
        "all_scores": all_scores,
    }


def _predict_ml(text, model_name):
    model = load_ml_model(model_name)
    vectorizer = load_tfidf_vectorizer()
    features = preprocess_for_ml(text, vectorizer)
    prediction = model.predict(features)[0]
    if hasattr(model, "predict_proba"):
        probabilities = model.predict_proba(features)[0]
    else:
        probabilities = np.zeros(len(CATEGORY_LABELS))
        probabilities[prediction] = 1.0
    label_encoder = load_label_encoder()
    predicted_label = label_encoder.inverse_transform([prediction])[0]
    return _build_result(predicted_label, probabilities)


def _predict_dl(text, model_name):
    model = load_dl_model(model_name)
    tokenizer = load_dl_tokenizer()
    features = preprocess_for_dl(text, tokenizer, DL_MAX_SEQUENCE_LENGTH)
    probabilities = model.predict(features, verbose=0)[0]
    predicted_index = int(np.argmax(probabilities))
    return _build_result(predicted_index, probabilities)


def _predict_transformer(text, model_name):
    model = load_transformer_model(model_name)
    tokenizer = load_transformer_tokenizer()
    encoded = preprocess_for_transformer(text, tokenizer, TRANSFORMER_MAX_SEQUENCE_LENGTH)
    input_data = {
        "input_ids": encoded["input_ids"],
        "attention_mask": encoded["attention_mask"],
    }
    logits = model.predict(input_data, verbose=0)
    if isinstance(logits, dict):
        logits = list(logits.values())[0]
    if isinstance(logits, (list, tuple)):
        logits = logits[0]
    logits = np.array(logits)
    if logits.ndim > 1:
        logits = logits[0]
    exp_logits = np.exp(logits - np.max(logits))
    probabilities = exp_logits / exp_logits.sum()
    predicted_index = int(np.argmax(probabilities))
    return _build_result(predicted_index, probabilities)


def predict(text, model_name):
    model_type = MODEL_REGISTRY[model_name]["type"]
    dispatch = {
        "ml": _predict_ml,
        "dl": _predict_dl,
        "transformer": _predict_transformer,
    }
    handler = dispatch.get(model_type)
    if not handler:
        raise ValueError(f"Unknown model type: {model_type}")
    return handler(text, model_name)
