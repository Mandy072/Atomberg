from transformers import AutoTokenizer, AutoModelForSequenceClassification
import torch

_MODEL = None
_TOKENIZER = None

def load_model():
    global _MODEL, _TOKENIZER
    if _MODEL is None:
        name = "cardiffnlp/twitter-roberta-base-sentiment-latest"
        _TOKENIZER = AutoTokenizer.from_pretrained(name)
        _MODEL = AutoModelForSequenceClassification.from_pretrained(name)
    return _TOKENIZER, _MODEL

def score_sentiment(text: str) -> float:
    tok, model = load_model()
    inputs = tok(text[:512], return_tensors="pt", truncation=True)
    with torch.no_grad():
        logits = model(**inputs).logits
        probs = torch.softmax(logits, dim=-1).squeeze().tolist()
    # probs order: negative, neutral, positive
    return probs[2] - probs[0]  # [-1, +1]
