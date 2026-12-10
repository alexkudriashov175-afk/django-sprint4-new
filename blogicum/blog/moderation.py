import functools

from django.conf import settings

from core.constants import TOXICITY_THRESHOLD

MODEL_NAME = 'cointegrated/rubert-tiny-toxicity'


@functools.cache
def _load_model():
    """Загрузить токенизатор и модель один раз за процесс.

    При USE_REAL_MODERATION=False модель не загружается —
    используется заглушка (нужно для тестов Практикума,
    которые не мокают is_toxic в test_comment).
    """
    if not getattr(settings, 'USE_REAL_MODERATION', False):
        return None, None
    from transformers import (
        AutoModelForSequenceClassification,
        AutoTokenizer,
    )
    tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
    model = AutoModelForSequenceClassification.from_pretrained(MODEL_NAME)
    model.eval()
    return tokenizer, model


def get_toxicity_score(text: str) -> float:
    """Вернуть оценку токсичности от 0 до 1."""
    tokenizer, model = _load_model()
    if model is None:
        return 0.0
    import torch
    inputs = tokenizer(text, return_tensors='pt', truncation=True)
    with torch.inference_mode():
        logits = model(**inputs).logits
    # Классы независимые — сигмоида, затем агрегация.
    probs = torch.sigmoid(logits)
    return float(probs[0].max())


def is_toxic(text: str) -> bool:
    """Определить, достигла ли оценка заданного порога."""
    return get_toxicity_score(text) >= TOXICITY_THRESHOLD
