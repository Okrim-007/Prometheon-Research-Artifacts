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
            if field not in record or record[field].strip() == '':
                errors.append(f"Missing or empty field '{field}'")

        # Validate date format YYYY-MM-DD
        date_str = record.get('date', '')
        try:
            datetime.strptime(date_str, '%Y-%m-%d')
        except ValueError:
            errors.append(f"Invalid date format '{date_str}', expected YYYY-MM-DD")

        # Validate amount is a float
        amount_str = record.get('amount', '')
        try:
            float(amount_str)
        except ValueError:
            errors.append(f"Invalid amount '{amount_str}', expected a number")

        # Validate currency is 3 uppercase letters
        currency = record.get('currency', '')
        if len(currency) != 3 or not currency.isalpha() or not currency.isupper():
            errors.append(f"Invalid currency '{currency}', expected 3 uppercase letters")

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
            for line_num, record in enumerate(reader, start=2):  # header is line 1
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
        lines.append('Compliance Report')
        lines.append('================')
        lines.append(f'Total records processed: {len(self.audit_trail)}')
        lines.append(f'Total valid records: {sum(1 for a in self.audit_trail if a["valid"])}')
        lines.append(f'Total invalid records: {len(self.validation_errors)}')
        lines.append('')

        lines.append('Audit Trail:')
        for entry in self.audit_trail:
            lines.append(f"Line {entry['line']}: Transaction ID {entry['transaction_id']} - "
                         f"Processed at {entry['processed_at']} - Valid: {entry['valid']}")
        lines.append('')

        if self.validation_errors:
            lines.append('Validation Errors:')
            for err in self.validation_errors:
                lines.append(f"Line {err['line']}: Transaction ID {err['transaction_id']} - Errors:")
                for e in err['errors']:
                    lines.append(f"  - {e}")
        else:
            lines.append('No validation errors found.')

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
