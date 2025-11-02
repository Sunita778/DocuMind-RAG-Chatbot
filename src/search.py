from src.logger import logger

def retrieve_context(vector_store, query):
    """Retrieve top matching context for the user query"""
    results = vector_store.query(query)
    context = " ".join(results)
    logger.info(f"Context retrieved for query: '{query}'")
    return context
