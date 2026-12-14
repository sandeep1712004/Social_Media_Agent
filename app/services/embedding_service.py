from functools import lru_cache
from app.core.config import settings

@lru_cache(maxsize=1)
def _model():
    if not settings.USE_EMBEDDINGS:
        return None
    from sentence_transformers import SentenceTransformer
    return SentenceTransformer(settings.EMBEDDING_MODEL)

def embed(text: str):
    model = _model()
    if model is None:
        return None
    return model.encode(text, normalize_embeddings=True).tolist()
