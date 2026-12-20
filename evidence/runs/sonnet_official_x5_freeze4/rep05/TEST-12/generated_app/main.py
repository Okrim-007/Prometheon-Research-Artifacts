#!/usr/bin/env python3
"""Authentication server entry point."""

from src.server import run_server
from src.config import (
    JWT_SECRET,
    DATABASE_PATH,
    SERVER_HOST,
    SERVER_PORT,
    ACCESS_TOKEN_EXPIRY_MINUTES,
    REFRESH_TOKEN_EXPIRY_DAYS
)

if __name__ == '__main__':
    run_server(
        SERVER_HOST,
        SERVER_PORT,
        JWT_SECRET,
        DATABASE_PATH,
        ACCESS_TOKEN_EXPIRY_MINUTES,
        REFRESH_TOKEN_EXPIRY_DAYS
    )
