import os
from dotenv import load_dotenv

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

FAISS_INDEX_PATH = "faiss_index"

EMBEDDING_MODEL = "sentence-transformers/all-mpnet-base-v2"

LLM_MODEL = "llama-3.1-8b-instant"

# Default similarity threshold for PDF retrieval (0–1, lower = stricter)
DEFAULT_SIMILARITY_THRESHOLD = 0.5

