import sys
from src.indexer import run_indexing_flow
from src.query_processor import run_query_answering_flow


def main() -> None:
    print("Welcome to the Local Text Embedding Search CLI.")
    while True:
        print("\nChoose an option:")
        print("1. Index a folder of text files")
        print("2. Query the index")
        print("3. Exit")
        choice = input("Enter choice (1/2/3): ").strip()
        if choice == '1':
            folder = input("Enter folder path to index: ").strip()
            try:
                run_indexing_flow(folder)
                print("Indexing completed.")
            except Exception as e:
                print(f"Error during indexing: {e}")
        elif choice == '2':
            query = input("Enter your query: ").strip()
            try:
                answer, sources = run_query_answering_flow(query)
                print("\nAnswer:")
                print(answer)
                if sources:
                    print("\nSources:")
                    for src in sources:
                        print(f"- {src}")
            except Exception as e:
                print(f"Error during query processing: {e}")
        elif choice == '3':
            print("Exiting.")
            break
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")


if __name__ == "__main__":
    main()
