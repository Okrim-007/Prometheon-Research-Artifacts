from typing import List

def chunk_text(text: str, max_chunk_size: int = 500) -> List[str]:
    """Split text into chunks of at most max_chunk_size characters, trying to split on paragraph boundaries."""
    paragraphs = text.split('\n\n')
    chunks = []
    current_chunk = []
    current_length = 0

    for para in paragraphs:
        para = para.strip()
        if not para:
            continue
        para_len = len(para)
        if para_len > max_chunk_size:
            # Paragraph too long, split it forcibly
            start = 0
            while start < para_len:
                end = min(start + max_chunk_size, para_len)
                chunks.append(para[start:end])
                start = end
            continue

        if current_length + para_len + 2 <= max_chunk_size:
            # +2 for the double newline that will be re-added
            current_chunk.append(para)
            current_length += para_len + 2
        else:
            if current_chunk:
                chunks.append('\n\n'.join(current_chunk))
            current_chunk = [para]
            current_length = para_len

    if current_chunk:
        chunks.append('\n\n'.join(current_chunk))

    return chunks
