# RAG Learn

A small Python project for experimenting with retrieval-augmented generation (RAG). It ingests a Markdown knowledge base, splits documents into chunks, embeds them with a local Sentence Transformers model, stores the vectors in Chroma, and provides a LangChain chat model configuration for answering questions from retrieved context.

## Project layout

```text
.
|-- knowledge-base/       # Markdown source documents
|   |-- company/
|   |-- contracts/
|   |-- employees/
|   `-- products/
|-- src/rag_learn/
|   |-- document_parser.py
|   |-- document_load.py
|   |-- document_embed_store.py
|   |-- chat_llm.py
|   `-- prompt/system_prompt.py
|-- .env.example
|-- pyproject.toml
`-- requirements.txt
```

## Requirements

- Python 3.14 or newer, as specified in `pyproject.toml`
- [uv](https://docs.astral.sh/uv/) (recommended) or another Python package installer
- Ollama running locally, with a chat model available, for the chat example

The first embedding run downloads `sentence-transformers/all-MiniLM-L6-v2` and its model dependencies. Keep Ollama and the embedding model available locally if you want to run without a hosted service.

## Setup

Clone the repository and install the project dependencies:

```bash
uv sync
```

Copy `.env.example` to `.env`, then set the model and endpoint values for your Ollama setup. For Ollama's OpenAI-compatible local endpoint, a typical configuration is:

```dotenv
DB_NAME=knowledge_rag
BASE_DIR=knowledge-base
OLLAMA_API_KEY=ollama
OLLAMA_BASE_URL=http://localhost:11434/v1
OLLAMA_MODEL=llama3.2:latest
```

Pull the configured model if you have not already:

```bash
ollama pull llama3.2:latest
```

`OLLAMA_API_KEY` is accepted by the OpenAI-compatible client; for a local Ollama server, its value is typically not used for authentication.

## How it works

1. `document_parser.py` finds the immediate subdirectories under `BASE_DIR` and uses each directory name as the document type.
2. `document_load.py` loads Markdown files recursively and adds source, file name, folder, and document type metadata.
3. `document_embed_store.py` splits loaded text into 1,000-character chunks with 200-character overlap, embeds the chunks, and stores them in the Chroma directory named by `DB_NAME`.
4. `chat_llm.py` configures retrieval and a chat model. `prompt/system_prompt.py` instructs the model to answer only from retrieved context and cite source file names.

The included knowledge base contains sample company, employee, product, and contract documents.

## Current status

This repository is an in-progress learning project. The installed `rag-learn` command currently runs a placeholder that prints `Hello from rag-learn!`; it does not start a chat interface. The chat code currently contains a hard-coded example question and the modules use imports that may need adjustment when run as an installed `src`-layout package. Treat the code as a prototype rather than a finished application.

The vector database is created on the first ingestion and reused on later runs. If you change the Markdown source documents and want to rebuild the index, remove the local Chroma directory (by default `knowledge_rag`) and run the ingestion path again. The database directory is generated data and is excluded from version control.

## Configuration reference

| Variable | Purpose | Default in code |
| --- | --- | --- |
| `BASE_DIR` | Directory containing category subdirectories of Markdown files | `knowledge-base` |
| `DB_NAME` | Chroma persistence directory | `chroma_db` in the embedding module; `.env.example` sets `knowledge_rag` |
| `OLLAMA_BASE_URL` | OpenAI-compatible chat API base URL | `http://localhost:11434/v1` |
| `OLLAMA_API_KEY` | API key passed to the chat client | None |
| `OLLAMA_MODEL` | Chat model name | `llama3.2:latest` |

`model` and `embedding_model` are also present in `.env.example`, but are not currently read by the code. The embedding model is currently set directly in `document_embed_store.py` to `sentence-transformers/all-MiniLM-L6-v2`.

## Dependencies

The main libraries are LangChain, Chroma, Sentence Transformers, OpenAI's Python client, and python-dotenv. Dependency declarations are in `pyproject.toml` and `requirements.txt`.
