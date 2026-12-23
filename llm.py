from langchain_groq import ChatGroq
from langchain_core.globals import set_llm_cache
from langchain_community.cache import SQLiteCache
from config import GROQ_HEAVY_MODEL, GROQ_MODEL, CACHE_PATH, TEMPERATURE
import os

_api_key = os.environ.get("GROQ_API_KEY", "")

# Light JSON tasks (domain, PII, search queries, plot selection)
_qwen_fast = ChatGroq(
    model=GROQ_MODEL,
    groq_api_key=_api_key,
    temperature=TEMPERATURE,
    max_tokens=600,
)
_oss_fast = ChatGroq(
    model=GROQ_HEAVY_MODEL,
    groq_api_key=_api_key,
    temperature=TEMPERATURE,
    max_tokens=600,
    reasoning_effort="low",
)

# Heavy synthesis tasks (data analyst, causal reasoning, 800-900 word report)
_oss_heavy = ChatGroq(
    model=GROQ_HEAVY_MODEL,
    groq_api_key=_api_key,
    temperature=TEMPERATURE,
    max_tokens=1600,
    reasoning_effort="low",
)
_qwen_fallback = ChatGroq(
    model=GROQ_MODEL,
    groq_api_key=_api_key,
    temperature=TEMPERATURE,
    max_tokens=950,
)

# Follow-up chat
_qwen_chat = ChatGroq(
    model=GROQ_MODEL,
    groq_api_key=_api_key,
    temperature=TEMPERATURE,
    max_tokens=800,
)
_oss_chat = ChatGroq(
    model=GROQ_HEAVY_MODEL,
    groq_api_key=_api_key,
    temperature=TEMPERATURE,
    max_tokens=800,
    reasoning_effort="low",
)

fast_llm = _qwen_fast.with_fallbacks([_oss_fast])
llm = _oss_heavy.with_fallbacks([_qwen_fallback])
chat_llm = _qwen_chat.with_fallbacks([_oss_chat])

set_llm_cache(SQLiteCache(database_path=CACHE_PATH))
