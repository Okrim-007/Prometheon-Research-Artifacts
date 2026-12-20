import sys
from src.processor import process_csv_file

def main() -> None:
    if len(sys.argv) != 3:
        print('Usage: python -m src.cli <input_csv_path> <output_report_path>')
        sys.exit(1)

    input_csv_path = sys.argv[1]
    output_report_path = sys.argv[2]

    process_csv_file(input_csv_path, output_report_path)
    print(f'Compliance report generated at: {output_report_path}')
