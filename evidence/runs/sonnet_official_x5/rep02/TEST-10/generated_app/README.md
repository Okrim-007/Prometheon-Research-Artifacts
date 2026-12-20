# Document Indexing and Query System

A local document indexing and semantic search system using sentence transformers.

## Installation

```bash
pip install -r requirements.txt
```

## Usage

### Index a folder

```bash
python -m src.main index <folder_path>
```

### Query indexed documents

```bash
python -m src.main query "your question here"
```

## Features

- Indexes text files (.txt, .md, .py, .js, etc.)
- Uses sentence-transformers for semantic embeddings
- SQLite database for local storage
- Configurable chunk size and overlap
- Cosine similarity search

## Configuration

Edit `src/config.py` to customize:
- Database path
- Chunk size and overlap
- Number of results returned
- Embedding model name
