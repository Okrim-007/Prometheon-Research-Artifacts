from typing import Optional
from src.index_manager import query_index


def process_query(query: str) -> Optional[str]:
    """Process the user query by retrieving relevant indexed content and generating an answer.

    For simplicity, returns concatenated matched document contents or None if no matches.
    """
    results = query_index(query)
    if not results:
        return None

    # Concatenate matched contents with filenames
    response_parts = []
    for filename, content in results:
        snippet = content.strip().replace('\n', ' ')
        if len(snippet) > 500:
            snippet = snippet[:497] + '...'
        response_parts.append(f'From {filename}: {snippet}')

    return '\n\n'.join(response_parts)
