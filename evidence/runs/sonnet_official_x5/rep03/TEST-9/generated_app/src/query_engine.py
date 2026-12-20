from src.models import DocumentModel, DocumentChunkModel, QueryModel
from src.ranking import rank_chunks
import re


def execute_query(query_text, limit=10):
    # Tokenize query
    query_terms = tokenize(query_text)
    
    if not query_terms:
        return []
    
    # Get all chunks that match any query term
    chunk_model = DocumentChunkModel()
    matching_chunks = chunk_model.search_by_text(query_terms)
    
    if not matching_chunks:
        # Log query with 0 results
        query_model = QueryModel()
        query_model.create(query_text, 0)
        return []
    
    # Get document information for each chunk
    doc_model = DocumentModel()
    doc_cache = {}
    
    enriched_chunks = []
    for chunk in matching_chunks:
        doc_id = chunk['document_id']
        if doc_id not in doc_cache:
            doc_cache[doc_id] = doc_model.get_by_id(doc_id)
        
        if doc_cache[doc_id]:
            enriched_chunks.append({
                'chunk': chunk,
                'document': doc_cache[doc_id]
            })
    
    # Rank chunks
    ranked_results = rank_chunks(enriched_chunks, query_terms)
    
    # Limit results
    ranked_results = ranked_results[:limit]
    
    # Log query
    query_model = QueryModel()
    query_model.create(query_text, len(ranked_results))
    
    # Format results
    results = []
    for item in ranked_results:
        results.append({
            'document_id': item['document']['id'],
            'document_path': item['document']['file_path'],
            'chunk_id': item['chunk']['id'],
            'chunk_text': item['chunk']['chunk_text'],
            'score': item['score']
        })
    
    return results


def tokenize(text):
    # Simple tokenization: lowercase, split on non-alphanumeric
    text = text.lower()
    tokens = re.findall(r'\b\w+\b', text)
    # Remove very short tokens
    tokens = [t for t in tokens if len(t) > 2]
    return tokens
