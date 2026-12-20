import csv
import sys
from datetime import datetime
from typing import List, Dict, Any


class TransactionProcessor:
    def __init__(self):
        self.audit_trail: List[Dict[str, Any]] = []
        self.validation_errors: List[Dict[str, Any]] = []

    def validate_record(self, record: Dict[str, str], line_num: int) -> bool:
        errors = []
        # Required fields
        required_fields = ['transaction_id', 'date', 'amount', 'currency', 'description']
        for field in required_fields:
            if field not in record or not record[field].strip():
                errors.append(f"Missing or empty field: {field}")

        # Validate date format YYYY-MM-DD
        date_str = record.get('date', '')
        try:
            datetime.strptime(date_str, '%Y-%m-%d')
        except ValueError:
            errors.append(f"Invalid date format: {date_str}")

        # Validate amount is a float
        amount_str = record.get('amount', '')
        try:
            float(amount_str)
        except ValueError:
            errors.append(f"Invalid amount: {amount_str}")

        # Validate currency is 3 uppercase letters
        currency = record.get('currency', '')
        if len(currency) != 3 or not currency.isalpha() or not currency.isupper():
            errors.append(f"Invalid currency code: {currency}")

        if errors:
            self.validation_errors.append({
                'line': line_num,
                'transaction_id': record.get('transaction_id', ''),
                'errors': errors
            })
            return False
        return True

    def process_csv(self, filepath: str) -> None:
        with open(filepath, newline='', encoding='utf-8') as csvfile:
            reader = csv.DictReader(csvfile)
            line_num = 1  # header line
            for record in reader:
                line_num += 1
                timestamp = datetime.utcnow().isoformat() + 'Z'
                valid = self.validate_record(record, line_num)
                self.audit_trail.append({
                    'line': line_num,
                    'transaction_id': record.get('transaction_id', ''),
                    'processed_at': timestamp,
                    'valid': valid
                })

    def generate_report(self) -> str:
        lines = []
        lines.append('COMPLIANCE REPORT')
        lines.append(f'Generated at: {datetime.utcnow().isoformat()}Z')
        lines.append('')
        lines.append('AUDIT TRAIL:')
        for entry in self.audit_trail:
            lines.append(f"Line {entry['line']}: Transaction ID {entry['transaction_id']} - Processed at {entry['processed_at']} - Valid: {entry['valid']}")
        lines.append('')
        lines.append('VALIDATION ERRORS:')
        if not self.validation_errors:
            lines.append('No validation errors found.')
        else:
            for err in self.validation_errors:
                lines.append(f"Line {err['line']}: Transaction ID {err['transaction_id']} - Errors:")
                for e in err['errors']:
                    lines.append(f"  - {e}")
        return '\n'.join(lines)


def main():
    if len(sys.argv) != 2:
        print('Usage: python src/main.py <transactions.csv>')
        sys.exit(1)

    filepath = sys.argv[1]
    processor = TransactionProcessor()
    processor.process_csv(filepath)
    report = processor.generate_report()
    print(report)


if __name__ == '__main__':
    main()
