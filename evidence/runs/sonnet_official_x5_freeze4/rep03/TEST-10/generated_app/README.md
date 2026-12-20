# RAG Application

A local Retrieval-Augmented Generation (RAG) system for indexing and querying text documents.

## Installation

1. Install Python 3.11 or higher
2. Install dependencies:

```bash
pip install -r requirements.txt
```

## Usage

### Index documents

```bash
python -m src.main index <folder_path>
```

Example:
```bash
python -m src.main index ./documents
```

### Query documents

```bash
python -m src.main query "<your question>"
```

Example:
```bash
python -m src.main query "What is machine learning?"
```

## Features

- Local document indexing with semantic search
- Supports multiple text file formats (.txt, .md, .py, .js, etc.)
- Uses sentence-transformers for embeddings
- SQLite database for storage
- Configurable chunk size and overlap
- Returns top-k most relevant results with similarity scores

## Configuration

Edit `src/config.py` to adjust:
- Database path
- Embedding model name
- Chunk size and overlap
- Number of results to return
