import os
from langchain_openai import ChatOpenAI
from langchain_huggingface import HuggingFaceEmbeddings

from config import BASE_URL, HF_TOKEN, LLM_MODELS, EMBEDDING_MODEL_ID, EMBEDDING_DEVICE


def _build_llm(model_key: str) -> ChatOpenAI:
    if not HF_TOKEN:
        raise ValueError(
            "HF_TOKEN is not set. "
            "Add it to your .env file or export it as an environment variable."
        )

    if model_key not in LLM_MODELS:
        raise KeyError(
            f"Unknown model key '{model_key}'. "
            f"Valid keys: {list(LLM_MODELS.keys())}"
        )

    settings = LLM_MODELS[model_key]

    return ChatOpenAI(
        model=settings["model"],
        base_url=BASE_URL,
        api_key=HF_TOKEN,
        temperature=settings["temperature"],
    )


# ── Module-level singletons ───────────────────────────────────────────────


code_llm: ChatOpenAI = _build_llm("code")
explain_llm: ChatOpenAI = _build_llm("explain")
self_learning_llm: ChatOpenAI = _build_llm("self_learning")

embedding_model: HuggingFaceEmbeddings = HuggingFaceEmbeddings(
    model_name=EMBEDDING_MODEL_ID,
    model_kwargs={"device": EMBEDDING_DEVICE},
)
