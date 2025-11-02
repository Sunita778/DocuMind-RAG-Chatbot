# from src.logger import logger
# from src.exceptions import DataLoadError

# def load_text_file(file_path):
#     """Load content from text file"""
#     try:
#         with open(file_path, "r", encoding="utf-8") as f:
#             text = f.read()
#         logger.info(f"Loaded text file: {file_path}")
#         return text
#     except Exception as e:
#         logger.error(f"Error loading file {file_path}: {e}")
#         raise DataLoadError(str(e))


import fitz  # PyMuPDF
from src.logger import logger
from src.exceptions import DataLoadError
import os

def load_text_file(file_path):
    """Load content from text or PDF file"""
    try:
        ext = os.path.splitext(file_path)[1].lower()

        # --- For text files ---
        if ext == ".txt":
            with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
                text = f.read()
            logger.info(f"Loaded text file: {file_path}")

        # --- For PDF files ---
        elif ext == ".pdf":
            text = ""
            with fitz.open(file_path) as pdf:
                for page_num, page in enumerate(pdf, start=1):
                    page_text = page.get_text("text")
                    text += page_text + "\n"
            logger.info(f"Loaded PDF file with {len(pdf)} pages: {file_path}")

        else:
            raise DataLoadError(f"Unsupported file type: {ext}")

        return text.strip()

    except Exception as e:
        logger.error(f"Error loading file {file_path}: {e}")
        raise DataLoadError(str(e))
