import os
import sys
import sqlite3
import argparse
import re

DB_PATH = "documents.db"

CREATE_TABLE_SQL = """
CREATE TABLE IF NOT EXISTS documents (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    filename TEXT UNIQUE NOT NULL,
    content TEXT NOT NULL
);
"""

INSERT_DOCUMENT_SQL = "INSERT OR REPLACE INTO documents (filename, content) VALUES (?, ?);"
SELECT_ALL_DOCS_SQL = "SELECT content FROM documents;"


def init_db(conn: sqlite3.Connection) -> None:
    conn.execute(CREATE_TABLE_SQL)
    conn.commit()


def add_document(conn: sqlite3.Connection, filepath: str) -> None:
    with open(filepath, "r", encoding="utf-8") as f:
        content = f.read()
    filename = os.path.basename(filepath)
    conn.execute(INSERT_DOCUMENT_SQL, (filename, content))
    conn.commit()


def load_documents(conn: sqlite3.Connection) -> list[str]:
    cursor = conn.execute(SELECT_ALL_DOCS_SQL)
    return [row[0] for row in cursor.fetchall()]


def preprocess_text(text: str) -> list[str]:
    # Simple tokenization: split on non-word characters, lowercase
    tokens = re.findall(r"\b\w+\b", text.lower())
    return tokens


def answer_question(documents: list[str], question: str) -> str:
    # Simple keyword matching: find documents with most keyword overlap
    question_tokens = set(preprocess_text(question))
    if not question_tokens:
        return "Please ask a non-empty question."

    best_doc = None
    best_score = 0

    for doc in documents:
        doc_tokens = set(preprocess_text(doc))
        score = len(question_tokens.intersection(doc_tokens))
        if score > best_score:
            best_score = score
            best_doc = doc

    if best_doc is None or best_score == 0:
        return "No relevant information found in the documents."

    # Return a snippet from the best matching document
    snippet = best_doc[:500].replace('\n', ' ').strip()
    return f"Best matching document snippet:\n{snippet}"


def main() -> None:
    parser = argparse.ArgumentParser(description="Local Document Question Answering")
    parser.add_argument("--add", metavar="FILE", help="Add a text document to the local database")
    parser.add_argument("--question", metavar="QUESTION", help="Ask a question based on the local documents")
    args = parser.parse_args()

    if not args.add and not args.question:
        print("Usage:\n  --add FILE to add a document\n  --question QUESTION to ask a question")
        sys.exit(1)

    conn = sqlite3.connect(DB_PATH)
    init_db(conn)

    if args.add:
        if not os.path.isfile(args.add):
            print(f"File not found: {args.add}")
            sys.exit(1)
        add_document(conn, args.add)
        print(f"Document '{args.add}' added to the database.")

    if args.question:
        documents = load_documents(conn)
        answer = answer_question(documents, args.question)
        print(answer)

    conn.close()


if __name__ == "__main__":
    main()
