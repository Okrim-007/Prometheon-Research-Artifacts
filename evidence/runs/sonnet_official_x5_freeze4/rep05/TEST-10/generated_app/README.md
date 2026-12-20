# RAG Document Indexer and Query System

## Installation

```bash
pip install -r requirements.txt
```

## Usage

### Index a folder
```bash
python -m src.main index <folder_path>
```

### Query the indexed documents
```bash
python -m src.main query "your question here"
```

## Features

- Indexes text files (.txt, .md, .py, .json, .csv)
- Chunks documents with configurable size and overlap
- Generates embeddings using sentence-transformers
- Stores embeddings in SQLite database
- Performs semantic similarity search
- Returns top-k most relevant chunks

## Configuration

Edit `src/config.py` to adjust:
- Database path
- Chunk size and overlap
- Number of results returned
- Embedding model name
