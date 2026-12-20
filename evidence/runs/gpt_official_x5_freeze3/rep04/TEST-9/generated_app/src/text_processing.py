import re

def parse_document_content(content: str) -> str:
    """Parse document content, here simply normalize whitespace."""
    return ' '.join(content.split())

def process_text_for_indexing(content: str) -> str:
    """Process text for indexing: lowercase, remove non-alphanumeric, tokenize, and join tokens."""
    content = content.lower()
    tokens = re.findall(r'\b\w+\b', content)
    return ' '.join(tokens)

def search_index(query: str, indexes: dict[int, str]) -> list[str]:
    """Search indexes for relevant content matching the query tokens."""
    query_tokens = set(re.findall(r'\b\w+\b', query.lower()))
    results = []
    for doc_id, index_data in indexes.items():
        index_tokens = set(index_data.split())
        if query_tokens & index_tokens:
            # Return a snippet: first 100 chars of index_data
            snippet = index_data[:100]
            results.append(f'Doc {doc_id}: {snippet}')
    return results
