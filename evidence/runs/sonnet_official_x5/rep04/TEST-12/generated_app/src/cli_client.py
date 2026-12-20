import argparse
import json
import getpass
try:
    import requests
except ImportError:
    import urllib.request
    import urllib.error
    
    class Response:
        def __init__(self, code, data):
            self.status_code = code
            self._data = data
        
        def json(self):
            return json.loads(self._data.decode())
    
    class requests:
        @staticmethod
        def post(url, json=None, headers=None):
            data = json_module.dumps(json).encode() if json else b''
            req = urllib.request.Request(url, data=data, headers=headers or {})
            req.add_header('Content-Type', 'application/json')
            try:
                with urllib.request.urlopen(req) as response:
                    return Response(response.getcode(), response.read())
            except urllib.error.HTTPError as e:
                return Response(e.code, e.read())
        
        @staticmethod
        def get(url, headers=None):
            req = urllib.request.Request(url, headers=headers or {})
            try:
                with urllib.request.urlopen(req) as response:
                    return Response(response.getcode(), response.read())
            except urllib.error.HTTPError as e:
                return Response(e.code, e.read())
    
    json_module = json

BASE_URL = 'http://localhost:5000'

def register(username, password):
    url = f'{BASE_URL}/register'
    data = {'username': username, 'password': password}
    response = requests.post(url, json=data)
    print(f'Status: {response.status_code}')
    print(f'Response: {json.dumps(response.json(), indent=2)}')
    return response.json()

def login(username, password):
    url = f'{BASE_URL}/login'
    data = {'username': username, 'password': password}
    response = requests.post(url, json=data)
    print(f'Status: {response.status_code}')
    result = response.json()
    print(f'Response: {json.dumps(result, indent=2)}')
    return result

def refresh(refresh_token):
    url = f'{BASE_URL}/refresh'
    data = {'refresh_token': refresh_token}
    response = requests.post(url, json=data)
    print(f'Status: {response.status_code}')
    result = response.json()
    print(f'Response: {json.dumps(result, indent=2)}')
    return result

def logout(access_token):
    url = f'{BASE_URL}/logout'
    headers = {'Authorization': f'Bearer {access_token}'}
    response = requests.post(url, headers=headers)
    print(f'Status: {response.status_code}')
    print(f'Response: {json.dumps(response.json(), indent=2)}')
    return response.json()

def access_protected(access_token):
    url = f'{BASE_URL}/protected'
    headers = {'Authorization': f'Bearer {access_token}'}
    response = requests.get(url, headers=headers)
    print(f'Status: {response.status_code}')
    print(f'Response: {json.dumps(response.json(), indent=2)}')
    return response.json()

def main():
    parser = argparse.ArgumentParser(description='Authentication CLI Client')
    parser.add_argument('action', choices=['register', 'login', 'refresh', 'logout', 'protected', 'demo'])
    parser.add_argument('--username', help='Username for register/login')
    parser.add_argument('--password', help='Password for register/login')
    parser.add_argument('--refresh-token', help='Refresh token for refresh action')
    parser.add_argument('--access-token', help='Access token for logout/protected actions')
    
    args = parser.parse_args()
    
    if args.action == 'register':
        username = args.username or input('Username: ')
        password = args.password or getpass.getpass('Password: ')
        register(username, password)
    
    elif args.action == 'login':
        username = args.username or input('Username: ')
        password = args.password or getpass.getpass('Password: ')
        login(username, password)
    
    elif args.action == 'refresh':
        refresh_token = args.refresh_token or input('Refresh token: ')
        refresh(refresh_token)
    
    elif args.action == 'logout':
        access_token = args.access_token or input('Access token: ')
        logout(access_token)
    
    elif args.action == 'protected':
        access_token = args.access_token or input('Access token: ')
        access_protected(access_token)
    
    elif args.action == 'demo':
        print('=== Demo: Full Authentication Flow ===')
        print('\n1. Register new user')
        username = f'demo_user_{int(__import__("time").time())}'
        password = 'demo_password_123'
        register(username, password)
        
        print('\n2. Login')
        login_result = login(username, password)
        
        if 'access_token' in login_result:
            access_token = login_result['access_token']
            refresh_token = login_result['refresh_token']
            
            print('\n3. Access protected resource')
            access_protected(access_token)
            
            print('\n4. Refresh tokens')
            refresh_result = refresh(refresh_token)
            
            if 'access_token' in refresh_result:
                new_access_token = refresh_result['access_token']
                
                print('\n5. Access protected resource with new token')
                access_protected(new_access_token)
                
                print('\n6. Logout')
                logout(new_access_token)
                
                print('\n7. Try to access protected resource after logout (should fail)')
                access_protected(new_access_token)

if __name__ == '__main__':
    main()
