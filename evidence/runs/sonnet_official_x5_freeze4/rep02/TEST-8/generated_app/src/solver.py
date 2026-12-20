from typing import Optional, Set
from datetime import datetime

from src.models import PuzzleState, Move, Solution
from src.validator import is_win_state, validate_state
from src.move_generator import generate_valid_moves, apply_move
from src.reasoner_client import ReasonerClient
from src.database import DatabaseManager, persist_solution
from src.config import Config


class PuzzleSolver:
    """Orchestrates puzzle solving with reasoner and persistence."""
    
    def __init__(self, config: Config, db_manager: DatabaseManager):
        self.config = config
        self.db_manager = db_manager
        self.reasoner = ReasonerClient(
            config.reasoner_api_endpoint,
            config.request_timeout
        )
        
    def solve_puzzle(self, initial_state: PuzzleState) -> Solution:
        """Solve puzzle from initial state."""
        solution = Solution(
            initial_state=initial_state,
            timestamp=datetime.utcnow()
        )
        
        current_state = initial_state
        visited_states: Set[PuzzleState] = {initial_state}
        move_count = 0
        
        while move_count < self.config.max_iterations:
            # Check win condition
            if is_win_state(current_state):
                solution.success = True
                solution.final_state = current_state
                solution.total_moves = move_count
                break
            
            # Generate valid moves
            valid_moves = generate_valid_moves(current_state)
            
            # Filter out already visited states
            unvisited_moves = [
                move for move in valid_moves
                if move.to_state not in visited_states
            ]
            
            if not unvisited_moves:
                # No new states to explore - stuck
                solution.success = False
                solution.final_state = current_state
                solution.total_moves = move_count
                break
            
            # Query reasoner for best move
            selected_move = self.reasoner.query_reasoner(current_state, unvisited_moves)
            
            if selected_move is None:
                # Fallback to first unvisited move
                selected_move = unvisited_moves[0]
            
            # Apply move
            selected_move.move_number = move_count + 1
            selected_move.timestamp = datetime.utcnow()
            solution.moves.append(selected_move)
            
            current_state = apply_move(current_state, selected_move)
            visited_states.add(current_state)
            move_count += 1
        
        if move_count >= self.config.max_iterations:
            solution.success = False
            solution.final_state = current_state
            solution.total_moves = move_count
        
        # Persist solution
        persist_solution(self.db_manager, solution)
        
        return solution
