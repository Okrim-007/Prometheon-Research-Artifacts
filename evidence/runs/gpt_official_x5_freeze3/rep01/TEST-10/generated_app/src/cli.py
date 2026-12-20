import argparse
import sys
from src.query_processor import process_query


def main() -> None:
    parser = argparse.ArgumentParser(description='Query indexed text data.')
    parser.add_argument('query', nargs='*', help='Query string to search')
    args = parser.parse_args()

    if not args.query:
        print('Please provide a query string.', file=sys.stderr)
        sys.exit(1)

    query_text = ' '.join(args.query)
    answer = process_query(query_text)
    print('Answer:')
    print(answer)


if __name__ == '__main__':
    main()
