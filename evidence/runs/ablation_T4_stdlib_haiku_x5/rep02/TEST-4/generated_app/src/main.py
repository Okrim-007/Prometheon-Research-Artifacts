import signal
import sys
from src.server import start_server

def main():
    httpd = start_server('localhost', 8000)
    
    def signal_handler(sig, frame):
        print("\nShutting down server...")
        httpd.shutdown()
        sys.exit(0)
    
    signal.signal(signal.SIGINT, signal_handler)
    
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nServer interrupted")
        httpd.shutdown()
        sys.exit(0)

if __name__ == '__main__':
    main()
