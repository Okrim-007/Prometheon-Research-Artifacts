import http.server
import socketserver
import signal
import sys
from src.handler import RequestHandler

class ServerManager:
    def __init__(self, host="localhost", port=8000):
        self.host = host
        self.port = port
        self.server = None
        self.running = False
    
    def create_server(self):
        self.server = socketserver.TCPServer((self.host, self.port), RequestHandler)
        self.server.allow_reuse_address = True
        print(f"[SERVER] Created HTTP server on {self.host}:{self.port}")
        return self.server
    
    def shutdown_handler(self, signum, frame):
        print("\n[SERVER] Shutdown signal received")
        self.running = False
        if self.server:
            self.server.shutdown()
        sys.exit(0)
    
    def run_server(self):
        if not self.server:
            self.create_server()
        
        signal.signal(signal.SIGINT, self.shutdown_handler)
        self.running = True
        print(f"[SERVER] Starting server on {self.host}:{self.port}")
        print("[SERVER] Press Ctrl+C to shutdown")
        
        try:
            self.server.serve_forever()
        except KeyboardInterrupt:
            print("\n[SERVER] Keyboard interrupt received")
        finally:
            self.server.server_close()
            print("[SERVER] Server closed")

def create_server(host="localhost", port=8000):
    manager = ServerManager(host, port)
    return manager.create_server()

def run_server(host="localhost", port=8000):
    manager = ServerManager(host, port)
    manager.run_server()
