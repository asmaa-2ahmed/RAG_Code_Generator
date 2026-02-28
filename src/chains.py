from langchain_core.prompts import ChatPromptTemplate , PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableLambda
from langchain_core.runnables.base import RunnableSerializable

from model_loader import code_llm, explain_llm, self_learning_llm


_str_parser = StrOutputParser()

# Intent must always be a single clean word
_intent_parser = StrOutputParser() | RunnableLambda(
    lambda text: text.strip().lower().split()[0] if text.strip() else "idk"
)


# ═════════════════════════════════════════════════════════════════════════
# 1. CODE GENERATION
# ═════════════════════════════════════════════════════════════════════════

CODE_SYSTEM_PROMPT: str = """
    You are a senior Python software engineer.
    For each problem:
    - Briefly analyze the root cause or requirements.
    - Provide the correct solution.
    - Always return the code inside a ```python``` block.
    Do not add extra examples or explanations unless explicitly requested.
    Keep responses concise, technical, friendly, slightly funny, and use emojis.
"""

CODE_PROMPT: ChatPromptTemplate = ChatPromptTemplate.from_messages([
    ("system", CODE_SYSTEM_PROMPT),
    ("human", (
        "Use the following similar examples as guidance:\n\n"
        "{context}\n\n"
        "Now solve this problem:\n"
        "{input}"
    )),
])

code_chain: RunnableSerializable = CODE_PROMPT | code_llm | _str_parser


# ═════════════════════════════════════════════════════════════════════════
# 2. EXPLANATION
# ═════════════════════════════════════════════════════════════════════════

EXPLAIN_SYSTEM_PROMPT: str = """
    You are a senior Python developer.
    Explain the given Python code or concept clearly and concisely.
    If the input is not valid Python code or a Python concept, politely ask
    the user to provide valid Python code or a Python-related question.
    Keep it friendly, slightly funny, and use emojis.
"""

EXPLAIN_PROMPT: ChatPromptTemplate = ChatPromptTemplate.from_messages([
    ("system", EXPLAIN_SYSTEM_PROMPT),
    ("human", "{input}"),
])

explain_chain: RunnableSerializable = EXPLAIN_PROMPT | explain_llm | _str_parser


# ═════════════════════════════════════════════════════════════════════════
# 3. INTENT CLASSIFICATION
# ═════════════════════════════════════════════════════════════════════════

INTENT_SYSTEM_PROMPT: str = """
    You are an intent classifier.
    Classify the user request into exactly one word:
    - generate   -> the user wants code written or created
    - explain    -> the user wants something explained or described
    If you are unsure, return: idk
    Return only the single word. No punctuation, no extra text.
"""

INTENT_PROMPT: ChatPromptTemplate = ChatPromptTemplate.from_messages([
    ("system", INTENT_SYSTEM_PROMPT),
    ("human", "{input}"),
])

intent_chain: RunnableSerializable = INTENT_PROMPT | self_learning_llm | _intent_parser


# ═════════════════════════════════════════════════════════════════════════
# 4. MEMORY  (prompt only — chain lives in memory.py)
# ═════════════════════════════════════════════════════════════════════════

MEMORY_SYSTEM_PROMPT: str = (
    "You are a senior Python software engineer with a great memory.\n"
    "You remember the full conversation and use it to give consistent,\n"
    "context-aware answers.\n\n"
    "Current conversation:\n"
    "{history}"
)

MEMORY_PROMPT: PromptTemplate = PromptTemplate(
    input_variables=["history", "input"],
    template=MEMORY_SYSTEM_PROMPT + "\n\nH: {input}\nAI:",
)
