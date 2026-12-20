import argparse
import sys
from pathlib import Path
from src.pipeline import run_pipeline
from src.database import init_database, get_connection, query_compliance_reports

def parse_arguments():
    parser = argparse.ArgumentParser(
        description='Prometheon Compliance Processing System',
        prog='prometheon'
    )
    parser.add_argument('csv_file', help='Path to CSV file containing transactions')
    parser.add_argument('-o', '--output', help='Output path for compliance report CSV', default=None)
    parser.add_argument('--init-db', action='store_true', help='Initialize database')
    parser.add_argument('--show-reports', action='store_true', help='Display all compliance reports')
    return parser.parse_args()

def run_cli():
    args = parse_arguments()
    
    if args.init_db:
        init_database()
        print('Database initialized successfully')
        return
    
    if args.show_reports:
        conn = get_connection()
        reports = query_compliance_reports(conn)
        conn.close()
        if reports:
            print('\nCompliance Reports:')
            for report in reports:
                print(f'  ID: {report[0]}, Generated: {report[1]}, Transactions: {report[2]}, Errors: {report[3]}')
        else:
            print('No compliance reports found')
        return
    
    if not args.csv_file:
        print('Error: csv_file argument is required', file=sys.stderr)
        sys.exit(1)
    
    csv_path = Path(args.csv_file)
    if not csv_path.exists():
        print(f'Error: CSV file not found: {args.csv_file}', file=sys.stderr)
        sys.exit(1)
    
    try:
        init_database()
        report_id = run_pipeline(str(csv_path), args.output)
        print(f'Pipeline completed successfully. Report ID: {report_id}')
        if args.output:
            print(f'Report exported to: {args.output}')
    except Exception as e:
        print(f'Error: {str(e)}', file=sys.stderr)
        sys.exit(1)

def main():
    run_cli()
