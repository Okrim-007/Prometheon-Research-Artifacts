from pathlib import Path


def format_results(results):
    """Format search results for display."""
    if not results:
        return "No results found."
    
    output = []
    output.append(f"\nFound {len(results)} result(s):\n")
    
    for idx, result in enumerate(results, 1):
        chunk = result['chunk']
        score = result['score']
        doc = result['document']
        
        output.append(f"--- Result {idx} (score: {score:.2f}) ---")
        output.append(f"Document: {Path(doc.path).name}")
        output.append(f"Path: {doc.path}")
        output.append(f"Chunk {chunk.chunk_index}:")
        output.append(chunk.content[:300] + "..." if len(chunk.content) > 300 else chunk.content)
        output.append("")
    
    return "\n".join(output)


def display_answer(results):
    """Display answer from search results."""
    print(format_results(results))


def display_stats(stats):
    """Display database statistics."""
    output = []
    output.append("\n=== Database Statistics ===")
    output.append(f"Total documents: {stats['documents']}")
    output.append(f"Total chunks: {stats['chunks']}")
    output.append(f"Average chunks per document: {stats['avg_chunks']:.1f}")
    output.append("")
    print("\n".join(output))


def display_documents(documents):
    """Display list of indexed documents."""
    if not documents:
        print("\nNo documents indexed.\n")
        return
    
    output = []
    output.append(f"\n=== Indexed Documents ({len(documents)}) ===")
    output.append("")
    
    for doc in documents:
        output.append(f"ID: {doc.id}")
        output.append(f"Path: {doc.path}")
        output.append(f"Size: {doc.size} bytes")
        output.append(f"Indexed: {doc.indexed_at}")
        output.append(f"Hash: {doc.hash[:16]}...")
        output.append("")
    
    print("\n".join(output))
