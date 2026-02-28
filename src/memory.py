from langchain_classic.memory import ConversationSummaryMemory
from langchain_classic.chains import ConversationChain

from model_loader import self_learning_llm
from chains import MEMORY_PROMPT


# ── Factories ─────────────────────────────────────────────────────────────

def get_memory() -> ConversationSummaryMemory:
    return ConversationSummaryMemory(
        llm=self_learning_llm,
        memory_key="history",
    )


def get_conversation() -> ConversationChain:
    return ConversationChain(
        llm=self_learning_llm,
        prompt=MEMORY_PROMPT,
        memory=get_memory(),
        verbose=False,
    )

