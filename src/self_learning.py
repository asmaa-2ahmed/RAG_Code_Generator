from typing import Dict
from langchain_classic.schema import Document

from vectorstore import vectorstore

from retriever import retrieve_with_confidence # will be removed in final version, just here for the smoke test at the bottom


learning_buffer: Dict[str, str] = {}


# ── Step 1: Unknown Query Handler ─────────────────────────────────────────

def self_learning_generate(
    user_query: str,
    session_id: str = "default",) -> str:
    
    learning_buffer[session_id] = user_query

    return (
        "🤔 I don't know this yet!\n"
        "Can you teach me the correct solution? Please provide:\n"
        "  1. Code\n"
        "  2. Explanation\n"
        "  3. Example usage\n\n"
        "Call: learn_new_function(function_name, code, explanation, session_id)"
    )


# ── Step 2: Knowledge Injection ───────────────────────────────────────────

def learn_new_function(
    function_name: str,
    code: str,
    explanation: str,
    session_id: str = "default",) -> str:
    
    original_query = learning_buffer.get(session_id, function_name)

    document_text = (
        f"Query: {original_query}\n\n"
        f"Function: {function_name}\n\n"
        f"Code:\n{code}\n\n"
        f"Explanation:\n{explanation}"
    )

    new_doc = Document(
        page_content=document_text,
        metadata={
            "type":           "user_taught",
            "function_name":  function_name,
            "original_query": original_query,
            "solution":       code,         # keeps metadata consistent with HumanEval docs
        },
    )

    vectorstore.add_documents([new_doc])

    # Clear the buffer — this session's query is resolved
    learning_buffer.pop(session_id, None)

    return f"✅ Got it! I've learned '{function_name}' and stored it for future use 🚀"
