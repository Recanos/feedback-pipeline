import re
import string

from langchain.chat_models import init_chat_model
from langchain_core.messages import SystemMessage, HumanMessage
from langchain_core.runnables import RunnableLambda, RunnableParallel

from src.settings import settings


llm = init_chat_model(
    model=settings.MODEL,
    base_url=settings.BASE_URL,
    api_key=settings.API_KEY,
    temperature=0,
    model_provider="openai",
)

def error_fallback(_):
    yield "Модель недоступна!"


llm = llm.with_fallbacks([RunnableLambda(error_fallback)])


def prepare_feedback(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip()


def sentiment(text: str):
    messages = [
        SystemMessage(content="Оцени тональность текста строго одним словом: positive, neutral или negative."),
        HumanMessage(content=text),
    ]
    for chunk in llm.stream(messages):
        if chunk.content:
            yield chunk.content


def summary(text: str):
    messages = [
        SystemMessage(content="Перескажи отзыв одним предложением максимум из 10 слов."),
        HumanMessage(content=text),
    ]
    for chunk in llm.stream(messages):
        if chunk.content:
            yield chunk.content


def stats(text: str):
    words = re.findall(r"\w+", text)
    punct = string.punctuation + "«»—–…"
    yield {
        "words": len(words),
        "punctuation": sum(1 for c in text if c in punct),
    }


pipe = (
    RunnableLambda(prepare_feedback)
    | RunnableParallel(
        tone=RunnableLambda(sentiment),
        summary=RunnableLambda(summary),
        statistics=RunnableLambda(stats),
    )
)