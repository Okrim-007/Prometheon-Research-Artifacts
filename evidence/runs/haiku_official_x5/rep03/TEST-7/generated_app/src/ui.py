from src.workflow import fetch_and_display_flow, manage_api_sources_flow

def display_message(msg):
    print(msg)

def prompt_user(prompt_text):
    return input(prompt_text).strip()

def main_menu():
    print("\n=== API Fetch Manager ===")
    print("1. Fetch and display API data")
    print("2. Manage API sources")
    print("3. Exit")
    return prompt_user("Select option (1-3): ")

def manage_sources_menu():
    print("\n=== Manage API Sources ===")
    print("1. Add source")
    print("2. List sources")
    print("3. Update source")
    print("4. Delete source")
    print("5. Back to main menu")
    return prompt_user("Select option (1-5): ")

def run_interactive_session(db):
    while True:
        choice = main_menu()
        
        if choice == '1':
            sources, _ = manage_api_sources_flow(db, 'list')
            if not sources:
                display_message("No API sources configured.")
                continue
            
            print("\nAvailable sources:")
            for src in sources:
                print(f"  {src.id}. {src.name} ({src.url})")
            
            source_id_str = prompt_user("Enter source ID: ")
            try:
                source_id = int(source_id_str)
                rendered, error = fetch_and_display_flow(db, source_id)
                if rendered:
                    print("\n=== Response ===")
                    print(rendered)
                if error:
                    print(f"\nWarning: {error}")
            except ValueError:
                display_message("Invalid source ID.")
        
        elif choice == '2':
            while True:
                sub_choice = manage_sources_menu()
                
                if sub_choice == '1':
                    name = prompt_user("Source name: ")
                    url = prompt_user("Source URL: ")
                    method = prompt_user("HTTP method (GET/POST) [GET]: ") or 'GET'
                    source_id, error = manage_api_sources_flow(db, 'add', name=name, url=url, method=method)
                    if error:
                        display_message(f"Error: {error}")
                    else:
                        display_message(f"Source added with ID {source_id}")
                
                elif sub_choice == '2':
                    sources, _ = manage_api_sources_flow(db, 'list')
                    if sources:
                        print("\nConfigured sources:")
                        for src in sources:
                            print(f"  ID {src.id}: {src.name}")
                            print(f"    URL: {src.url}")
                            print(f"    Method: {src.method}")
                    else:
                        display_message("No sources configured.")
                
                elif sub_choice == '3':
                    source_id_str = prompt_user("Source ID to update: ")
                    try:
                        source_id = int(source_id_str)
                        name = prompt_user("New name (leave blank to keep): ") or None
                        url = prompt_user("New URL (leave blank to keep): ") or None
                        success, error = manage_api_sources_flow(db, 'update', source_id=source_id, name=name, url=url)
                        if error:
                            display_message(f"Error: {error}")
                        else:
                            display_message("Source updated.")
                    except ValueError:
                        display_message("Invalid source ID.")
                
                elif sub_choice == '4':
                    source_id_str = prompt_user("Source ID to delete: ")
                    try:
                        source_id = int(source_id_str)
                        success, error = manage_api_sources_flow(db, 'delete', source_id=source_id)
                        if error:
                            display_message(f"Error: {error}")
                        else:
                            display_message("Source deleted.")
                    except ValueError:
                        display_message("Invalid source ID.")
                
                elif sub_choice == '5':
                    break
                else:
                    display_message("Invalid option.")
        
        elif choice == '3':
            display_message("Exiting...")
            break
        else:
            display_message("Invalid option.")
