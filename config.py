from pathlib import Path

BASE_DIR = Path(__file__).parent
INDEX_PATH = BASE_DIR / "vector_store" / "index.faiss"
CHUNKS_PATH = BASE_DIR / "vector_store" / "chunks.json"

EMBEDDING_MODEL = "all-MiniLM-L6-v2"
GROQ_MODEL = "openai/gpt-oss-120b"

TOP_K = 4
MIN_SCORE = 0.30   # raise if off-topic questions get through, lower if real ones are refused
MAX_QUESTION_CHARS = 500
NOT_FOUND = "I couldn't find this in the university documents"
