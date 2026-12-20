import http.client
import json
import argparse
import sys

HOST = 'localhost'
PORT = 8080

def make_request(method: str, path: str, body: dict = None, token: str = None) -> dict:
    conn = http.client.HTTPConnection(HOST, PORT)
    headers = {'Content-Type': 'application/json'}
    
    if token:
        headers['Authorization'] = f'Bearer {token}'
    
    body_data = json.dumps(body) if body else None
    
    try:
        conn.request(method, path, body_data, headers)
        response = conn.getresponse()
        data = response.read().decode('utf-8')
        
        try:
            result = json.loads(data)
        except:
            result = {'error': 'Invalid response'}
        
        result['_status_code'] = response.status
        return result
    except Exception as e:
        return {'error': str(e), '_status_code': 0}
    finally:
        conn.close()

def register(username: str, password: str):
    print(f"\n=== Registering user: {username} ===")
    result = make_request('POST', '/register', {'username': username, 'password': password})
    print(f"Status: {result.get('_status_code')}")
    print(f"Response: {json.dumps({k: v for k, v in result.items() if k != '_status_code'}, indent=2)}")
    return result

def login(username: str, password: str):
    print(f"\n=== Logging in user: {username} ===")
    result = make_request('POST', '/login', {'username': username, 'password': password})
    print(f"Status: {result.get('_status_code')}")
    print(f"Response: {json.dumps({k: v for k, v in result.items() if k != '_status_code'}, indent=2)}")
    return result

def refresh(refresh_token: str):
    print(f"\n=== Refreshing access token ===")
    result = make_request('POST', '/refresh', {'refresh_token': refresh_token})
    print(f"Status: {result.get('_status_code')}")
    print(f"Response: {json.dumps({k: v for k, v in result.items() if k != '_status_code'}, indent=2)}")
    return result

def revoke(refresh_token: str):
    print(f"\n=== Revoking refresh token ===")
    result = make_request('POST', '/revoke', {'refresh_token': refresh_token})
    print(f"Status: {result.get('_status_code')}")
    print(f"Response: {json.dumps({k: v for k, v in result.items() if k != '_status_code'}, indent=2)}")
    return result

def access_protected(access_token: str):
    print(f"\n=== Accessing protected resource ===")
    result = make_request('GET', '/protected', token=access_token)
    print(f"Status: {result.get('_status_code')}")
    print(f"Response: {json.dumps({k: v for k, v in result.items() if k != '_status_code'}, indent=2)}")
    return result

def demo_flow():
    print("\n" + "="*60)
    print("JWT Authentication System - Demo Flow")
    print("="*60)
    
    username = "testuser"
    password = "testpass123"
    
    # 1. Register
    reg_result = register(username, password)
    if not reg_result.get('success'):
        print("\nRegistration failed. User might already exist.")
    
    # 2. Login
    login_result = login(username, password)
    if not login_result.get('success'):
        print("\nLogin failed. Exiting demo.")
        return
    
    access_token = login_result.get('access_token')
    refresh_token = login_result.get('refresh_token')
    
    # 3. Access protected resource
    access_protected(access_token)
    
    # 4. Refresh access token
    refresh_result = refresh(refresh_token)
    if refresh_result.get('success'):
        new_access_token = refresh_result.get('access_token')
        access_protected(new_access_token)
    
    # 5. Revoke refresh token
    revoke(refresh_token)
    
    # 6. Try to refresh with revoked token (should fail)
    print("\n=== Attempting to refresh with revoked token (should fail) ===")
    refresh_result = refresh(refresh_token)
    print(f"Status: {refresh_result.get('_status_code')}")
    print(f"Response: {json.dumps({k: v for k, v in refresh_result.items() if k != '_status_code'}, indent=2)}")
    
    print("\n" + "="*60)
    print("Demo completed")
    print("="*60 + "\n")

def main():
    parser = argparse.ArgumentParser(description='JWT Authentication CLI Client')
    parser.add_argument('command', choices=['register', 'login', 'refresh', 'revoke', 'protected', 'demo'],
                        help='Command to execute')
    parser.add_argument('--username', help='Username for register/login')
    parser.add_argument('--password', help='Password for register/login')
    parser.add_argument('--refresh-token', help='Refresh token for refresh/revoke')
    parser.add_argument('--access-token', help='Access token for protected resource')
    
    args = parser.parse_args()
    
    if args.command == 'demo':
        demo_flow()
    elif args.command == 'register':
        if not args.username or not args.password:
            print("Error: --username and --password required")
            sys.exit(1)
        register(args.username, args.password)
    elif args.command == 'login':
        if not args.username or not args.password:
            print("Error: --username and --password required")
            sys.exit(1)
        login(args.username, args.password)
    elif args.command == 'refresh':
        if not args.refresh_token:
            print("Error: --refresh-token required")
            sys.exit(1)
        refresh(args.refresh_token)
    elif args.command == 'revoke':
        if not args.refresh_token:
            print("Error: --refresh-token required")
            sys.exit(1)
        revoke(args.refresh_token)
    elif args.command == 'protected':
        if not args.access_token:
            print("Error: --access-token required")
            sys.exit(1)
        access_protected(args.access_token)

if __name__ == '__main__':
    main()
