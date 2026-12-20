"""Models puzzle state, moves, and validation logic."""
from dataclasses import dataclass
from typing import List, Tuple, Optional
import json


@dataclass
class Move:
    """Represents a single move in the puzzle."""
    from_pos: Tuple[int, int]
    to_pos: Tuple[int, int]
    description: str = ""
    
    def to_dict(self):
        return {
            'from_pos': self.from_pos,
            'to_pos': self.to_pos,
            'description': self.description
        }
    
    @classmethod
    def from_dict(cls, data):
        return cls(
            from_pos=tuple(data['from_pos']),
            to_pos=tuple(data['to_pos']),
            description=data.get('description', '')
        )


@dataclass
class PuzzleState:
    """Represents the current state of a puzzle."""
    grid: List[List[int]]
    moves: List[Move]
    metadata: dict
    
    def __init__(self, grid: List[List[int]], moves: Optional[List[Move]] = None, metadata: Optional[dict] = None):
        self.grid = [row[:] for row in grid]
        self.moves = moves or []
        self.metadata = metadata or {}
    
    def copy(self):
        """Create a deep copy of the puzzle state."""
        return PuzzleState(
            grid=[row[:] for row in self.grid],
            moves=[Move(m.from_pos, m.to_pos, m.description) for m in self.moves],
            metadata=self.metadata.copy()
        )
    
    def apply_move(self, move: Move) -> 'PuzzleState':
        """Apply a move and return new state."""
        new_state = self.copy()
        from_row, from_col = move.from_pos
        to_row, to_col = move.to_pos
        
        new_state.grid[to_row][to_col] = self.grid[from_row][from_col]
        new_state.grid[from_row][from_col] = 0
        new_state.moves.append(move)
        
        return new_state
    
    def to_dict(self):
        return {
            'grid': self.grid,
            'moves': [m.to_dict() for m in self.moves],
            'metadata': self.metadata
        }
    
    def to_json(self):
        return json.dumps(self.to_dict())
    
    @classmethod
    def from_dict(cls, data):
        return cls(
            grid=data['grid'],
            moves=[Move.from_dict(m) for m in data.get('moves', [])],
            metadata=data.get('metadata', {})
        )
    
    @classmethod
    def from_json(cls, json_str):
        return cls.from_dict(json.loads(json_str))


def validate_move(state: PuzzleState, move: Move) -> Tuple[bool, str]:
    """Validate if a move is legal in the current state."""
    from_row, from_col = move.from_pos
    to_row, to_col = move.to_pos
    
    rows = len(state.grid)
    cols = len(state.grid[0]) if rows > 0 else 0
    
    if not (0 <= from_row < rows and 0 <= from_col < cols):
        return False, f"From position {move.from_pos} out of bounds"
    
    if not (0 <= to_row < rows and 0 <= to_col < cols):
        return False, f"To position {move.to_pos} out of bounds"
    
    if state.grid[from_row][from_col] == 0:
        return False, f"No piece at from position {move.from_pos}"
    
    if state.grid[to_row][to_col] != 0:
        return False, f"Target position {move.to_pos} is occupied"
    
    return True, "Valid move"


def is_goal_state(state: PuzzleState) -> bool:
    """Check if the puzzle state represents a solved puzzle."""
    goal_pattern = state.metadata.get('goal_pattern')
    
    if goal_pattern is None:
        return False
    
    return state.grid == goal_pattern
