<div align="center">
  <a href="https://github.com/topoteretes/cognee">
    <img src="https://raw.githubusercontent.com/topoteretes/cognee/refs/heads/dev/assets/cognee-logo-transparent.png" alt="Cognee Logo" height="60">
  </a>

  <br />

  Cognee - Build AI memory with a Knowledge Engine that learns

  <p align="center">
  <a href="https://www.youtube.com/watch?v=1bezuvLwJmw&t=2s">Demo</a>
  .
  <a href="https://docs.cognee.ai/">Docs</a>
  .
  <a href="https://cognee.ai">Learn More</a>
  ·
  <a href="https://discord.gg/NQPKmU5CCg">Join Discord</a>
  ·
  <a href="https://www.reddit.com/r/AIMemory/">Join r/AIMemory</a>
  .
  <a href="https://github.com/topoteretes/cognee-community">Community Plugins & Add-ons</a>
  </p>


  [![GitHub forks](https://img.shields.io/github/forks/topoteretes/cognee.svg?style=social&label=Fork&maxAge=2592000)](https://GitHub.com/topoteretes/cognee/network/)
  [![GitHub stars](https://img.shields.io/github/stars/topoteretes/cognee.svg?style=social&label=Star&maxAge=2592000)](https://GitHub.com/topoteretes/cognee/stargazers/)
  [![GitHub commits](https://badgen.net/github/commits/topoteretes/cognee)](https://GitHub.com/topoteretes/cognee/commit/)
  [![GitHub tag](https://badgen.net/github/tag/topoteretes/cognee)](https://github.com/topoteretes/cognee/tags/)
  [![Downloads](https://static.pepy.tech/badge/cognee)](https://pepy.tech/project/cognee)
  [![License](https://img.shields.io/github/license/topoteretes/cognee?colorA=00C586&colorB=000000)](https://github.com/topoteretes/cognee/blob/main/LICENSE)
  [![Contributors](https://img.shields.io/github/contributors/topoteretes/cognee?colorA=00C586&colorB=000000)](https://github.com/topoteretes/cognee/graphs/contributors)
  <a href="https://github.com/sponsors/topoteretes"><img src="https://img.shields.io/badge/Sponsor-❤️-ff69b4.svg" alt="Sponsor"></a>

<p>
  <a href="https://www.producthunt.com/posts/cognee?embed=true&utm_source=badge-top-post-badge&utm_medium=badge&utm_souce=badge-cognee" target="_blank" style="display:inline-block; margin-right:10px;">
    <img src="https://api.producthunt.com/widgets/embed-image/v1/top-post-badge.svg?post_id=946346&theme=light&period=daily&t=1744472480704" alt="cognee - Memory&#0032;for&#0032;AI&#0032;Agents&#0032;&#0032;in&#0032;5&#0032;lines&#0032;of&#0032;code | Product Hunt" width="250" height="54" />
  </a>

  <a href="https://trendshift.io/repositories/13955" target="_blank" style="display:inline-block;">
    <img src="https://trendshift.io/api/badge/repositories/13955" alt="topoteretes%2Fcognee | Trendshift" width="250" height="55" />
  </a>
</p>

Use our knowledge engine to build personalized and dynamic memory for AI Agents.

  <p align="center">
  🌐 Available Languages
  :
  <!-- Keep these links. Translations will automatically update with the README. -->
  <a href="https://www.readme-i18n.com/topoteretes/cognee?lang=de">Deutsch</a> |
  <a href="https://www.readme-i18n.com/topoteretes/cognee?lang=es">Español</a> |
  <a href="https://www.readme-i18n.com/topoteretes/cognee?lang=fr">Français</a> |
  <a href="https://www.readme-i18n.com/topoteretes/cognee?lang=ja">日本語</a> |
  <a href="README_ko.md">한국어</a> |
  <a href="https://www.readme-i18n.com/topoteretes/cognee?lang=pt">Português</a> |
  <a href="https://www.readme-i18n.com/topoteretes/cognee?lang=ru">Русский</a> |
  <a href="https://www.readme-i18n.com/topoteretes/cognee?lang=zh">中文</a>
  </p>


<div style="text-align: center">
  <img src="https://raw.githubusercontent.com/topoteretes/cognee/refs/heads/main/assets/cognee_benefits.png" alt="Why cognee?" width="50%" />
</div>
</div>




## About Cognee

Cognee is an open-source knowledge engine that transforms your raw data into persistent and dynamic AI memory for Agents. It combines vector search, graph databases and self-improvement to make your documents both searchable by meaning and connected by relationships as they change and evolve.

Cognee offers default knowledge creation and search which we describe bellow. But with Cognee you can build your modular knowledge blocks!


:star: _Help us reach more developers and grow the cognee community. Star this repo!_


### Cognee Open Source:

- Interconnects any type of data — including past conversations, files, images, and audio transcriptions
- Replaces traditional database lookups with a unified knowledge engine built with graphs and vectors
- Reduces developer effort and infrastructure cost while improving quality and precision
- Provides Pythonic data pipelines for ingestion from 30+ data sources
- Offers high customizability through user-defined tasks, modular pipelines, and built-in search endpoints


## Basic Usage & Feature Guide

To learn more, [check out this short, end-to-end Colab walkthrough](https://colab.research.google.com/drive/12Vi9zID-M3fpKpKiaqDBvkk98ElkRPWy?usp=sharing) of Cognee's core features.

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/drive/12Vi9zID-M3fpKpKiaqDBvkk98ElkRPWy?usp=sharing)

## Quickstart

Let’s try Cognee in just a few lines of code. For detailed setup and configuration, see the [Cognee Docs](https://docs.cognee.ai/getting-started/installation#environment-configuration).

### Prerequisites

- Python 3.10 to 3.13

### Step 1: Install Cognee

You can install Cognee with **pip**, **poetry**, **uv**, or your preferred Python package manager.

```bash
uv pip install cognee
```

### Step 2: Configure the LLM
```python
import os
os.environ["LLM_API_KEY"] = "YOUR OPENAI_API_KEY"
```
Alternatively, create a `.env` file using our [template](https://github.com/topoteretes/cognee/blob/main/.env.template).

To integrate other LLM providers, see our [LLM Provider Documentation](https://docs.cognee.ai/setup-configuration/llm-providers).

### Step 3: Run the Pipeline

Cognee will take your documents, generate a knowledge graph from them and then query the graph based on combined relationships.

Now, run a minimal pipeline:

```python
import cognee
import asyncio
from pprint import pprint


async def main():
    # Add text to cognee
    await cognee.add("Cognee turns documents into AI memory.")

    # Generate the knowledge graph
    await cognee.cognify()

    # Add memory algorithms to the graph
    await cognee.memify()

    # Query the knowledge graph
    results = await cognee.search("What does Cognee do?")

    # Display the results
    for result in results:
        pprint(result)


if __name__ == '__main__':
    asyncio.run(main())

```

As you can see, the output is generated from the document we previously stored in Cognee:

```bash
  Cognee turns documents into AI memory.
```

### Use the Cognee CLI

As an alternative, you can get started with these essential commands:

```bash
cognee-cli add "Cognee turns documents into AI memory."

cognee-cli cognify

cognee-cli search "What does Cognee do?"
cognee-cli delete --all

```

To open the local UI, run:
```bash
cognee-cli -ui
```

## Установка Cognee и подключение к Ollama (пошагово)

Ниже — рабочий сценарий для локального запуска Cognee с локальной LLM через Ollama.

### 1) Установите Cognee

Рекомендуемый способ:

```bash
uv pip install cognee
```

Альтернативно (если используете обычный pip):

```bash
pip install cognee
```

### 2) Установите и запустите Ollama

1. Скачайте Ollama: https://ollama.com/download
2. Убедитесь, что сервис доступен:

```bash
ollama --version
```

3. Поднимите необходимые модели:

```bash
ollama pull llama3.1:8b
ollama pull nomic-embed-text:latest
```

> `llama3.1:8b` используется как LLM для генерации/рассуждения, `nomic-embed-text` — для эмбеддингов и поиска.

### 3) Настройте переменные окружения для Ollama

Вариант через `.env` (можно взять за основу `.env.template`):

```env
LLM_API_KEY=ollama
LLM_MODEL=llama3.1:8b
LLM_PROVIDER=ollama
LLM_ENDPOINT=http://localhost:11434/v1

EMBEDDING_PROVIDER=ollama
EMBEDDING_MODEL=nomic-embed-text:latest
EMBEDDING_ENDPOINT=http://localhost:11434/api/embed
EMBEDDING_DIMENSIONS=768
HUGGINGFACE_TOKENIZER=nomic-ai/nomic-embed-text-v1.5
```

Почему нужно задавать всё сразу: для провайдера `ollama` Cognee валидирует связки переменных LLM и Embedding-конфигурации. Если указана только часть полей, конфигурация будет отклонена.

### 4) Запустите минимальный пайплайн

```python
import asyncio
import cognee


async def main():
    await cognee.add("Cognee turns documents into AI memory.")
    await cognee.cognify()
    await cognee.memify()
    result = await cognee.search("What does Cognee do?")
    print(result)


if __name__ == "__main__":
    asyncio.run(main())
```

Или через CLI:

```bash
cognee-cli add "Cognee turns documents into AI memory."
cognee-cli cognify
cognee-cli memify
cognee-cli search "What does Cognee do?"
```

### 5) Частые проблемы

- **`Connection refused` к `localhost:11434`** — Ollama не запущен или занят другой порт.
- **Модель не найдена** — выполните `ollama pull <model>`.
- **Ошибка по переменным окружения** — проверьте, что заданы все обязательные поля для LLM и embeddings.
- **Медленно работает на CPU** — используйте более лёгкую модель или GPU-конфигурацию Ollama.

## Demos & Examples

See Cognee in action:

### Persistent Agent Memory

[Cognee Memory for LangGraph Agents](https://github.com/user-attachments/assets/e113b628-7212-4a2b-b288-0be39a93a1c3)

### Simple GraphRAG

[Watch Demo](https://github.com/user-attachments/assets/f2186b2e-305a-42b0-9c2d-9f4473f15df8)

### Cognee with Ollama

[Watch Demo](https://github.com/user-attachments/assets/39672858-f774-4136-b957-1e2de67b8981)

## Архитектура и устройство проекта

Ниже — практический разбор того, как устроен репозиторий, за что отвечает каждая часть и как данные проходят через систему.

### 1) Общая карта репозитория

- `cognee/` — основной Python-пакет с API, CLI, инфраструктурой, бизнес-логикой, задачами и тестами.
- `cognee-mcp/` — MCP-сервер, который предоставляет возможности Cognee внешним агентам и клиентам через MCP-транспорт.
- `cognee-frontend/` — веб-интерфейс (Next.js) для локальной работы и демонстраций.
- `distributed/` — утилиты и инфраструктурные заготовки для распределённых сценариев исполнения.
- `examples/` — примеры использования API и сценариев (графы, память, мультимодальность и т.д.).
- `notebooks/` — Jupyter-ноутбуки для обучения, экспериментов и демо.
- `alembic/` — миграции схем для реляционных хранилищ.

### 2) Детально про `cognee/`

`cognee/` — это ядро, в котором реализован весь путь от данных до «памяти» для агентов.

#### `cognee/api/`

FastAPI-слой и маршруты версионированного API. Здесь находятся endpoint'ы для основных операций жизненного цикла знаний:

- добавление данных,
- построение/обновление памяти,
- поиск,
- удаление,
- работа с пользователями/датасетами,
- визуализация и настройка.

Если вы интегрируете Cognee как backend-сервис (а не только как библиотеку), чаще всего вы взаимодействуете именно с этим слоем.

#### `cognee/cli/`

Командный интерфейс (`cognee` / `cognee-cli`).

CLI — это тонкая «обёртка» над основными операциями пайплайна:

- `add` — загрузить/добавить данные,
- `cognify` — построить структурированное представление знаний,
- `memify` — применить механизмы «памяти» и оптимизации контекста,
- `search` — выполнить семантический/графовый поиск.

Это удобная точка входа для локальной разработки и быстрого smoke-тестирования интеграций.

#### `cognee/infrastructure/`

Адаптеры к внешним компонентам:

- базы данных,
- векторные/графовые хранилища,
- LLM-провайдеры,
- эмбеддинги,
- загрузчики/коннекторы источников,
- storage-слой.

Главная идея: доменная логика не должна жёстко зависеть от одного поставщика инфраструктуры. Поэтому замена провайдера происходит через настройки и адаптеры, а не через переписывание бизнес-кода.

#### `cognee/modules/`

Доменное ядро системы:

- графовая логика,
- retrieval,
- ontology,
- users,
- processing,
- observability и другие функциональные блоки.

Здесь сосредоточено «что» делает система, в отличие от `infrastructure/`, где описано «через что» она это делает.

#### `cognee/tasks/`

Переиспользуемые задачи пайплайна (например, обработка кода, web scraping, работа с хранилищами).

Когда нужно расширить поведение Cognee, предпочтительный путь — добавлять новый task или комбинировать существующие, а не менять низкоуровневый core-поток.

#### `cognee/eval_framework/`

Инструменты оценки качества. Используются для проверки эффективности retrieval/графовых стратегий и сравнения экспериментов.

#### `cognee/shared/`

Общие вспомогательные компоненты:

- утилиты,
- настройки,
- логирование,
- кросс-модульные helper'ы.

#### `cognee/tests/`

Тесты, разделённые по уровням:

- unit,
- integration,
- CLI/сценарные.

Такое разделение помогает отдельно проверять локальную корректность модулей и сквозное поведение пайплайнов.

### 3) Как работает проект (сквозной поток)

В высоком уровне Cognee реализует pipeline «данные → структура знаний → память → поиск/ответы»:

1. **Ingestion (`add`)**
   - Система принимает сырой контент (текст, документы и др.) через API/CLI/SDK.
   - Через loaders/коннекторы данные приводятся к внутреннему унифицированному виду.

2. **Knowledge construction (`cognify`)**
   - Создаются представления для retrieval: эмбеддинги, связи, графовые сущности/отношения.
   - Данные становятся не просто «кусочками текста», а связанным знанием.

3. **Memory shaping (`memify`)**
   - Применяются стратегии памяти: уплотнение, выбор релевантного контекста, оптимизация структуры для запросов.
   - Цель — повысить устойчивость ответов и качество long-term memory для агентов.

4. **Retrieval/Reasoning (`search`)**
   - По запросу пользователя выполняется комбинированный поиск по векторам и графу.
   - Возвращается релевантный контекст/результаты, которые можно напрямую использовать в агентных сценариях.

### 4) Точки входа и режимы запуска

Вы можете использовать Cognee в трёх основных режимах:

- **Как Python-библиотеку** — прямой вызов `cognee.add()`, `cognee.cognify()`, `cognee.search()` внутри вашего кода.
- **Как CLI** — быстрые сценарии в терминале без написания кода.
- **Как сервис (API/MCP/UI)** — запуск backend + MCP + frontend для интеграции с внешними системами и агентами.

### 5) Когда менять модуль, а когда добавлять новый

Практическое правило для контрибьюторов:

- нужен новый источник данных/хранилище/провайдер → добавляйте адаптер в `infrastructure/`;
- нужна новая бизнес-логика памяти/графа/retrieval → расширяйте `modules/`;
- нужен новый шаг конвейера → добавляйте task в `tasks/`;
- нужен внешний интерфейс → обновляйте `api/` или `cli/`.

Это сохраняет архитектуру модульной и уменьшает связность между слоями.

### 6) Минимальный практический сценарий

Типичный жизненный цикл для нового проекта:

1. Поднять окружение и настроить ключи LLM/эмбеддингов.
2. Добавить первичный набор данных через `add`.
3. Запустить `cognify` для построения структуры знаний.
4. Запустить `memify`, если нужен слой долговременной памяти и оптимизация retrieval.
5. Проверить качество через `search` и тестовые запросы.
6. При необходимости — доработать tasks/modules и прогнать тесты.

Именно такая итерация (ingest → structure → memory → retrieval → evaluate) обычно даёт предсказуемое улучшение качества ответов.


## Community & Support

### Contributing
We welcome contributions from the community! Your input helps make Cognee better for everyone. See [`CONTRIBUTING.md`](CONTRIBUTING.md) to get started.

### Code of Conduct

We're committed to fostering an inclusive and respectful community. Read our [Code of Conduct](https://github.com/topoteretes/cognee/blob/main/CODE_OF_CONDUCT.md) for guidelines.

## Research & Citation

We recently published a research paper on optimizing knowledge graphs for LLM reasoning:

```bibtex
@misc{markovic2025optimizinginterfaceknowledgegraphs,
      title={Optimizing the Interface Between Knowledge Graphs and LLMs for Complex Reasoning},
      author={Vasilije Markovic and Lazar Obradovic and Laszlo Hajdu and Jovan Pavlovic},
      year={2025},
      eprint={2505.24478},
      archivePrefix={arXiv},
      primaryClass={cs.AI},
      url={https://arxiv.org/abs/2505.24478},
}
```
