from src.entities import PuzzleState, Move, Solution
from src.validator import validate_move
from typing import Optional
import copy

class PuzzleManager:
    def __init__(self, initial_state: PuzzleState):
        self.current_state = initial_state
        self.moves_applied: list[Move] = []

    def apply_move(self, move: Move) -> bool:
        """
        Apply a validated move to the current puzzle state.
        Returns True if move applied successfully, False otherwise.
        """
        if not validate_move(self.current_state, move):
            return False

        # Apply the move: swap the tile with the empty space
        board = copy.deepcopy(self.current_state.board)
        rows = len(board)
        cols = len(board[0]) if rows > 0 else 0

        # Find empty space
        empty_pos = None
        for r in range(rows):
            for c in range(cols):
                if board[r][c] == 0:
                    empty_pos = (r, c)
                    break
            if empty_pos is not None:
                break

        er, ec = empty_pos

        # Find tile position
        tile_pos = None
        for r in range(rows):
            for c in range(cols):
                if board[r][c] == move.tile:
                    tile_pos = (r, c)
                    break
            if tile_pos is not None:
                break

        tr, tc = tile_pos

        # Swap tile and empty space
        board[er][ec], board[tr][tc] = board[tr][tc], board[er][ec]

        self.current_state = PuzzleState(board=board)
        self.moves_applied.append(move)
        return True

    def is_solved(self) -> bool:
        """
        Check if the current state is the solved state.
        For a 3x3 sliding puzzle, solved state is tiles in order 1..8 and 0 at the end.
        """
        board = self.current_state.board
        expected = list(range(1, 9)) + [0]
        flat = [cell for row in board for cell in row]
        return flat == expected

    def get_solution(self) -> Solution:
        return Solution(moves=self.moves_applied.copy(), final_state=self.current_state)
