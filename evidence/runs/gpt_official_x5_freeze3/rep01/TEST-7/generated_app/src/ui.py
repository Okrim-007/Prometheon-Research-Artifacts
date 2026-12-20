from typing import List
from src.data_model import APIData


def display_data(data_list: List[APIData]) -> None:
    """Display the list of APIData items in a simple command-line interface."""
    if not data_list:
        print("No data to display.")
        return

    print(f"Displaying {len(data_list)} data entries:")
    for data in data_list:
        print(f"ID: {data.id}")
        print(f"Timestamp: {data.timestamp.isoformat()}")
        print(f"Content: {data.content}")
        print("-" * 40)
