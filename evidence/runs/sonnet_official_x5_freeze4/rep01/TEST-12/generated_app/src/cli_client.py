import http.client
import json
import argparse
import sys

class AuthClient:
    def __init__(self, host='localhost', port=8000):
        self.host = host
        self.port = port
    
    def _make_request(self, method, path, body=None, headers=None):
        conn = http.client.HTTPConnection(self.host, self.port)
        
        if headers is None:
            headers = {}
        
        if body is not None:
            headers['Content-Type'] = 'application/json'
            body = json.dumps(body)
        
        try:
            conn.request(method, path, body, headers)
            response = conn.getresponse()
            data = response.read().decode('utf-8')
            
            try:
                json_data = json.loads(data)
            except:
                json_data = {'raw': data}
            
            return {
                'status': response.status,
                'data': json_data
            }
        except Exception as e:
            return {
                'status': 0,
                'data': {'error': str(e)}
            }
        finally:
            conn.close()
    
    def register(self, username, password):
        print(f"\n=== Registering user: {username} ===")
        result = self._make_request('POST', '/register', {
            'username': username,
            'password': password
        })
        print(f"Status: {result['status']}")
        print(f"Response: {json.dumps(result['data'], indent=2)}")
        return result
    
    def login(self, username, password):
        print(f"\n=== Logging in: {username} ===")
        result = self._make_request('POST', '/login', {
            'username': username,
            'password': password
        })
        print(f"Status: {result['status']}")
        print(f"Response: {json.dumps(result['data'], indent=2)}")
        return result
    
    def refresh(self, refresh_token):
        print(f"\n=== Refreshing token ===")
        result = self._make_request('POST', '/refresh', {
            'refresh_token': refresh_token
        })
        print(f"Status: {result['status']}")
        print(f"Response: {json.dumps(result['data'], indent=2)}")
        return result
    
    def revoke(self, token, token_type='refresh'):
        print(f"\n=== Revoking {token_type} token ===")
        result = self._make_request('POST', '/revoke', {
            'token': token,
            'token_type': token_type
        })
        print(f"Status: {result['status']}")
        print(f"Response: {json.dumps(result['data'], indent=2)}")
        return result
    
    def access_protected(self, access_token):
        print(f"\n=== Accessing protected resource ===")
        result = self._make_request('GET', '/protected', headers={
            'Authorization': f'Bearer {access_token}'
        })
        print(f"Status: {result['status']}")
        print(f"Response: {json.dumps(result['data'], indent=2)}")
        return result

def main():
    parser = argparse.ArgumentParser(description='Authentication System CLI Client')
    parser.add_argument('--host', default='localhost', help='Server host')
    parser.add_argument('--port', type=int, default=8000, help='Server port')
    parser.add_argument('--demo', action='store_true', help='Run full demo flow')
    parser.add_argument('--username', default='testuser', help='Username for demo')
    parser.add_argument('--password', default='testpass123', help='Password for demo')
    
    args = parser.parse_args()
    
    client = AuthClient(args.host, args.port)
    
    if args.demo:
        print("\n" + "="*60)
        print("AUTHENTICATION SYSTEM DEMO")
        print("="*60)
        
        # Flow 1: Register
        reg_result = client.register(args.username, args.password)
        if reg_result['status'] not in [201, 400]:
            print("\nError: Could not connect to server. Make sure it's running.")
            sys.exit(1)
        
        # Flow 2: Login
        login_result = client.login(args.username, args.password)
        if login_result['status'] != 200:
            print("\nError: Login failed")
            sys.exit(1)
        
        access_token = login_result['data'].get('access_token')
        refresh_token = login_result['data'].get('refresh_token')
        
        # Flow 3: Access protected resource
        client.access_protected(access_token)
        
        # Flow 4: Refresh token
        refresh_result = client.refresh(refresh_token)
        if refresh_result['status'] == 200:
            new_access_token = refresh_result['data'].get('access_token')
            new_refresh_token = refresh_result['data'].get('refresh_token')
            
            # Access with new token
            client.access_protected(new_access_token)
            
            # Flow 5: Revoke access token
            client.revoke(new_access_token, 'access')
            
            # Try to access with revoked token
            client.access_protected(new_access_token)
            
            # Revoke refresh token
            client.revoke(new_refresh_token, 'refresh')
        
        print("\n" + "="*60)
        print("DEMO COMPLETE")
        print("="*60 + "\n")
    else:
        print("Use --demo flag to run the full authentication flow demo")
        print("Example: python src/cli_client.py --demo")

if __name__ == '__main__':
    main()
