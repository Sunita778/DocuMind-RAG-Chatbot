# import streamlit as st
# import requests
# import os
# from dotenv import load_dotenv

# # Load env
# load_dotenv()

# BACKEND_URL = "http://127.0.0.1:8000"
# RAG_API_KEY = os.getenv("RAG_API_KEY")

# st.title(" RAG Chatbot")
# st.write("Upload a text file and ask questions about its content.")

# if "file_loaded" not in st.session_state:
#     st.session_state.file_loaded = False

# # Upload file
# file = st.file_uploader("Upload a text file", type=["txt", "pdf"])
# if file and not st.session_state.file_loaded:
#     with open("uploaded.txt", "wb") as f:
#         f.write(file.read())

#     headers = {"Authorization": f"Bearer {RAG_API_KEY}"}
#     res = requests.post(f"{BACKEND_URL}/load/", params={"file_path": "uploaded.txt"}, headers=headers)

#     if res.status_code == 200:
#         st.success("File loaded successfully!")
#         st.session_state.file_loaded = True
#     else:
#         st.error("Failed to load file!")

# # Ask question
# query = st.text_input("Your question:")
# if st.button("Ask") and query:
#     headers = {"Authorization": f"Bearer {RAG_API_KEY}"}
#     res = requests.post(f"{BACKEND_URL}/ask/", params={"query": query}, headers=headers)

#     if res.status_code == 200:
#         st.markdown("### Answer:")
#         st.write(res.json()["answer"])
#     else:
#         st.error("Error: " + res.json().get("detail", "Something went wrong"))


import streamlit as st
from sentence_transformers import SentenceTransformer
from transformers import pipeline
import faiss
import numpy as np
import fitz  # PyMuPDF
import os


def load_text(file_path):
    """Load text or PDF content"""
    ext = os.path.splitext(file_path)[1].lower()
    text = ""

    # If text file 
    if ext == ".txt":
        with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
            text = f.read()
    # If PDF file
    elif ext == ".pdf":
        with fitz.open(file_path) as pdf:
            for page in pdf:
                text += page.get_text("text") + "\n"
    # Unsupported file
    else:
        st.error("Unsupported file format. Please upload .txt or .pdf")
    return text.strip()


def chunk_text(text, chunk_size=300):
    """Split text into smaller chunks"""
    words = text.split()
    # Create chunks
    return [" ".join(words[i:i+chunk_size]) for i in range(0, len(words), chunk_size)]


#  Model Setup
@st.cache_resource  ## Cache models so they load once
def load_models():
    """Load embedding and generation models"""
    embedder = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")   # Creates embeddings
    generator = pipeline("text2text-generation", model="facebook/bart-large-cnn")  # Generates answers
    return embedder, generator


def build_vector_store(texts, embedder):
    """Create FAISS vector store"""
    embeddings = embedder.encode(texts)   # convert texts to embeddings/vectors
    index = faiss.IndexFlatL2(embeddings.shape[1]) # L2 distance index
    index.add(np.array(embeddings)) # add embeddings to index
    return index, texts 


def retrieve_context(query, index, texts, embedder, top_k=3):
    """Retrieve most relevant chunks"""
    q_vec = embedder.encode([query]) # convert query to embedding
    scores, ids = index.search(q_vec, top_k) # search most similar chunks
    return " ".join([texts[i] for i in ids[0]]) # combine chunks into single context string


def generate_answer(query, context, generator):
    """Generate an answer based on retrieved context"""
    prompt = f"Context: {context}\nQuestion: {query}\nAnswer:" # feed context and query to model
    result = generator(prompt, max_length=200, do_sample=True) # generate answer
    return result[0]["generated_text"]


#  Streamlit UI
st.title("Simple RAG Chatbot")
st.write("Upload a file, then ask questions about its content!")

# load models
embedder, generator = load_models()
# File uploader
uploaded_file = st.file_uploader("Upload a text or PDF file", type=["txt", "pdf"])

if uploaded_file:
    file_path = os.path.join("uploaded_file" + os.path.splitext(uploaded_file.name)[1]) # save uploaded file
    with open(file_path, "wb") as f:
        f.write(uploaded_file.read())

    st.success("File uploaded successfully!")

    # Load and embed
    text = load_text(file_path)
    chunks = chunk_text(text)
    index, texts = build_vector_store(chunks, embedder)
    st.info("Data processed and indexed.")

    # Ask questions
    query = st.text_input("Ask a question about the document:")
    if query:
        # retrieve context and generate answer
        context = retrieve_context(query, index, texts, embedder)
        answer = generate_answer(query, context, generator)
        # display answer
        st.subheader("🧠 Answer:")
        st.write(answer)
