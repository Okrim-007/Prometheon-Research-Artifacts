from src.server import start_server, run_server

def main():
    httpd = start_server("127.0.0.1", 8000)
    run_server(httpd)

if __name__ == "__main__":
    main()
