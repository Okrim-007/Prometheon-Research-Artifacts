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
        with self.conn:
            self.conn.execute(
                "INSERT OR REPLACE INTO documents (filename, content) VALUES (?, ?)",
                (os.path.basename(filepath), content),
            )

    def list_documents(self):
        cur = self.conn.execute("SELECT filename FROM documents ORDER BY filename")
        return [row[0] for row in cur.fetchall()]

    def search(self, query: str, max_results=5):
        # Simple full-text search using LIKE on content
        # Case-insensitive
        pattern = f"%{query}%"
        cur = self.conn.execute(
            "SELECT filename, content FROM documents WHERE content LIKE ? COLLATE NOCASE",
            (pattern,),
        )
        results = []
        for filename, content in cur.fetchall():
            # Extract snippets containing the query
            snippets = self._extract_snippets(content, query)
            results.append((filename, snippets))
            if len(results) >= max_results:
                break
        return results

    def _extract_snippets(self, text: str, query: str, snippet_len=100):
        # Find all occurrences of query in text and return snippets around them
        query_re = re.compile(re.escape(query), re.IGNORECASE)
        snippets = []
        for match in query_re.finditer(text):
            start = max(match.start() - snippet_len // 2, 0)
            end = min(match.end() + snippet_len // 2, len(text))
            snippet = text[start:end].replace('\n', ' ').strip()
            # Highlight query in snippet
            snippet = query_re.sub(lambda m: f"[{m.group(0)}]", snippet)
            snippets.append(snippet)
            if len(snippets) >= 3:
                break
        return snippets


def main():
    parser = argparse.ArgumentParser(description="Local Document Question Answering")
    parser.add_argument("--add", metavar="FILE", help="Add a text document to the local database")
    parser.add_argument("--list", action="store_true", help="List all documents in the database")
    parser.add_argument("--query", metavar="QUESTION", help="Ask a question to search documents")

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
        if not results:
            print("No relevant documents found.")
            return
        print(f"Search results for query: '{args.query}'\n")
        for filename, snippets in results:
            print(f"Document: {filename}")
            for snippet in snippets:
                print(f"  ... {snippet} ...")
            print()
        return

    parser.print_help()

if __name__ == "__main__":
    main()
