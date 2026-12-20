# RAG System

A local Retrieval-Augmented Generation system using sentence-transformers for embeddings and SQLite for storage.

## Installation

```bash
pip install -r requirements.txt
```

## Usage

1. Initialize the database:
```bash
python -m src.main init
```

2. Index documents from a folder:
```bash
python -m src.main index /path/to/documents
```

3. Query the indexed documents:
```bash
python -m src.main query "What is the main topic?"
```

## Features

- Local embedding generation using sentence-transformers
- SQLite database for document and embedding storage
- Semantic search using cosine similarity
- Support for multiple text file formats (.txt, .md, .py, .json, .csv, .log)
- Query history tracking
- Configurable chunk size and overlap
