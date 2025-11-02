class DataLoadError(Exception):
    """Raised when loading text data fails"""
    pass

class EmbeddingError(Exception):
    """Raised when embedding or FAISS setup fails"""
    pass

class RetrievalError(Exception):
    """Raised when retrieval of relevant text fails"""
    pass
