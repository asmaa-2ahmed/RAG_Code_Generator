from typing import Dict
from memory import get_conversation
from router import route
from retriever import retrieve_with_confidence


# ── Orchestrator ──────────────────────────────────────────────────────────

class ConversationOrchestrator:

    def __init__(self, session_id: str = "default"):
        self.session_id = session_id
        self._conv = get_conversation()
        self._history: list[tuple[str, str]] = []

    # ── Public API ────────────────────────────────────────────────────────

    def chat(self, user_input: str) -> str:

        user_input = user_input.strip()

        # Determine whether to route or converse
        _, confident = retrieve_with_confidence(user_input)

        if confident or _looks_technical(user_input):
            response = route(user_input, session_id=self.session_id)
        else:
            response = self._conv.predict(input=user_input)

        # Store in raw history for display / logging
        self._history.append(("user", user_input))
        self._history.append(("assistant", response))

        return response

    def teach(
        self,
        function_name: str,
        code: str,
        explanation: str,
    ) -> str:

        from self_learning import learn_new_function
        return learn_new_function(function_name, code, explanation, self.session_id)

    def get_history(self) -> list[tuple[str, str]]:
        """Return the full conversation history as (role, message) tuples."""
        return self._history.copy()

    def clear(self) -> None:
        """Reset memory and history for this session."""
        self._conv = get_conversation()
        self._history.clear()
        print(f"  🧹 Session '{self.session_id}' cleared.")


# ── Intent Heuristic ──────────────────────────────────────────────────────

def _looks_technical(text: str) -> bool:
    
    keywords = {
        "function", "write", "create", "implement", "code", "class",
        "algorithm", "script", "def ", "return", "loop", "sort", "search",
        "explain", "how does", "what is", "difference between",
    }
    lower = text.lower()
    return any(kw in lower for kw in keywords)


# ── Session Registry ──────────────────────────────────────────────────────

_sessions: Dict[str, ConversationOrchestrator] = {}


def get_orchestrator(session_id: str = "default") -> ConversationOrchestrator:
    
    if session_id not in _sessions:
        _sessions[session_id] = ConversationOrchestrator(session_id)
    return _sessions[session_id]


# ── Smoke test (run directly: python conversation.py) ─────────────────────

if __name__ == "__main__":
    print("🔍 Running conversation.py smoke test...\n")

    orch = get_orchestrator("smoke_session")

    turns = [
        "Write a function to check if a number is even",
        "Can you explain how that works?",
        "My name is Asmaa.",
        "What is my name?",
    ]

    for turn in turns:
        print(f"  👤 User: {turn}")
        try:
            response = orch.chat(turn)
            print(f"  🤖 Assistant: {response[:200].strip()}...\n")
        except Exception as e:
            print(f"  ❌ FAILED: {e}\n")

    print(f"  📜 History length: {len(orch.get_history())} messages")