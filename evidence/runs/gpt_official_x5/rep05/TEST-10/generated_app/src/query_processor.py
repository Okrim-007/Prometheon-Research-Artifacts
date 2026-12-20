from typing import List, Tuple
from embedding_generator import generate_embedding_vector
from index_storage import search_embeddings
from file_scanner import TextFile

# For simplicity, answer generation is a naive concatenation of top relevant file contents

def process_query(db_path: str, query: str, text_files: List[TextFile], top_k: int = 3) -> Tuple[str, List[str]]:
    query_embedding = generate_embedding_vector(query)
    search_results = search_embeddings(db_path, query_embedding, top_k=top_k)
    # Map file_path to content for quick lookup
    file_content_map = {tf.path: tf.content for tf in text_files}
    relevant_contents = []
    sources = []
    for file_path, similarity in search_results:
        content = file_content_map.get(file_path)
        if content:
            relevant_contents.append(content)
            sources.append(file_path)
    # Naive answer: join first 500 chars of each relevant content
    answer_parts = []
    for content in relevant_contents:
        snippet = content[:500].strip()
        if snippet:
            answer_parts.append(snippet)
    answer = '\n---\n'.join(answer_parts) if answer_parts else 'No relevant content found.'
    return answer, sources
