from http.server import HTTPServer
from handler import TextDisplayHandler


def main():
    """HTTP server entry point that handles GET and POST requests."""
    host = 'localhost'
    port = 8000
    
    server_address = (host, port)
    httpd = HTTPServer(server_address, TextDisplayHandler)
    
    print(f"Server running on http://{host}:{port}")
    print("Press Ctrl+C to stop the server")
    
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nServer stopped.")
        httpd.server_close()


if __name__ == '__main__':
    main()
