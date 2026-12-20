"""Orchestrates puzzle solving by coordinating state generation, reasoning queries, and move application."""

from typing import List, Tuple, Optional
from src.puzzle_state import PuzzleState, Move, Entity, Bank, generate_valid_moves, is_goal_state
from src.reasoning_client import ReasoningClient, ReasoningRequest
from src.persistence import PersistenceManager
from src.config import MAX_MOVES


class Solver:
    """Orchestrates the puzzle solving process."""
    
    def __init__(self, reasoning_client: ReasoningClient, persistence: PersistenceManager):
        self.reasoning_client = reasoning_client
        self.persistence = persistence
    
    def solve_puzzle(self, initial_state: PuzzleState) -> Optional[List[Tuple[Move, PuzzleState]]]:
        """Solves the puzzle using iterative reasoning-guided search."""
        # Initialize search state
        current_state = initial_state
        visited_states = {initial_state}
        solution_path = [(Move(None), initial_state)]  # Dummy move for initial state
        move_history = []
        
        # Check if already at goal
        if is_goal_state(initial_state):
            return solution_path
        
        # Iterative solving loop
        for step in range(MAX_MOVES):
            # Generate valid moves from current state
            valid_moves = generate_valid_moves(current_state)
            
            if not valid_moves:
                # Dead end - no valid moves available
                return None
            
            # Query reasoning system for move selection
            reasoning_request = ReasoningRequest(
                current_state=current_state,
                valid_moves=valid_moves,
                visited_states=visited_states,
                move_history=move_history
            )
            
            reasoning_response = self.reasoning_client.query_reasoning_system(reasoning_request)
            
            # Apply selected move
            selected_move, next_state = valid_moves[reasoning_response.selected_move_index]
            
            # Update search state
            current_state = next_state
            visited_states.add(next_state)
            solution_path.append((selected_move, next_state))
            move_history.append(selected_move)
            
            # Save intermediate state
            self.persistence.save_state(next_state, step_number=step + 1, move=selected_move)
            
            # Check if goal reached
            if is_goal_state(next_state):
                return solution_path
        
        # Max moves exceeded
        return None


def solve_puzzle(initial_state: PuzzleState, 
                 reasoning_client: Optional[ReasoningClient] = None,
                 persistence: Optional[PersistenceManager] = None) -> Optional[List[Tuple[Move, PuzzleState]]]:
    """Convenience function to solve puzzle with default components."""
    if reasoning_client is None:
        reasoning_client = ReasoningClient()
    if persistence is None:
        persistence = PersistenceManager()
    
    solver = Solver(reasoning_client, persistence)
    return solver.solve_puzzle(initial_state)
