from typing import Sequence, Tuple

def generate_answer(retrieved_chunks: Sequence[Tuple[str, str, float]], query: str) -> Tuple[str, Sequence[str]]:
    # Simple deterministic answer generation: concatenate top chunks and list sources
    if not retrieved_chunks:
        return ("No relevant information found.", [])
    answer_text = "\n\n".join(chunk for chunk, _, _ in retrieved_chunks)
    sources = sorted(set(source for _, source, _ in retrieved_chunks))
    return (answer_text, sources)
