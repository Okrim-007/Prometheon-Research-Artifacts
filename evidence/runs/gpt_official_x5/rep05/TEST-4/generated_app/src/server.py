from http.server import HTTPServer
from controller import RequestHandler


def run_server(host: str = 'localhost', port: int = 8000) -> None:
    server_address = (host, port)
    httpd = HTTPServer(server_address, RequestHandler)
    print(f'Serving HTTP on {host} port {port} (http://{host}:{port}/) ...')
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print('\nServer stopped by user.')
    finally:
        httpd.server_close()


if __name__ == '__main__':
    run_server()
