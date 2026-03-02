# Cognee RAG Adapter (add + cognify)

Да, это можно сделать: `add` и `cognify` можно использовать как отдельный ingestion-блок для вашей внешней RAG-системы.

Эта папка содержит минимальный адаптер, чтобы вы подключили Cognee как "подсистему памяти/индексации", а свой retrieval/генерацию оставили в вашем проекте.

## Что внутри

- `cognee_bridge.py` — тонкий bridge-класс с методами:
  - `add()` / `add_sync()`
  - `cognify()` / `cognify_sync()`
- `example_usage.py` — минимальный пример запуска.
- `requirements.txt` — базовая зависимость.

## Как встроить в отдельный RAG проект

1. Скопируйте папку `rag_adapter/` в ваш внешний репозиторий.
2. Установите зависимости:

```bash
pip install -r requirements.txt
```

3. Настройте окружение для Cognee (минимум LLM/embeddings провайдер).
4. Подключите адаптер в ваш ingestion pipeline:

```python
from rag_adapter.cognee_bridge import CogneeBridge, CognifyOptions

bridge = CogneeBridge(dataset="my-rag-dataset")

bridge.add_sync([
    "raw text chunk from your ETL",
    "./documents/product_spec.pdf",
])

bridge.cognify_sync(
    CognifyOptions(
        chunk_size=1200,
        chunks_per_batch=50,
        incremental_loading=True,
    )
)
```

## Как это состыковать с вашей RAG архитектурой

Рекомендуемый flow:

1. Ваш ETL/loader собирает данные (S3, Notion, Confluence и т.д.).
2. Передаёте данные в `bridge.add(...)`.
3. Запускаете `bridge.cognify(...)` для построения структуры знаний.
4. Дальше используете **свой** retriever/query-router/generator поверх вашего текущего стека.

## Важные замечания

- Адаптер не заменяет ваш retrieval-слой; он закрывает шаги ingest + knowledge construction.
- Если вы хотите полностью отделить Cognee от монорепо, самый безопасный путь — использовать опубликованный пакет `cognee` и этот bridge.
- Для больших наборов данных используйте `run_in_background=True` и мониторинг pipeline-run статусов через API/SDK.
