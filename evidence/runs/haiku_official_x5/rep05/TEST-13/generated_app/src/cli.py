import argparse
import sys
from pathlib import Path
from src.pipeline import run_pipeline
from src.database import init_database, get_connection

def parse_arguments():
    parser = argparse.ArgumentParser(
        description='Prometheon Transaction Processing and Compliance System',
        prog='prometheon'
    )
    parser.add_argument('csv_file', help='Path to CSV file containing transactions')
    parser.add_argument('-o', '--output', help='Output path for compliance report CSV', default=None)
    return parser.parse_args()

def run_cli():
    try:
        args = parse_arguments()
        csv_file = args.csv_file
        output_path = args.output
        
        if not Path(csv_file).exists():
            print(f'Error: CSV file not found: {csv_file}', file=sys.stderr)
            sys.exit(1)
        
        init_database()
        conn = get_connection()
        
        try:
            report_id = run_pipeline(csv_file, conn, output_path)
            print(f'Processing complete. Compliance report ID: {report_id}')
            if output_path:
                print(f'Report exported to: {output_path}')
        finally:
            conn.close()
    except Exception as e:
        print(f'Error: {str(e)}', file=sys.stderr)
        sys.exit(1)

def main():
    run_cli()
