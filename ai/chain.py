import httpx
from langchain_openai import ChatOpenAI
from langchain_core.prompts import (
    ChatPromptTemplate,
    HumanMessagePromptTemplate,
    SystemMessagePromptTemplate,
    MessagesPlaceholder,
)
from langchain_core.messages import HumanMessage, AIMessage
from langchain_core.output_parsers import StrOutputParser

from config.config import OPENROUTER_API_KEY, OPENROUTER_BASE_URL, MODEL_ID, MODEL_TEMPERATURE


_model = ChatOpenAI(
    model=MODEL_ID,
    openai_api_key=OPENROUTER_API_KEY,
    openai_api_base=OPENROUTER_BASE_URL,
    temperature=MODEL_TEMPERATURE,
    http_client=httpx.Client(verify=False),
)

_prompt = ChatPromptTemplate.from_messages([
    SystemMessagePromptTemplate.from_template("{system_prompt}"),
    MessagesPlaceholder(variable_name="history"),
    HumanMessagePromptTemplate.from_template("{user_prompt}"),
])

_chain = _prompt | _model | StrOutputParser()


def get_response(system_prompt: str, user_prompt: str, history: list[dict] | None = None) -> dict:
    lc_history: list[HumanMessage | AIMessage] = []
    for msg in (history or []):
        if msg.get("role") == "user":
            lc_history.append(HumanMessage(content=msg["content"]))
        elif msg.get("role") == "assistant":
            lc_history.append(AIMessage(content=msg["content"]))

    text: str = _chain.invoke({
        "system_prompt": system_prompt,
        "user_prompt":   user_prompt,
        "history":       lc_history,
    })
    return {"response": text}
