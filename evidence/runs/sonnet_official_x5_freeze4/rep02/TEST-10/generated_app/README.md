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

- Indexes text files from a folder recursively
- Chunks documents with configurable size and overlap
- Generates embeddings using sentence-transformers
- Stores embeddings in SQLite database
- Performs semantic search using cosine similarity
- Returns top-k most relevant chunks

## Supported File Types

.txt, .md, .py, .js, .java, .c, .cpp, .h, .json, .xml, .html, .css
