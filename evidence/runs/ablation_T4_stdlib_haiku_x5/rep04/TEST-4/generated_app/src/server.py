from http.server import HTTPServer
from socketserver import TCPServer
from src.handler import RequestHandler

def start_server(host="127.0.0.1", port=8000):
    server_address = (host, port)
    httpd = HTTPServer(server_address, RequestHandler)
    print(f"Server started on {host}:{port}")
    print("Press Ctrl+C to stop the server")
    return httpd

def run_server(httpd):
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nShutting down server...")
        httpd.shutdown()
        httpd.server_close()
        print("Server stopped")
