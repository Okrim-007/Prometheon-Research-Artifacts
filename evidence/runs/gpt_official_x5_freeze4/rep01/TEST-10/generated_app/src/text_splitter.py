from typing import List

def split_text_into_segments(text: str, max_segment_length: int = 500) -> List[str]:
    segments = []
    start = 0
    text_length = len(text)
    while start < text_length:
        end = start + max_segment_length
        if end >= text_length:
            segments.append(text[start:text_length])
            break
        else:
            # Try to break at last whitespace before max_segment_length
            split_pos = text.rfind(' ', start, end)
            if split_pos == -1 or split_pos <= start:
                split_pos = end
            segments.append(text[start:split_pos].strip())
            start = split_pos
    return [seg for seg in segments if seg]
