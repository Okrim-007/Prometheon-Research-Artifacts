import requests
import argparse
import json
import sys

BASE_URL = 'http://127.0.0.1:5000/api'

def register(username, password):
    url = f'{BASE_URL}/register'
    data = {'username': username, 'password': password}
    
    try:
        response = requests.post(url, json=data)
        result = response.json()
        
        if result.get('success'):
            print(f"Registration successful!")
            print(f"User ID: {result.get('user_id')}")
            print(f"Username: {result.get('username')}")
        else:
            print(f"Registration failed: {result.get('error')}")
    except Exception as e:
        print(f"Error: {e}")

def login(username, password):
    url = f'{BASE_URL}/login'
    data = {'username': username, 'password': password}
    
    try:
        response = requests.post(url, json=data)
        result = response.json()
        
        if result.get('success'):
            print(f"Login successful!")
            print(f"Access Token: {result.get('access_token')}")
            print(f"Refresh Token: {result.get('refresh_token')}")
            return result.get('access_token'), result.get('refresh_token')
        else:
            print(f"Login failed: {result.get('error')}")
            return None, None
    except Exception as e:
        print(f"Error: {e}")
        return None, None

def refresh(refresh_token):
    url = f'{BASE_URL}/refresh'
    data = {'refresh_token': refresh_token}
    
    try:
        response = requests.post(url, json=data)
        result = response.json()
        
        if result.get('success'):
            print(f"Token refresh successful!")
            print(f"New Access Token: {result.get('access_token')}")
            print(f"New Refresh Token: {result.get('refresh_token')}")
            return result.get('access_token'), result.get('refresh_token')
        else:
            print(f"Token refresh failed: {result.get('error')}")
            return None, None
    except Exception as e:
        print(f"Error: {e}")
        return None, None

def revoke(access_token):
    url = f'{BASE_URL}/revoke'
    headers = {'Authorization': f'Bearer {access_token}'}
    
    try:
        response = requests.post(url, headers=headers)
        result = response.json()
        
        if result.get('success'):
            print(f"Token revocation successful!")
            print(f"Message: {result.get('message')}")
        else:
            print(f"Token revocation failed: {result.get('error')}")
    except Exception as e:
        print(f"Error: {e}")

def protected(access_token):
    url = f'{BASE_URL}/protected'
    headers = {'Authorization': f'Bearer {access_token}'}
    
    try:
        response = requests.get(url, headers=headers)
        result = response.json()
        
        if result.get('success'):
            print(f"Access granted!")
            print(f"Message: {result.get('message')}")
            print(f"User ID: {result.get('user_id')}")
            print(f"Username: {result.get('username')}")
        else:
            print(f"Access denied: {result.get('error')}")
    except Exception as e:
        print(f"Error: {e}")

def main():
    parser = argparse.ArgumentParser(description='Authentication API CLI Client')
    subparsers = parser.add_subparsers(dest='command', help='Available commands')
    
    register_parser = subparsers.add_parser('register', help='Register a new user')
    register_parser.add_argument('username', help='Username')
    register_parser.add_argument('password', help='Password')
    
    login_parser = subparsers.add_parser('login', help='Login and get tokens')
    login_parser.add_argument('username', help='Username')
    login_parser.add_argument('password', help='Password')
    
    refresh_parser = subparsers.add_parser('refresh', help='Refresh access token')
    refresh_parser.add_argument('refresh_token', help='Refresh token')
    
    revoke_parser = subparsers.add_parser('revoke', help='Revoke all tokens')
    revoke_parser.add_argument('access_token', help='Access token')
    
    protected_parser = subparsers.add_parser('protected', help='Access protected resource')
    protected_parser.add_argument('access_token', help='Access token')
    
    demo_parser = subparsers.add_parser('demo', help='Run full demonstration')
    demo_parser.add_argument('username', help='Username')
    demo_parser.add_argument('password', help='Password')
    
    args = parser.parse_args()
    
    if args.command == 'register':
        register(args.username, args.password)
    elif args.command == 'login':
        login(args.username, args.password)
    elif args.command == 'refresh':
        refresh(args.refresh_token)
    elif args.command == 'revoke':
        revoke(args.access_token)
    elif args.command == 'protected':
        protected(args.access_token)
    elif args.command == 'demo':
        print('=== Registration ===')
        register(args.username, args.password)
        print()
        
        print('=== Login ===')
        access_token, refresh_token = login(args.username, args.password)
        print()
        
        if access_token:
            print('=== Access Protected Resource ===')
            protected(access_token)
            print()
            
            print('=== Refresh Tokens ===')
            new_access_token, new_refresh_token = refresh(refresh_token)
            print()
            
            if new_access_token:
                print('=== Access Protected Resource with New Token ===')
                protected(new_access_token)
                print()
                
                print('=== Revoke All Tokens ===')
                revoke(new_access_token)
                print()
                
                print('=== Try to Access Protected Resource After Revocation ===')
                protected(new_access_token)
    else:
        parser.print_help()

if __name__ == '__main__':
    main()
