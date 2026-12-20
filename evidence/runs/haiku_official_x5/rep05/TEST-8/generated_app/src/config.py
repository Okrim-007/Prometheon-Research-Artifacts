import os

DB_PATH = os.path.join(os.path.dirname(__file__), '..', 'puzzle.db')

INITIAL_CONFIG = {
    'puzzle_type': 'river_crossing',
    'max_capacity': 2,
    'initial_side': 'left',
    'goal_side': 'right'
}

ENTITY_TYPES = {
    'farmer': {'weight': 1, 'can_row': True},
    'fox': {'weight': 1, 'can_row': False},
    'goose': {'weight': 1, 'can_row': False},
    'grain': {'weight': 1, 'can_row': False}
}

CONSTRAINTS = {
    'fox_goose': 'fox and goose cannot be alone without farmer',
    'goose_grain': 'goose and grain cannot be alone without farmer',
    'boat_capacity': 'boat can carry at most 2 entities including farmer'
}
