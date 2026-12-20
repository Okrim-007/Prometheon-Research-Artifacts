from src.models import APIData


def display_data(data: APIData) -> None:
    print(f"ID: {data.id}")
    print(f"Timestamp: {data.timestamp.isoformat()}")
    print(f"Content:\n{data.content}")
