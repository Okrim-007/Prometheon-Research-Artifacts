import http.client
import json
import argparse
import sys

HOST = 'localhost'
PORT = 8080

def make_request(method: str, path: str, body: dict = None, headers: dict = None) -> dict:
    conn = http.client.HTTPConnection(HOST, PORT)
    
    request_headers = {'Content-Type': 'application/json'}
    if headers:
        request_headers.update(headers)
    
    body_data = json.dumps(body).encode('utf-8') if body else None
    
    try:
        conn.request(method, path, body=body_data, headers=request_headers)
        response = conn.getresponse()
        response_data = response.read().decode('utf-8')
        
        result = {
            'status': response.status,
            'data': json.loads(response_data) if response_data else {}
        }
        
        conn.close()
        return result
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)

def register(username: str, password: str):
    print(f"\n=== Registering user: {username} ===")
    result = make_request('POST', '/api/register', {'username': username, 'password': password})
    print(f"Status: {result['status']}")
    print(f"Response: {json.dumps(result['data'], indent=2)}")
    return result

def login(username: str, password: str):
    print(f"\n=== Logging in user: {username} ===")
    result = make_request('POST', '/api/login', {'username': username, 'password': password})
    print(f"Status: {result['status']}")
    print(f"Response: {json.dumps(result['data'], indent=2)}")
    return result

def refresh(refresh_token: str):
    print(f"\n=== Refreshing tokens ===")
    result = make_request('POST', '/api/refresh', {'refresh_token': refresh_token})
    print(f"Status: {result['status']}")
    print(f"Response: {json.dumps(result['data'], indent=2)}")
    return result

def revoke(refresh_token: str):
    print(f"\n=== Revoking refresh token ===")
    result = make_request('POST', '/api/revoke', {'refresh_token': refresh_token})
    print(f"Status: {result['status']}")
    print(f"Response: {json.dumps(result['data'], indent=2)}")
    return result

def protected(access_token: str):
    print(f"\n=== Accessing protected resource ===")
    result = make_request('GET', '/api/protected', headers={'Authorization': f'Bearer {access_token}'})
    print(f"Status: {result['status']}")
    print(f"Response: {json.dumps(result['data'], indent=2)}")
    return result

def run_full_flow(username: str, password: str):
    print("\n" + "="*60)
    print("FULL AUTHENTICATION FLOW DEMONSTRATION")
    print("="*60)
    
    reg_result = register(username, password)
    if reg_result['status'] not in [201, 400]:
        print("Registration failed unexpectedly")
        return
    
    login_result = login(username, password)
    if login_result['status'] != 200:
        print("Login failed")
        return
    
    access_token = login_result['data'].get('access_token')
    refresh_token = login_result['data'].get('refresh_token')
    
    if not access_token or not refresh_token:
        print("Failed to get tokens")
        return
    
    protected_result = protected(access_token)
    if protected_result['status'] != 200:
        print("Protected access failed")
        return
    
    refresh_result = refresh(refresh_token)
    if refresh_result['status'] != 200:
        print("Token refresh failed")
        return
    
    new_access_token = refresh_result['data'].get('access_token')
    new_refresh_token = refresh_result['data'].get('refresh_token')
    
    if not new_access_token or not new_refresh_token:
        print("Failed to get new tokens")
        return
    
    protected_result2 = protected(new_access_token)
    if protected_result2['status'] != 200:
        print("Protected access with new token failed")
        return
    
    revoke_result = revoke(new_refresh_token)
    if revoke_result['status'] != 200:
        print("Token revocation failed")
        return
    
    refresh_result2 = refresh(new_refresh_token)
    print(f"\n=== Attempting to use revoked token (should fail) ===")
    print(f"Status: {refresh_result2['status']}")
    print(f"Response: {json.dumps(refresh_result2['data'], indent=2)}")
    
    print("\n" + "="*60)
    print("FULL FLOW COMPLETED SUCCESSFULLY")
    print("="*60)

def main():
    parser = argparse.ArgumentParser(description='Authentication API CLI Client')
    subparsers = parser.add_subparsers(dest='command', help='Command to execute')
    
    register_parser = subparsers.add_parser('register', help='Register a new user')
    register_parser.add_argument('username', help='Username')
    register_parser.add_argument('password', help='Password')
    
    login_parser = subparsers.add_parser('login', help='Login with credentials')
    login_parser.add_argument('username', help='Username')
    login_parser.add_argument('password', help='Password')
    
    refresh_parser = subparsers.add_parser('refresh', help='Refresh access token')
    refresh_parser.add_argument('refresh_token', help='Refresh token')
    
    revoke_parser = subparsers.add_parser('revoke', help='Revoke refresh token')
    revoke_parser.add_argument('refresh_token', help='Refresh token')
    
    protected_parser = subparsers.add_parser('protected', help='Access protected resource')
    protected_parser.add_argument('access_token', help='Access token')
    
    flow_parser = subparsers.add_parser('flow', help='Run full authentication flow')
    flow_parser.add_argument('username', help='Username')
    flow_parser.add_argument('password', help='Password')
    
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        sys.exit(1)
    
    if args.command == 'register':
        register(args.username, args.password)
    elif args.command == 'login':
        login(args.username, args.password)
    elif args.command == 'refresh':
        refresh(args.refresh_token)
    elif args.command == 'revoke':
        revoke(args.refresh_token)
    elif args.command == 'protected':
        protected(args.access_token)
    elif args.command == 'flow':
        run_full_flow(args.username, args.password)

if __name__ == '__main__':
    main()
