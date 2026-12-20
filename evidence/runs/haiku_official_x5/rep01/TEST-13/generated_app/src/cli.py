import sys
from pathlib import Path
from src.pipeline import run_processing_pipeline

def main():
    if len(sys.argv) < 3:
        print('Usage: python main.py <input_csv_path> <output_report_path>')
        print('Example: python main.py transactions.csv report.txt')
        sys.exit(1)
    
    input_csv_path = sys.argv[1]
    output_report_path = sys.argv[2]
    
    input_path = Path(input_csv_path)
    if not input_path.exists():
        print(f'Error: Input file not found: {input_csv_path}')
        sys.exit(1)
    
    try:
        run_processing_pipeline(input_csv_path, output_report_path)
    except Exception as e:
        print(f'Error during processing: {e}')
        sys.exit(1)
