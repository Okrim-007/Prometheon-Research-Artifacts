from http.server import HTTPServer
from handler import TextDisplayHandler


def main():
    """HTTP server entry point that handles GET and POST requests."""
    host = 'localhost'
    port = 8000
    
    server_address = (host, port)
    httpd = HTTPServer(server_address, TextDisplayHandler)
    
    print(f"Starting server on http://{host}:{port}")
    print("Press Ctrl+C to stop the server")
    
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nShutting down server...")
        httpd.shutdown()
        print("Server stopped.")


if __name__ == '__main__':
    main()
