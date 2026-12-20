import os

class Config:
    DB_PATH = os.path.join(os.getcwd(), "knowledge_base.db")
    CHUNK_SIZE = 500
    CHUNK_OVERLAP = 50
    SUPPORTED_EXTENSIONS = [".txt", ".md", ".py", ".json", ".csv", ".log"]
    MAX_RESULTS = 10
    MIN_KEYWORD_LENGTH = 3
    STOPWORDS = {
        "a", "an", "and", "are", "as", "at", "be", "by", "for", "from",
        "has", "he", "in", "is", "it", "its", "of", "on", "that", "the",
        "to", "was", "will", "with", "the", "this", "but", "they", "have",
        "had", "what", "when", "where", "who", "which", "why", "how"
    }
