def display_data(data_list):
    """Display a list of APIData objects in a simple CLI format."""
    if not data_list:
        print("No data available to display.")
        return
    print(f"Displaying {len(data_list)} data entries:")
    for data in data_list:
        print(f"ID: {data.id}")
        print(f"Timestamp: {data.timestamp}")
        print(f"Content: {data.content}")
        print("-" * 40)
