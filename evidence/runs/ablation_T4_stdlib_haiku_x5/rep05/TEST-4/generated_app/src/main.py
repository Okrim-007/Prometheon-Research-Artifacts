from src.server import run_server

def main():
    print("[MAIN] Prometheon HTTP Server Starting")
    run_server(host="localhost", port=8000)

if __name__ == "__main__":
    main()
