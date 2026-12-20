import argparse
import sys
import json
from src.processor import process_transactions
from src.entities import ComplianceReport


def main():
    parser = argparse.ArgumentParser(description='Process transactions CSV and generate compliance report.')
    parser.add_argument('csv_file', help='Path to the transactions CSV file')
    parser.add_argument('--audit-db', help='Path to SQLite DB file for audit trail persistence (optional)', default=None)
    parser.add_argument('--output', help='Path to output JSON report file (default: compliance_report.json)', default='compliance_report.json')

    args = parser.parse_args()

    try:
        report: ComplianceReport = process_transactions(args.csv_file, args.audit_db)
    except Exception as e:
        print(f"Error processing transactions: {e}", file=sys.stderr)
        sys.exit(1)

    # Serialize report to JSON
    def serialize_report(report: ComplianceReport) -> dict:
        return {
            'processed_count': report.processed_count,
            'valid_count': report.valid_count,
            'invalid_count': report.invalid_count,
            'validation_errors': report.validation_errors,
            'audit_trail': [
                {
                    'event_id': e.event_id,
                    'transaction_id': e.transaction_id,
                    'event_type': e.event_type,
                    'event_timestamp': e.event_timestamp,
                    'details': e.details
                } for e in report.audit_trail
            ]
        }

    with open(args.output, 'w', encoding='utf-8') as f:
        json.dump(serialize_report(report), f, indent=2)

    print(f"Compliance report generated and saved to {args.output}")

if __name__ == '__main__':
    main()
