# Sample RAG App

A RAG application that answers questions about the LLM Zoomcamp course, with request logging, answer-relevance evaluation, and a metrics dashboard.

## Files

| File | Purpose |
|---|---|
| `rag_base.py` | Base RAG pipeline: index search, context and prompt assembly, LLM call |
| `metrics.py` | `RAGWithMetrics` — extends `RAGBase`, logs tokens, response time, and cost for every call |
| `ingest.py` | Loads the course FAQ data and builds the search index (`minsearch`) |
| `assistant.py` | Assembles the assistant: index + LLM client (OpenAI, `gpt-5.4-mini`) |
| `judge.py` | LLM judge — evaluates answer relevance to the question (`RELEVANT` / `PARTLY_RELEVANT` / `NON_RELEVANT`) |
| `evaluation_utils.py` | Helpers for structured output with retries |
| `db_init.py` | DB schema initialization (Postgres): `conversations` and `feedback` tables |
| `db_save.py` | Persists conversations to the DB |
| `db_feedback.py` | Persists feedback — from the judge and from the user |
| `db_query.py` | DB queries powering the dashboard (stats, conversation history) |
| `app.py` | Streamlit chat application |
| `dashboard.py` | Streamlit metrics dashboard |

## Requirements

- Python (dependencies managed via `uv`)
- Docker (for Postgres)
- `OPENAI_API_KEY` environment variable

## Setup

1. Copy `.env.app.example` to `.env.app` and fill in the Postgres connection settings:

   ```
   POSTGRES_HOST=localhost
   POSTGRES_DB=course_assistant
   POSTGRES_USER=user
   POSTGRES_PASSWORD=password
   ```

2. Start the network and Postgres container:

   ```
   make postgres
   ```

3. Initialize the DB schema:

   ```
   uv run python db_init.py
   ```

## Running

Chat in the console:

```
make run
```

Chat in the browser (Streamlit):

```
make chat
```

Metrics dashboard:

```
uv run streamlit run dashboard.py --server.port 8502
```

## What gets logged

Every request logs: the question, answer, prompt, model, tokens (prompt/completion/total), response time, and cost. A relevance verdict from the LLM judge is also recorded, along with user feedback (👍/👎) when given. The dashboard aggregates this data: conversation count, average response time, total cost, judge verdict distribution, and user feedback totals.
