from typing import List, Dict, Any
from src.models import DocumentChunkModel, QueryModel
from src.similarity import compute_similarity

def search_documents(query: str, top_k: int = 10) -> List[Dict[str, Any]]:
    """Search documents and return ranked results."""
    QueryModel.create(query)
    
    all_chunks = DocumentChunkModel.get_all()
    
    ranked = rank_chunks(query, all_chunks)
    
    return ranked[:top_k]

def rank_chunks(query: str, chunks: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """Rank chunks by relevance to query."""
    scored_chunks = []
    
    for chunk in chunks:
        score = compute_similarity(query, chunk['content'])
        if score > 0:
            chunk_with_score = chunk.copy()
            chunk_with_score['score'] = score
            scored_chunks.append(chunk_with_score)
    
    scored_chunks.sort(key=lambda x: x['score'], reverse=True)
    
    return scored_chunks

def format_results(results: List[Dict[str, Any]]) -> str:
    """Format search results for display."""
    if not results:
        return "No results found."
    
    output_lines = []
    output_lines.append(f"Found {len(results)} result(s):\n")
    
    for idx, result in enumerate(results, 1):
        output_lines.append(f"Result {idx}:")
        output_lines.append(f"  File: {result['file_path']}")
        output_lines.append(f"  Chunk: {result['chunk_index']}")
        output_lines.append(f"  Score: {result['score']:.3f}")
        
        content_preview = result['content'][:200].replace('\n', ' ')
        if len(result['content']) > 200:
            content_preview += '...'
        output_lines.append(f"  Preview: {content_preview}")
        output_lines.append("")
    
    return '\n'.join(output_lines)
