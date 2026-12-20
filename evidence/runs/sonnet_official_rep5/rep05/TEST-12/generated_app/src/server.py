from http.server import HTTPServer
from src.api import AuthAPI
from src.config import SERVER_PORT

def run_server():
    server_address = ('', SERVER_PORT)
    httpd = HTTPServer(server_address, AuthAPI)
    print(f"Server running on port {SERVER_PORT}...")
    httpd.serve_forever()
