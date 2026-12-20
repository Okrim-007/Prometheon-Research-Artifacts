"""Configuration constants and environment settings."""
import os

REASONER_ENDPOINT = os.getenv('REASONER_ENDPOINT', 'http://localhost:8000/reason')
DATABASE_PATH = os.getenv('DATABASE_PATH', 'puzzle_solver.db')

PUZZLE_CONSTRAINTS = {
    'max_moves': 100,
    'timeout_seconds': 300,
    'min_grid_size': 3,
    'max_grid_size': 10
}
