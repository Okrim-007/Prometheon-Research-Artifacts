import http.client
import json
import argparse
import sys
from src.config import SERVER_HOST, SERVER_PORT

def make_request(method: str, path: str, data: dict = None, token: str = None) -> dict:
    conn = http.client.HTTPConnection(SERVER_HOST, SERVER_PORT)
    headers = {'Content-Type': 'application/json'}
    
    if token:
        headers['Authorization'] = f'Bearer {token}'
    
    body = json.dumps(data) if data else None
    
    try:
        conn.request(method, path, body, headers)
        response = conn.getresponse()
        response_data = response.read().decode('utf-8')
        conn.close()
        
        return {
            'status': response.status,
            'data': json.loads(response_data) if response_data else {}
        }
    except Exception as e:
        return {'status': 0, 'data': {'error': str(e)}}

def cmd_register(args):
    result = make_request('POST', '/register', {
        'username': args.username,
        'password': args.password
    })
    print(f"Status: {result['status']}")
    print(json.dumps(result['data'], indent=2))

def cmd_login(args):
    result = make_request('POST', '/login', {
        'username': args.username,
        'password': args.password
    })
    print(f"Status: {result['status']}")
    print(json.dumps(result['data'], indent=2))
    
    if result['status'] == 200 and 'access_token' in result['data']:
        print("\nSave these tokens for subsequent requests:")
        print(f"Access Token: {result['data']['access_token']}")
        print(f"Refresh Token: {result['data']['refresh_token']}")

def cmd_refresh(args):
    result = make_request('POST', '/refresh', {
        'refresh_token': args.refresh_token
    })
    print(f"Status: {result['status']}")
    print(json.dumps(result['data'], indent=2))

def cmd_revoke(args):
    result = make_request('POST', '/revoke', {
        'refresh_token': args.refresh_token
    })
    print(f"Status: {result['status']}")
    print(json.dumps(result['data'], indent=2))

def cmd_access(args):
    result = make_request('GET', '/protected', token=args.access_token)
    print(f"Status: {result['status']}")
    print(json.dumps(result['data'], indent=2))

def main():
    parser = argparse.ArgumentParser(description='Authentication CLI Client')
    subparsers = parser.add_subparsers(dest='command', help='Available commands')
    
    register_parser = subparsers.add_parser('register', help='Register a new user')
    register_parser.add_argument('username', help='Username')
    register_parser.add_argument('password', help='Password')
    
    login_parser = subparsers.add_parser('login', help='Login and get tokens')
    login_parser.add_argument('username', help='Username')
    login_parser.add_argument('password', help='Password')
    
    refresh_parser = subparsers.add_parser('refresh', help='Refresh access token')
    refresh_parser.add_argument('refresh_token', help='Refresh token')
    
    revoke_parser = subparsers.add_parser('revoke', help='Revoke refresh token')
    revoke_parser.add_argument('refresh_token', help='Refresh token')
    
    access_parser = subparsers.add_parser('access', help='Access protected resource')
    access_parser.add_argument('access_token', help='Access token')
    
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        sys.exit(1)
    
    if args.command == 'register':
        cmd_register(args)
    elif args.command == 'login':
        cmd_login(args)
    elif args.command == 'refresh':
        cmd_refresh(args)
    elif args.command == 'revoke':
        cmd_revoke(args)
    elif args.command == 'access':
        cmd_access(args)

if __name__ == '__main__':
    main()
