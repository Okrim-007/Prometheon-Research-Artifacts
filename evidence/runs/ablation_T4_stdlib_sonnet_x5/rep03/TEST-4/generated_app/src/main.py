"""Application entry point for the simple HTTP server."""

import sys
from pathlib import Path

# Add src directory to path for imports
src_dir = Path(__file__).parent
if str(src_dir) not in sys.path:
    sys.path.insert(0, str(src_dir))

from server import run_server


if __name__ == '__main__':
    run_server(host='localhost', port=8000)
