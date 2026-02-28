from retriever import retrieve_with_confidence, format_context
from self_learning import self_learning_generate
from chains import code_chain, explain_chain, intent_chain


# ── Fallback ──────────────────────────────────────────────────────────────

def _fallback(intent: str) -> str:
    return (
        f"❓ Couldn't confidently classify your request (got: '{intent}'). "
        "Try rephrasing as a code generation or explanation request!"
    )


# ── Router ────────────────────────────────────────────────────────────────

def route(user_query: str, session_id: str = "default") -> str:
    
    # ── Step 1: Confidence-gated retrieval ────────────────────────────────
    doc, confident = retrieve_with_confidence(user_query)

    # ── Step 2: Unknown query → ask user to teach ─────────────────────────
    if not confident:
        return self_learning_generate(user_query, session_id)

    # ── Step 3: User-taught doc → skip intent, use learned code directly ──
    if doc and doc.metadata.get("type") == "user_taught":
        print("   📚 [INFO] Using user-taught knowledge")
        context = f"Learned function:\n{doc.page_content}"
        return code_chain.invoke({"input": user_query, "context": context})

    # ── Step 4: HumanEval doc → classify intent then dispatch ─────────────
    intent = intent_chain.invoke({"input": user_query})
    print(f"   🧭 [INFO] Intent: '{intent}'")

    if intent == "generate":
        context = format_context(user_query)
        return code_chain.invoke({"input": user_query, "context": context})

    if intent == "explain":
        return explain_chain.invoke({"input": user_query})

    return _fallback(intent)


# ── Smoke test (run directly: python router.py) ───────────────────────────

if __name__ == "__main__":
    print("🔍 Running router.py smoke test...\n")

    test_cases = [
        ("generate — known",  "Write a function to check if a string is a palindrome"),
        ("explain  — known",  "Explain how the sorted() function works in Python"),
        ("unknown  — unseen", "Write a quantum entanglement simulation function"),
    ]

    for label, query in test_cases:
        print(f"{'─' * 60}")
        print(f"  [{label}]\n  Query: {query}\n")
        try:
            result = route(query, session_id=label)
            print(f"  Response:\n{result[:300].strip()}...")
        except Exception as e:
            print(f"  ❌ FAILED: {e}")
        print()