from src.query_processing import process_query

def run_cli():
    print("Welcome to the Document Query CLI.")
    print("Type your question and press Enter. Type 'exit' to quit.")
    while True:
        user_input = input("Question> ").strip()
        if user_input.lower() in ('exit', 'quit'):
            print("Exiting.")
            break
        if not user_input:
            continue
        query = process_query(user_input)
        print(f"Answer: {query.response_text}\n")

if __name__ == "__main__":
    run_cli()
