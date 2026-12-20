from datetime import datetime
from src.models import Question

class QuestionProcessor:
    def parse(self, text: str) -> Question:
        text = text.strip()
        if not text:
            raise ValueError('Question text cannot be empty')
        # Additional validation can be added here
        return Question(text=text, timestamp=datetime.utcnow())
