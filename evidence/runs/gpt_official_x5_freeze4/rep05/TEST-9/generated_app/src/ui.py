from src.query import Query, QueryProcessor
from typing import List

def run_ui(query_processor: QueryProcessor) -> None:
    print("Welcome to the Document Query CLI. Type 'exit' to quit.")
    while True:
        question = input("Enter your question: ").strip()
        if question.lower() == "exit":
            print("Goodbye!")
            break
        if not question:
            print("Please enter a non-empty question.")
            continue
        query = Query(question=question)
        answer = query_processor.process(query)
        print(answer)
