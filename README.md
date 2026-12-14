# TOGO Context & RAG Chatbot

**TOGO Context & RAG Chatbot** is a conversational AI application built with **Python**, **Streamlit**, the official **Groq Python SDK**, **tiktoken**, **sentence-transformers**, **FAISS**, and **SQLite**. It combines **token-budgeted Context Window Management**, **persistent multi-session & cross-chat memory**, **local Retrieval-Augmented Generation (RAG)** for PDF/TXT/DOCX documents, and optional **live web search** via Tavily in a custom-themed Streamlit dashboard.

---

## Key Features

1. **Context Window Management (`context_manager.py`):**
   - Enforces a configurable token budget: `available_input_budget = model_context_limit - reserved_output_tokens - safety_margin`.
   - Automatically trims the oldest complete user/assistant turns while preserving the system prompt and latest user message.
   - Displays live token usage, remaining budget, and trimming notices in the sidebar **Context monitoring dashboard**.
2. **Retrieval-Augmented Generation (`rag_engine.py`, `vector_store.py`):**
   - Extracts text from `.pdf` (`pypdf`), `.txt`, and `.docx` (`python-docx`) files.
   - Splits documents into overlapping chunks with source/page metadata, computes local embeddings via `sentence-transformers` (`all-MiniLM-L6-v2`), and indexes them in `faiss-cpu`.
   - Grounds responses with retrieved source citations and similarity scores.
3. **Persistent Chats & Global Memory (`conversation_store.py`, `conversation_memory.py`):**
   - Persists isolated conversations in SQLite (`chat_history.db`), supports switching/renaming/deleting chats, summarizing older trimmed turns, and recalling cross-chat user facts.
   - Supports exporting active chats as `.txt` or `.json`.
4. **Optional Live Web Search (`web_search.py`):**
   - Detects current-event queries and augments responses with live web search results when `TAVILY_API_KEY` is configured.
5. **Custom TOGO UI Theme (`ui_theme.py`, `.streamlit/config.toml`):**
   - Styled with the custom **TOGO** palette (**`#D90000`** Crimson Red, **`#FFEA93`** Warm Gold, **`#8DB355`** Olive Green on `#FFFDF5` warm canvas) and responsive desktop/tablet/mobile layouts.

---

## Technology Stack

- **Python** 3.10+
- **Streamlit** (`streamlit>=1.40.0`)
- **Groq Python SDK** (`groq>=0.11.0`)
- **python-dotenv** (`python-dotenv>=1.0.1`)
- **tiktoken** (`tiktoken>=0.8.0`)
- **sentence-transformers** (`sentence-transformers>=3.0.0`)
- **faiss-cpu** (`faiss-cpu>=1.8.0`)
- **pypdf** & **python-docx**
- **tavily-python** (optional live web search)
- **pytest** (automated test suite)

---

## Folder Structure

```text
CW-RAG-main/
├── .streamlit/
│   └── config.toml           # Streamlit theme & typography configuration
├── app.py                    # Main Streamlit application & UI
├── ui_theme.py               # Custom TOGO CSS stylesheet
├── config.py                 # Env loading, validation, model context registry
├── context_manager.py        # Token estimation & chronological turn trimming
├── conversation_store.py     # SQLite conversation & message persistence
├── conversation_memory.py    # Summarization & global cross-chat memory
├── document_loader.py        # PDF / TXT / DOCX text extraction
├── text_chunker.py           # Overlapping text chunker with provenance
├── embedding_manager.py      # Local sentence-transformers embeddings
├── vector_store.py           # Session-local FAISS IndexFlatIP store
├── rag_engine.py             # Grounded RAG + budgeted request builder
├── groq_client.py            # Groq API client & model verification
├── web_search.py             # Optional Tavily live web search helper
├── requirements.txt          # Python dependencies
├── .env.example              # Environment variable template
├── .env                      # Local API keys (git-ignored)
└── tests/
    ├── conftest.py
    ├── test_config.py
    ├── test_context_manager.py
    ├── test_conversation_memory.py
    ├── test_global_memory.py
    ├── test_rag.py
    └── test_ui_theme.py
```

---

## Windows Installation & Execution

1. **Navigate into the project directory:**

```powershell
cd C:\Users\Thrisanth\Downloads\CW-RAG-main\CW-RAG-main
```

2. **(Optional) Create and activate a virtual environment, then install dependencies:**

```powershell
python -m venv .venv
.venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

3. **Configure your API key in `.env`:**

Copy `.env.example` to `.env` (or edit the existing `.env` file) and set your key from the [Groq Console](https://console.groq.com/keys):

```env
GROQ_API_KEY=your_real_groq_api_key
GROQ_MODEL=llama-3.3-70b-versatile
TAVILY_API_KEY=
```

- `GROQ_API_KEY` is required to send chat messages. If left unset or as a placeholder, TOGO displays a setup banner with the chat input disabled.
- `TAVILY_API_KEY` is optional and only needed for live web search queries.

4. **Run the TOGO application:**

```powershell
streamlit run app.py
```

Open **`http://localhost:8501`** in your browser. *(Do not run `python app.py` directly—always use `streamlit run app.py` from inside the `CW-RAG-main` directory so `.streamlit/config.toml` and `.env` are loaded.)*

5. **Run the automated test suite:**

```powershell
pytest -s tests -v
```

---

## Security & Privacy Notes

- **Secret Protection:** `GROQ_API_KEY` is loaded from `.env` / environment variables, never displayed in the UI, and scrubbed from error messages.
- **Git Hygiene:** `.env`, `.venv/`, caches, `uploads/*`, and `vector_db/*` are excluded via `.gitignore`.
- **Local Document Indexing:** Document extraction, chunking, embeddings, and FAISS vector search run locally on your machine; only top-k retrieved chunks needed for a query are sent to the Groq API.
