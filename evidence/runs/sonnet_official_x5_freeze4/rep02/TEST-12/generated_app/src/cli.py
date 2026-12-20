import argparse
import json
from src.auth_service import AuthService
from src.database import init_database

def main():
    init_database()
    
    parser = argparse.ArgumentParser(description='Authentication CLI')
    subparsers = parser.add_subparsers(dest='command', help='Available commands')
    
    register_parser = subparsers.add_parser('register', help='Register a new user')
    register_parser.add_argument('username', help='Username')
    register_parser.add_argument('password', help='Password')
    
    login_parser = subparsers.add_parser('login', help='Login and get tokens')
    login_parser.add_argument('username', help='Username')
    login_parser.add_argument('password', help='Password')
    
    refresh_parser = subparsers.add_parser('refresh', help='Refresh access token')
    refresh_parser.add_argument('refresh_token', help='Refresh token')
    
    logout_parser = subparsers.add_parser('logout', help='Logout and revoke tokens')
    logout_parser.add_argument('access_token', help='Access token')
    
    verify_parser = subparsers.add_parser('verify', help='Verify access token')
    verify_parser.add_argument('access_token', help='Access token')
    
    args = parser.parse_args()
    
    if args.command == 'register':
        result = AuthService.register(args.username, args.password)
        print(json.dumps(result, indent=2))
    
    elif args.command == 'login':
        result = AuthService.login(args.username, args.password)
        print(json.dumps(result, indent=2))
    
    elif args.command == 'refresh':
        result = AuthService.refresh(args.refresh_token)
        print(json.dumps(result, indent=2))
    
    elif args.command == 'logout':
        result = AuthService.logout(args.access_token)
        print(json.dumps(result, indent=2))
    
    elif args.command == 'verify':
        result = AuthService.verify_access_token(args.access_token)
        print(json.dumps(result, indent=2))
    
    else:
        parser.print_help()

if __name__ == '__main__':
    main()
