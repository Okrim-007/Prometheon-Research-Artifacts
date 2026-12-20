import csv
from pathlib import Path
from typing import List, Dict


def process_csv_file(file_path: str) -> List[Dict]:
    """Read and parse CSV file, returning list of transaction dictionaries."""
    transactions = []
    
    try:
        path = Path(file_path)
        
        if not path.exists():
            raise FileNotFoundError(f"CSV file not found: {file_path}")
        
        if not path.is_file():
            raise ValueError(f"Path is not a file: {file_path}")
        
        with open(path, 'r', encoding='utf-8', newline='') as csvfile:
            reader = csv.DictReader(csvfile)
            
            if reader.fieldnames is None:
                raise ValueError("CSV file is empty or has no header row")
            
            for row_number, row in enumerate(reader, start=2):  # Start at 2 (header is row 1)
                # Clean up the row data
                transaction = {}
                for key, value in row.items():
                    if key:  # Skip empty column names
                        transaction[key.strip()] = value.strip() if value else ''
                
                transaction['_row_number'] = row_number
                transactions.append(transaction)
    
    except FileNotFoundError as e:
        raise FileNotFoundError(f"Cannot process CSV: {e}")
    except csv.Error as e:
        raise ValueError(f"CSV parsing error: {e}")
    except Exception as e:
        raise RuntimeError(f"Unexpected error processing CSV: {e}")
    
    return transactions
