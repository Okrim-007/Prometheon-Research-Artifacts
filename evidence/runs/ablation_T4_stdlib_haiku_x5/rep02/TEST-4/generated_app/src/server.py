from http.server import HTTPServer
from socketserver import TCPServer
from src.handler import CustomHTTPRequestHandler

def start_server(host='localhost', port=8000):
    server_address = (host, port)
    httpd = HTTPServer(server_address, CustomHTTPRequestHandler)
    print(f"Server started on http://{host}:{port}")
    print("Press Ctrl+C to stop the server")
    return httpd
