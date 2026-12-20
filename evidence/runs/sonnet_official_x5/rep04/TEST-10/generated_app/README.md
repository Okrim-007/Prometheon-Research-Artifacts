# RAG Application

A local Retrieval-Augmented Generation (RAG) system for indexing and querying text documents.

## Installation

```bash
pip install -r requirements.txt
```

## Usage

1. Initialize the database:
```bash
python -m src.main init
```

2. Index a folder of documents:
```bash
python -m src.main index /path/to/documents
```

3. Query the indexed documents:
```bash
python -m src.main query "What is the main topic?"
```

## Features

- Local embedding generation using sentence-transformers
- SQLite database for document storage
- Semantic search using cosine similarity
- Support for multiple text file formats (.txt, .md, .py, .json, .csv, .log)
- Query history tracking
