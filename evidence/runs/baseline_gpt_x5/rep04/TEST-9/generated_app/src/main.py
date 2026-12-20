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

class DocumentQA:
    def __init__(self, db_path=DB_PATH):
        self.db_path = db_path
        self.conn = sqlite3.connect(self.db_path)
        self._init_db()

    def _init_db(self):
        with self.conn:
            self.conn.execute(CREATE_TABLE_SQL)

    def add_document(self, filepath: str):
        if not os.path.isfile(filepath):
            raise FileNotFoundError(f"File not found: {filepath}")
        with open(filepath, "r", encoding="utf-8") as f:
            content = f.read()
        filename = os.path.basename(filepath)
        with self.conn:
            self.conn.execute(
                "INSERT OR REPLACE INTO documents (filename, content) VALUES (?, ?)",
                (filename, content),
            )

    def list_documents(self):
        cur = self.conn.execute("SELECT filename FROM documents ORDER BY filename")
        return [row[0] for row in cur.fetchall()]

    def search(self, query: str, max_results=5):
        # Simple case-insensitive substring search in content
        # Return list of tuples (filename, snippet)
        query_lower = query.lower()
        cur = self.conn.execute("SELECT filename, content FROM documents")
        results = []
        for filename, content in cur:
            content_lower = content.lower()
            idx = content_lower.find(query_lower)
            if idx != -1:
                # Extract snippet around the match
                start = max(0, idx - 30)
                end = min(len(content), idx + len(query) + 30)
                snippet = content[start:end].replace('\n', ' ').strip()
                # Highlight the query in snippet
                snippet = re.sub(re.escape(query), lambda m: f'[{m.group(0)}]', snippet, flags=re.IGNORECASE)
                results.append((filename, snippet))
                if len(results) >= max_results:
                    break
        return results


def main():
    parser = argparse.ArgumentParser(description="Local Document Question Answering")
    parser.add_argument("--add", metavar="FILE", help="Add a text document to the local database")
    parser.add_argument("--list", action="store_true", help="List all documents in the database")
    parser.add_argument("--query", metavar="QUESTION", help="Ask a question to search in documents")

    args = parser.parse_args()

    qa = DocumentQA()

    if args.add:
        try:
            qa.add_document(args.add)
            print(f"Document '{args.add}' added successfully.")
        except Exception as e:
            print(f"Error adding document: {e}")
        return

    if args.list:
        docs = qa.list_documents()
        if docs:
            print("Documents in database:")
            for d in docs:
                print(f"- {d}")
        else:
            print("No documents found in the database.")
        return

    if args.query:
        results = qa.search(args.query)
        if results:
            print(f"Search results for query: '{args.query}'")
            for filename, snippet in results:
                print(f"[{filename}] ... {snippet} ...")
        else:
            print(f"No results found for query: '{args.query}'")
        return

    parser.print_help()

if __name__ == "__main__":
    main()
