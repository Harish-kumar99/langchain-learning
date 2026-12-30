# LangChain & Gemini Learning Examples (`chat-model`)

A progressive collection of small Python scripts demonstrating core **LangChain** concepts—chat models, output parsing, runnables, chaining, document loading, and keyword-based retrieval—using **Google Gemini** (`gemini-3.5-flash-lite`).

## Project Structure

```text
chat-model/
├── 01intro.py             # Basic chat model invocation with system & human messages
├── 02output_parser.py     # Extracting plain text from a model response with StrOutputParser
├── 03runnable.py          # Wrapping a Python function as a RunnableLambda
├── 04chaining.py          # Chaining multiple Runnables using the pipe (|) operator
├── 05document_loader.py   # Loading a local text file with TextLoader
├── 06retriever_pr.py      # Splitting FAQ text into chunks and searching with BM25Retriever
├── FAQ.txt                # Sample English Speaking Course FAQ (10 Q&A entries)
├── .env                   # Environment variables (contains GEMINI_API_KEY)
└── venv/                  # Local Python virtual environment
```

## Prerequisites

- **Python** 3.12+ (this workspace uses Python `3.12.10`)
- A **Google Gemini API key** (needed for `01intro.py` and `02output_parser.py`)

### Key Dependencies

| Package | Version in `venv` | Used In |
| --- | --- | --- |
| `langchain-google-genai` | `4.6.1` | `01intro.py`, `02output_parser.py` |
| `langchain-core` | `1.9.8` | `02output_parser.py`, `03runnable.py`, `04chaining.py`, `06retriever_pr.py` |
| `langchain-community` | `0.4.2` | `05document_loader.py`, `06retriever_pr.py` |
| `python-dotenv` | `1.2.5` | `01intro.py`, `02output_parser.py` |
| `rank-bm25` | `0.2.2` | `06retriever_pr.py` (backend for `BM25Retriever`) |

## Setup

1. **Activate the virtual environment** (or create a new one if running elsewhere):

   ```bash
   source venv/bin/activate
   ```

   If setting up from scratch:

   ```bash
   python3 -m venv venv
   source venv/bin/activate
   pip install langchain-google-genai langchain-core langchain-community python-dotenv rank-bm25
   ```

2. **Configure environment variables**:

   Create or update `.env` in the project root with your Gemini API key:

   ```env
   GEMINI_API_KEY=your_api_key_here
   ```

   > **Note:** Keep `.env` private and do not commit it to version control.

## Running the Examples

Run any script from the project root directory (required so `05document_loader.py` and `06retriever_pr.py` can locate `FAQ.txt`):

```bash
python 01intro.py
```

### Script Guide

| File | Requires API Key | Concept Covered | Summary |
| --- | --- | --- | --- |
| `01intro.py` | Yes | Chat Model Invocation | Initializes `ChatGoogleGenerativeAI` (`gemini-3.5-flash-lite`, `max_output_tokens=200`), sends a `(system, human)` message list, and prints the raw `AIMessage` response. |
| `02output_parser.py` | Yes | Output Parsing | Invokes Gemini with a prompt and passes the response through `StrOutputParser` to return a plain Python `str`, printing both the answer and its type. |
| `03runnable.py` | No | `RunnableLambda` | Wraps a `clean_question` helper function (`.strip().lower()`) as a LangChain `RunnableLambda` and invokes it on sample input. |
| `04chaining.py` | No | Chaining (LCEL) | Composes two `RunnableLambda` steps (`clean_question` and `add_prefix`) into a pipeline with `step1 \| step2` and invokes the chain. |
| `05document_loader.py` | No | Document Loading | Loads `FAQ.txt` using `TextLoader` and prints the first document's metadata. (`page_content` printing is commented out.) |
| `06retriever_pr.py` | No | Chunking & BM25 Retrieval | Loads `FAQ.txt`, splits it on blank lines (`\n\n`) into `Document` chunks, indexes them with `BM25Retriever.from_documents(chunks, k=2)`, queries `"what is fee"`, and prints the top matching chunk. |

### Sample Data (`FAQ.txt`)

Contains 10 Q&A pairs for an **English Speaking Course** covering course duration, daily class hours, total and registration fees, refund policy, beginner suitability, online/offline modes, study materials, certification, and syllabus topics.
