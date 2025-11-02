from transformers import pipeline
from src.logger import logger

class Generator:
    def __init__(self, model_name="facebook/bart-large-cnn"):
        """Initialize Hugging Face generation pipeline"""
        self.generator = pipeline("text2text-generation", model=model_name)
        logger.info(f"Text generation model loaded: {model_name}")

    def generate_answer(self, context, query):
        """Generate answer using context"""
        prompt = f"Context: {context}\nQuestion: {query}\nAnswer:"
        result = self.generator(prompt, max_length=200, do_sample=True)
        answer = result[0]["generated_text"]
        logger.info(f"Generated answer for query: {query}")
        return answer
