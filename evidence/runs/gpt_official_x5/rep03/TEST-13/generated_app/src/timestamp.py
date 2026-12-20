from datetime import datetime
from src.csv_loader import TransactionRecord
from dataclasses import replace


def add_processing_timestamp(transaction: TransactionRecord) -> TransactionRecord:
    timestamp = datetime.utcnow().isoformat() + 'Z'
    # Return a new TransactionRecord with an added attribute processing_timestamp
    # Since TransactionRecord is frozen and has no processing_timestamp field,
    # we create a new dataclass dynamically with the extra field.
    # But to keep it simple, we add a new attribute dynamically (not recommended in frozen),
    # so instead we return a tuple (TransactionRecord, timestamp) or a new dataclass.
    # For simplicity, return a tuple here.
    return replace(transaction), timestamp
