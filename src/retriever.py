from langchain_classic.schema import Document
from langchain_core.vectorstores import VectorStoreRetriever

from config import RETRIEVER_K, CONFIDENCE_THRESHOLD
from vectorstore import vectorstore


# ── LangChain Retriever (for chain composition) ───────────────────────────

retriever: VectorStoreRetriever = vectorstore.as_retriever(
    search_type="similarity",
    search_kwargs={"k": RETRIEVER_K},
)
 
# ── Confidence-Gated Retrieval ────────────────────────────────────────────

def retrieve_with_confidence(
    query: str,
    threshold: float = CONFIDENCE_THRESHOLD,
) -> tuple[Document | None, bool]:
   
    results = vectorstore.similarity_search_with_score(query, k=1)

    if not results:
        return None, False

    doc, score = results[0]
    print(f"   🔬 [DEBUG] L2 distance: {score:.4f} | threshold: {threshold}")

    if score >= threshold:
        return None, False

    return doc, True


# ── Context Formatter ─────────────────────────────────────────────────────

def format_context(query: str) -> str:
    
    docs = retriever.invoke(query)

    if not docs:
        return ""

    return "\n\n".join(
        f"Prompt:\n{doc.page_content}\nSolution:\n{doc.metadata['solution']}"
        for doc in docs
    )


# ── Smoke test (run directly: python retriever.py) ────────────────────────

if __name__ == "__main__":
    print("🔍 Running retriever.py smoke test...\n")

    queries = [
        ("known",   "Write a function to check if a string is a palindrome"),
        ("unknown", "Simulate quantum entanglement between two particles"),
    ]

    for label, query in queries:
        print(f"  Query [{label}]: {query}")

        # Confidence gate
        doc, confident = retrieve_with_confidence(query)
        print(f"  Confident: {confident}")
        if doc:
            print(f"  Top doc:   {doc.page_content[:80].strip()}...")

        # Context formatter
        context = format_context(query)
        if context:
            print(f"  Context:   {context[:120].strip()}...")
        else:
            print("  Context:   (empty — no results)")

        print()