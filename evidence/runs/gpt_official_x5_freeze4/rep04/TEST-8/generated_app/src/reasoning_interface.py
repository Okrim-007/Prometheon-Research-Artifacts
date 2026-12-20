from typing import List, Optional
from dataclasses import dataclass
from puzzle_state import PuzzleState, Move

@dataclass
class ReasoningRequest:
    state: PuzzleState

@dataclass
class ReasoningResponse:
    valid_moves: List[Move]
    is_solved: bool

# Dummy reasoning system for demonstration
# In real use, this would communicate with an external solver

def query_reasoning_system(request: ReasoningRequest) -> ReasoningResponse:
    state = request.state
    empty_r, empty_c = state.find_empty()
    rows = len(state.board)
    cols = len(state.board[0]) if rows > 0 else 0
    candidates = []
    # Possible directions to move a tile into the empty space
    directions = [(-1,0),(1,0),(0,-1),(0,1)]
    for dr, dc in directions:
        nr, nc = empty_r + dr, empty_c + dc
        if 0 <= nr < rows and 0 <= nc < cols:
            move = Move(from_pos=(nr,nc), to_pos=(empty_r,empty_c))
            candidates.append(move)

    # Check if solved: tiles in ascending order with empty at bottom-right
    expected = 1
    solved = True
    for r in range(rows):
        for c in range(cols):
            val = state.board[r][c]
            if (r, c) == (rows-1, cols-1):
                if val != 0:
                    solved = False
            else:
                if val != expected:
                    solved = False
                expected += 1

    return ReasoningResponse(valid_moves=candidates, is_solved=solved)
