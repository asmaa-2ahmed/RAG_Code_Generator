import os
from dotenv import load_dotenv

load_dotenv()

HF_TOKEN = os.getenv("HF_TOKEN")

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
assets_dir = os.path.join(BASE_DIR, 'assets')


BASE_URL: str = "https://router.huggingface.co/v1"


# ── LLMs Settings ───────────────────────────────────────────────────────────

LLM_MODELS = {
    "code": {
        "model": "Qwen/Qwen3-Coder-480B-A35B-Instruct:hyperbolic",
        "temperature": 0.7,
    },
    "explain": {
        "model": "Qwen/Qwen3-4B-Instruct-2507:nscale",
        "temperature": 0.7,
    },
    "self_learning": {
        "model": "openai/gpt-oss-20b:groq",
        "temperature": 0.7,
    },
}

# ── Embedding Model Settings ───────────────────────────────────────────────

EMBEDDING_MODEL_ID: str = "sentence-transformers/all-MiniLM-L6-v2"
EMBEDDING_DEVICE: str = "cpu"

# ── Chroma Vector Store Settings ───────────────────────────────────────────

CHROMA_DB_PATH = os.path.join(assets_dir, "humaneval_db")
COLLECTION_NAME = "code_generator_collection"

# ── Retrieval Settings ─────────────────────────────────────────────────────

RETRIEVER_K: int = 3                
CONFIDENCE_THRESHOLD: float = 1.2   

# ── Dataset Settings ───────────────────────────────────────────────────────

HUMANEVAL_PARQUET_URL: str = (
    "hf://datasets/openai/openai_humaneval/"
    "openai_humaneval/test-00000-of-00001.parquet"
)

# ── Conversation  ───────────────────────────────────────────────────────
DEFAULT_SESSION_ID: str = "default_session"