# JWT Authentication System

A complete JWT-based authentication system using only Python 3.11 standard library.

## Features

- User registration and login
- JWT access tokens (15 minute expiry)
- JWT refresh tokens (7 day expiry)
- Token refresh mechanism
- Token revocation (both access and refresh)
- Protected resource access
- SQLite database storage
- Password hashing with PBKDF2
- Token blacklisting

## Running the Server

```bash
python main.py
```

The server will start on port 8080.

## Using the CLI Client

### Run the complete demo:
```bash
python -m src.cli_client demo
```

### Individual commands:

**Register a user:**
```bash
python -m src.cli_client register --username testuser --password testpass123
```

**Login:**
```bash
python -m src.cli_client login --username testuser --password testpass123
```

**Refresh access token:**
```bash
python -m src.cli_client refresh --refresh-token <REFRESH_TOKEN>
```

**Revoke refresh token:**
```bash
python -m src.cli_client revoke --refresh-token <REFRESH_TOKEN>
```

**Access protected resource:**
```bash
python -m src.cli_client protected --access-token <ACCESS_TOKEN>
```

## API Endpoints

- `POST /register` - Register new user
- `POST /login` - Login and receive tokens
- `POST /refresh` - Refresh access token
- `POST /revoke` - Revoke refresh token
- `GET /protected` - Access protected resource (requires Bearer token)

## Configuration

Edit `src/config.py` to change:
- Token expiry times
- JWT secret key
- Database path
- Server port
