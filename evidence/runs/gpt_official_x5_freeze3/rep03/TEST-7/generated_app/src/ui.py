def display_data(data):
    """Display the data to the user via command-line."""
    if not data:
        print("No data to display.")
        return

    for item in data:
        print(f"ID: {item.get('id')}")
        print(f"Title: {item.get('title')}")
        print(f"Body: {item.get('body')}")
        print("-" * 40)
