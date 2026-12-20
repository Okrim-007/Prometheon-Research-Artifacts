import http.client
import json
import argparse
import sys
from typing import Dict, Any, Optional

class AuthClient:
    """Command-line client for authentication API."""
    
    def __init__(self, host: str, port: int):
        self.host = host
        self.port = port
    
    def _request(self, method: str, path: str, body: Optional[Dict[str, Any]] = None, 
                 headers: Optional[Dict[str, str]] = None) -> tuple:
        """Make HTTP request."""
        conn = http.client.HTTPConnection(self.host, self.port)
        
        request_headers = {'Content-Type': 'application/json'}
        if headers:
            request_headers.update(headers)
        
        body_data = None
        if body:
            body_data = json.dumps(body)
        
        try:
            conn.request(method, path, body_data, request_headers)
            response = conn.getresponse()
            data = response.read().decode()
            
            try:
                json_data = json.loads(data) if data else {}
            except json.JSONDecodeError:
                json_data = {'raw': data}
            
            return response.status, json_data
        finally:
            conn.close()
    
    def register(self, username: str, password: str):
        """Register a new user."""
        print(f"\n=== Registering user: {username} ===")
        status, data = self._request('POST', '/api/register', {
            'username': username,
            'password': password
        })
        
        print(f"Status: {status}")
        print(f"Response: {json.dumps(data, indent=2)}")
        return status == 201
    
    def login(self, username: str, password: str) -> Optional[Dict[str, str]]:
        """Login and get tokens."""
        print(f"\n=== Logging in: {username} ===")
        status, data = self._request('POST', '/api/login', {
            'username': username,
            'password': password
        })
        
        print(f"Status: {status}")
        print(f"Response: {json.dumps(data, indent=2)}")
        
        if status == 200:
            return data
        return None
    
    def refresh(self, refresh_token: str) -> Optional[Dict[str, str]]:
        """Refresh access token."""
        print(f"\n=== Refreshing token ===")
        status, data = self._request('POST', '/api/refresh', {
            'refresh_token': refresh_token
        })
        
        print(f"Status: {status}")
        print(f"Response: {json.dumps(data, indent=2)}")
        
        if status == 200:
            return data
        return None
    
    def revoke(self, refresh_token: str) -> bool:
        """Revoke refresh token."""
        print(f"\n=== Revoking token ===")
        status, data = self._request('POST', '/api/revoke', {
            'refresh_token': refresh_token
        })
        
        print(f"Status: {status}")
        print(f"Response: {json.dumps(data, indent=2)}")
        return status == 200
    
    def access_protected(self, access_token: str) -> bool:
        """Access protected resource."""
        print(f"\n=== Accessing protected resource ===")
        status, data = self._request('GET', '/api/protected', headers={
            'Authorization': f'Bearer {access_token}'
        })
        
        print(f"Status: {status}")
        print(f"Response: {json.dumps(data, indent=2)}")
        return status == 200

def main():
    """Main CLI entry point."""
    parser = argparse.ArgumentParser(description='Authentication API Client')
    parser.add_argument('--host', default='localhost', help='API host')
    parser.add_argument('--port', type=int, default=8080, help='API port')
    parser.add_argument('--username', default='testuser', help='Username for testing')
    parser.add_argument('--password', default='testpass123', help='Password for testing')
    parser.add_argument('--demo', action='store_true', help='Run full demo flow')
    
    args = parser.parse_args()
    
    client = AuthClient(args.host, args.port)
    
    if args.demo:
        print("\n" + "="*60)
        print("AUTHENTICATION FLOW DEMONSTRATION")
        print("="*60)
        
        # 1. Register
        if not client.register(args.username, args.password):
            print("\nRegistration failed (user may already exist, continuing...)")
        
        # 2. Login
        tokens = client.login(args.username, args.password)
        if not tokens:
            print("\nLogin failed!")
            sys.exit(1)
        
        access_token = tokens['access_token']
        refresh_token = tokens['refresh_token']
        
        # 3. Access protected resource
        if not client.access_protected(access_token):
            print("\nFailed to access protected resource!")
            sys.exit(1)
        
        # 4. Refresh token
        new_tokens = client.refresh(refresh_token)
        if not new_tokens:
            print("\nToken refresh failed!")
            sys.exit(1)
        
        new_access_token = new_tokens['access_token']
        new_refresh_token = new_tokens['refresh_token']
        
        # 5. Access with new token
        if not client.access_protected(new_access_token):
            print("\nFailed to access protected resource with new token!")
            sys.exit(1)
        
        # 6. Revoke token
        if not client.revoke(new_refresh_token):
            print("\nToken revocation failed!")
            sys.exit(1)
        
        # 7. Try to use revoked token (should fail)
        print("\n=== Attempting to use revoked token (should fail) ===")
        client.refresh(new_refresh_token)
        
        print("\n" + "="*60)
        print("DEMONSTRATION COMPLETE")
        print("="*60)
    else:
        print("Use --demo flag to run full authentication flow demonstration")
        print("Or use individual commands with the client API")

if __name__ == '__main__':
    main()
