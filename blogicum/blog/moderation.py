import functools

from core.constants import TOXICITY_THRESHOLD

MODEL_NAME = 'cointegrated/rubert-tiny-toxicity'


@functools.cache
def _load_model():
    """Заглушка: реальная модель подключается в проде."""
    return None, None


def get_toxicity_score(text: str) -> float:
    """Заглушка: всегда 0.0 (нейтрально)."""
    return 0.0


def is_toxic(text: str) -> bool:
    """Определить, достигла ли оценка заданного порога."""
    return get_toxicity_score(text) >= TOXICITY_THRESHOLD
