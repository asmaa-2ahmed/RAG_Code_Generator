import sys
import pandas as pd
from langchain_classic.schema import Document
from langchain_chroma import Chroma

from config import (
    CHROMA_DB_PATH,
    COLLECTION_NAME,
    HUMANEVAL_PARQUET_URL,
    RETRIEVER_K,
)
from model_loader import embedding_model


# ── Core Factory ──────────────────────────────────────────────────────────

def get_vectorstore() -> Chroma:

    return Chroma(
        collection_name=COLLECTION_NAME,
        embedding_function=embedding_model,
        persist_directory=CHROMA_DB_PATH,
    )


# ── Dataset Loader ────────────────────────────────────────────────────────

def _load_humaneval_documents() -> list[Document]:

    print(f"  📥 Loading HumanEval dataset from:\n     {HUMANEVAL_PARQUET_URL}")
    df = pd.read_parquet(HUMANEVAL_PARQUET_URL)
    print(f"  📊 Loaded {len(df)} rows | columns: {list(df.columns)}")

    documents = [
        Document(
            page_content=row["prompt"],
            metadata={
                "task_id":     row["task_id"],
                "solution":    row["canonical_solution"],
                "entry_point": row["entry_point"],
            },
        )
        for _, row in df.iterrows()
    ]

    print(f"  📝 Converted {len(documents)} documents")
    return documents


# ── Builder ───────────────────────────────────────────────────────────────

def build_vectorstore() -> Chroma:

    documents = _load_humaneval_documents()

    print(f"\n  🔨 Embedding & persisting to: {CHROMA_DB_PATH}")

    # NOTE: from_documents() uses `embedding` (not `embedding_function`)
    # The constructor uses `embedding_function` — they are different kwargs.
    vs = Chroma.from_documents(
        documents=documents,
        embedding=embedding_model,
        collection_name=COLLECTION_NAME,
        persist_directory=CHROMA_DB_PATH,
    )

    print(f"  ✅ Vector store built — {len(documents)} documents stored.")
    return vs

vectorstore: Chroma = get_vectorstore()


# ── CLI entry point ───────────────────────────────────────────────────────

if __name__ == "__main__":

    if "--build" in sys.argv:
        print("🔨 Build mode — loading HumanEval and populating Chroma...\n")
        vectorstore = build_vectorstore()

    # Smoke test — basic similarity search
    print("\n🔍 Running smoke test...\n")
    try:
        query = "Write a function to check if a string is a palindrome"
        results = vectorstore.similarity_search(query, k=RETRIEVER_K)

        if results:
            print(f"  ✅ similarity_search returned {len(results)} docs")
            print(f"  📄 Top result preview:\n     {results[0].page_content[:120].strip()}...")
        else:
            print("  ⚠️  No results — DB may be empty. Run with --build first.")

    except Exception as e:
        print(f"  ❌ FAILED: {e}")