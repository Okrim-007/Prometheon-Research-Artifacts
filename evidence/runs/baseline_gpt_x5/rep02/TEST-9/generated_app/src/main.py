import os
import sys
import sqlite3
import argparse
import re

DB_PATH = "documents.db"

CREATE_TABLE_SQL = """
CREATE TABLE IF NOT EXISTS documents (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    filename TEXT UNIQUE,
    content TEXT
);
"""

class DocumentQA:
    def __init__(self, db_path=DB_PATH):
        self.conn = sqlite3.connect(db_path)
        self._init_db()

    def _init_db(self):
        c = self.conn.cursor()
        c.execute(CREATE_TABLE_SQL)
        self.conn.commit()

    def add_document(self, filepath):
        if not os.path.isfile(filepath):
            print(f"File not found: {filepath}")
            return
        with open(filepath, "r", encoding="utf-8") as f:
            content = f.read()
        c = self.conn.cursor()
        try:
            c.execute("INSERT OR REPLACE INTO documents (filename, content) VALUES (?, ?)" , (os.path.basename(filepath), content))
            self.conn.commit()
            print(f"Added document: {filepath}")
        except sqlite3.Error as e:
            print(f"DB error: {e}")

    def list_documents(self):
        c = self.conn.cursor()
        c.execute("SELECT filename FROM documents ORDER BY filename")
        rows = c.fetchall()
        return [r[0] for r in rows]

    def query(self, question):
        # Simple keyword search: split question into words, find docs containing all words (case insensitive)
        words = re.findall(r"\w+", question.lower())
        if not words:
            return "Please ask a non-empty question."
        c = self.conn.cursor()
        # Build SQL to find documents containing all words
        # We use LIKE for each word
        sql = "SELECT filename, content FROM documents"
        c.execute(sql)
        candidates = []
        for filename, content in c.fetchall():
            content_lower = content.lower()
            if all(word in content_lower for word in words):
                candidates.append((filename, content))

        if not candidates:
            return "No documents found containing all keywords."

        # For simplicity, return the first matching document's snippet
        filename, content = candidates[0]

        # Extract a snippet around the first occurrence of the first keyword
        first_word = words[0]
        idx = content.lower().find(first_word)
        if idx == -1:
            snippet = content[:200] + ("..." if len(content) > 200 else "")
        else:
            start = max(0, idx - 50)
            end = min(len(content), idx + 150)
            snippet = content[start:end]
            if start > 0:
                snippet = "..." + snippet
            if end < len(content):
                snippet = snippet + "..."

        answer = f"Found in document: {filename}\nSnippet:\n{snippet}"
        return answer

    def close(self):
        self.conn.close()


def main():
    parser = argparse.ArgumentParser(description="Local Document Question Answering")
    parser.add_argument("--add", metavar="FILE", help="Add a text document to the local database")
    parser.add_argument("--list", action="store_true", help="List all documents in the database")
    parser.add_argument("--ask", metavar="QUESTION", help="Ask a question based on the documents")

    args = parser.parse_args()

    qa = DocumentQA()

    if args.add:
        qa.add_document(args.add)
    elif args.list:
        docs = qa.list_documents()
        if docs:
            print("Documents in database:")
            for d in docs:
                print(f"- {d}")
        else:
            print("No documents in database.")
    elif args.ask:
        answer = qa.query(args.ask)
        print(answer)
    else:
        parser.print_help()

    qa.close()

if __name__ == "__main__":
    main()
