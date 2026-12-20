import csv
import sys
from datetime import datetime
from typing import List, Dict, Any


class TransactionProcessor:
    def __init__(self, csv_path: str):
        self.csv_path = csv_path
        self.records: List[Dict[str, Any]] = []
        self.audit_trail: List[str] = []
        self.validation_errors: List[str] = []

    def _log_audit(self, message: str) -> None:
        timestamp = datetime.utcnow().isoformat() + 'Z'
        self.audit_trail.append(f"[{timestamp}] {message}")

    def _validate_record(self, record: Dict[str, str], line_num: int) -> bool:
        valid = True
        # Required fields
        required_fields = ['TransactionID', 'Date', 'Amount', 'Currency', 'Description']
        for field in required_fields:
            if field not in record or record[field].strip() == '':
                self.validation_errors.append(
                    f"Line {line_num}: Missing required field '{field}'."
                )
                valid = False

        # Validate Date format YYYY-MM-DD
        date_str = record.get('Date', '')
        try:
            datetime.strptime(date_str, '%Y-%m-%d')
        except ValueError:
            self.validation_errors.append(
                f"Line {line_num}: Invalid date format '{date_str}', expected YYYY-MM-DD."
            )
            valid = False

        # Validate Amount is a float
        amount_str = record.get('Amount', '')
        try:
            float(amount_str)
        except ValueError:
            self.validation_errors.append(
                f"Line {line_num}: Invalid amount '{amount_str}', must be a number."
            )
            valid = False

        # Validate Currency is 3 uppercase letters
        currency = record.get('Currency', '')
        if len(currency) != 3 or not currency.isalpha() or not currency.isupper():
            self.validation_errors.append(
                f"Line {line_num}: Invalid currency '{currency}', must be 3 uppercase letters."
            )
            valid = False

        return valid

    def process(self) -> None:
        self._log_audit(f"Starting processing file '{self.csv_path}'.")
        try:
            with open(self.csv_path, newline='', encoding='utf-8') as csvfile:
                reader = csv.DictReader(csvfile)
                line_num = 1  # header line
                for record in reader:
                    line_num += 1
                    self._log_audit(f"Processing line {line_num}: TransactionID={record.get('TransactionID', '')}")
                    valid = self._validate_record(record, line_num)
                    processed_timestamp = datetime.utcnow().isoformat() + 'Z'
                    record['ProcessedTimestamp'] = processed_timestamp
                    record['Valid'] = valid
                    self.records.append(record)
                    self._log_audit(f"Finished processing line {line_num} with valid={valid}.")
            self._log_audit(f"Finished processing file '{self.csv_path}'. Total records: {len(self.records)}.")
        except FileNotFoundError:
            self._log_audit(f"File not found: '{self.csv_path}'.")
            print(f"Error: File not found: {self.csv_path}")
            sys.exit(1)
        except Exception as e:
            self._log_audit(f"Unexpected error: {e}")
            print(f"Unexpected error: {e}")
            sys.exit(1)

    def generate_report(self) -> str:
        lines = []
        lines.append("COMPLIANCE REPORT")
        lines.append(f"Generated at: {datetime.utcnow().isoformat()}Z")
        lines.append("")

        lines.append("AUDIT TRAIL:")
        if self.audit_trail:
            lines.extend(self.audit_trail)
        else:
            lines.append("No audit trail entries.")
        lines.append("")

        lines.append("VALIDATION ERRORS:")
        if self.validation_errors:
            lines.extend(self.validation_errors)
        else:
            lines.append("No validation errors found.")
        lines.append("")

        lines.append("PROCESSED RECORDS:")
        header = ["TransactionID", "Date", "Amount", "Currency", "Description", "ProcessedTimestamp", "Valid"]
        lines.append(",".join(header))
        for rec in self.records:
            row = [
                rec.get('TransactionID', ''),
                rec.get('Date', ''),
                rec.get('Amount', ''),
                rec.get('Currency', ''),
                rec.get('Description', '').replace(',', ' '),
                rec.get('ProcessedTimestamp', ''),
                str(rec.get('Valid', False))
            ]
            lines.append(",".join(row))

        return "\n".join(lines)


def main():
    if len(sys.argv) != 2:
        print(f"Usage: {sys.argv[0]} <transactions.csv>")
        sys.exit(1)

    csv_path = sys.argv[1]
    processor = TransactionProcessor(csv_path)
    processor.process()
    report = processor.generate_report()
    print(report)


if __name__ == '__main__':
    main()
