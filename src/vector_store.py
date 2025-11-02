from sentence_transformers import SentenceTransformer
import faiss
import numpy as np
from src.logger import logger
from src.exceptions import EmbeddingError

class VectorStore:
    # Initialize embedding model and FAISS index
    def __init__(self, model_name="sentence-transformers/all-MiniLM-L6-v2"):
        try:
            self.model = SentenceTransformer(model_name)
            self.index = None
            logger.info(f"Embedding model loaded: {model_name}")
        except Exception as e:
            logger.error(f"Failed to load embedding model: {e}")
            raise EmbeddingError(str(e))
    
    def create_index(self, texts):
        """Convert text chunks into FAISS index"""
        embeddings = self.model.encode(texts)
        self.index = faiss.IndexFlatL2(embeddings.shape[1])
        self.index.add(np.array(embeddings))
        self.texts = texts
        logger.info("FAISS index created with text chunks")

    def query(self, query, top_k=3):
        """Retrieve top K similar text chunks"""
        query_vec = self.model.encode([query])
        scores, ids = self.index.search(query_vec, top_k)
        results = [self.texts[i] for i in ids[0]]
        logger.info(f"Retrieved {len(results)} chunks for query: {query}")
        return results
