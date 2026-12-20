"""Models puzzle state, moves, and validation logic."""
from dataclasses import dataclass
from typing import List, Tuple, Optional
import json


@dataclass
class Move:
    """Represents a single move in the puzzle."""
    from_position: Tuple[int, int]
    to_position: Tuple[int, int]
    description: str = ""

    def to_dict(self) -> dict:
        return {
            'from_position': self.from_position,
            'to_position': self.to_position,
            'description': self.description
        }

    @staticmethod
    def from_dict(data: dict) -> 'Move':
        return Move(
            from_position=tuple(data['from_position']),
            to_position=tuple(data['to_position']),
            description=data.get('description', '')
        )


@dataclass
class PuzzleState:
    """Represents the state of a puzzle."""
    grid: List[List[int]]
    rows: int
    cols: int
    puzzle_type: str = "generic"

    def __post_init__(self):
        self.rows = len(self.grid)
        self.cols = len(self.grid[0]) if self.rows > 0 else 0

    def to_dict(self) -> dict:
        return {
            'grid': self.grid,
            'rows': self.rows,
            'cols': self.cols,
            'puzzle_type': self.puzzle_type
        }

    def to_json(self) -> str:
        return json.dumps(self.to_dict())

    @staticmethod
    def from_dict(data: dict) -> 'PuzzleState':
        return PuzzleState(
            grid=data['grid'],
            rows=data['rows'],
            cols=data['cols'],
            puzzle_type=data.get('puzzle_type', 'generic')
        )

    @staticmethod
    def from_json(json_str: str) -> 'PuzzleState':
        return PuzzleState.from_dict(json.loads(json_str))

    def copy(self) -> 'PuzzleState':
        """Create a deep copy of the puzzle state."""
        return PuzzleState(
            grid=[row[:] for row in self.grid],
            rows=self.rows,
            cols=self.cols,
            puzzle_type=self.puzzle_type
        )

    def apply_move(self, move: Move) -> 'PuzzleState':
        """Apply a move and return new state."""
        new_state = self.copy()
        from_row, from_col = move.from_position
        to_row, to_col = move.to_position
        
        new_state.grid[to_row][to_col] = self.grid[from_row][from_col]
        new_state.grid[from_row][from_col] = 0
        
        return new_state


def validate_move(state: PuzzleState, move: Move) -> Tuple[bool, Optional[str]]:
    """Validate if a move is legal in the current state.
    
    Returns:
        Tuple of (is_valid, error_message)
    """
    from_row, from_col = move.from_position
    to_row, to_col = move.to_position
    
    # Check bounds
    if not (0 <= from_row < state.rows and 0 <= from_col < state.cols):
        return False, f"From position {move.from_position} out of bounds"
    
    if not (0 <= to_row < state.rows and 0 <= to_col < state.cols):
        return False, f"To position {move.to_position} out of bounds"
    
    # Check that from position has a piece
    if state.grid[from_row][from_col] == 0:
        return False, f"No piece at from position {move.from_position}"
    
    # Check that to position is empty
    if state.grid[to_row][to_col] != 0:
        return False, f"To position {move.to_position} is not empty"
    
    return True, None


def is_goal_state(state: PuzzleState) -> bool:
    """Check if the puzzle state is a goal state.
    
    For a generic puzzle, goal is when all non-zero values are in ascending order
    reading left-to-right, top-to-bottom, with zero in bottom-right.
    """
    flat = []
    for row in state.grid:
        flat.extend(row)
    
    # Remove zeros and check if sorted
    non_zero = [x for x in flat if x != 0]
    if non_zero != sorted(non_zero):
        return False
    
    # Check that zero is at the end
    return flat[-1] == 0
