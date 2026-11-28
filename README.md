# Feedback Pipeline

Параллельный пайплайн анализа отзывов на базе LangChain.

Пайплайн принимает текст отзыва и одновременно выполняет:
- определение тональности (`positive` / `neutral` / `negative`)
- краткое саммари (до 10 слов)
- базовую статистику текста (количество слов и знаков препинания)

Поддерживает как пакетную обработку (`.batch()`), так и стриминг (`.stream()`).

## Возможности

- Параллельное выполнение нескольких задач через `RunnableParallel`
- Стриминг ответов LLM
- Fallback на случай недоступности модели
- Нормализация текста перед обработкой
- Легко расширяется новыми ветками анализа

## Технологии

- Python 3.11+
- LangChain
- Claude (через OpenAI-compatible API)

## Быстрый старт

```bash
git clone https://github.com/Recanos/feedback-pipeline.git
cd feedback-pipeline
python -m venv .venv
source .venv/bin/activate  # или .venv\Scripts\activate на Windows
pip install -r requirements.txt