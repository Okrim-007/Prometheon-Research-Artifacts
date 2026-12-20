from puzzle_state import PuzzleState
from move import Move
from reasoning_client import send_reasoning_request
from persistence import save_state, load_state, log_move
from ui import display_state, prompt_move_selection, display_solution
from typing import List


def main() -> None:
    # Initialize puzzle state
    initial_left = {'wolf', 'goat', 'cabbage'}
    initial_right = set()
    boat_position = 'left'

    state = PuzzleState(left_bank=initial_left, right_bank=initial_right, boat_position=boat_position)
    save_state(state)

    solution_moves: List[Move] = []

    while not state.is_goal():
        display_state(state)

        # Send current state to reasoning client
        request = send_reasoning_request.__annotations__.get('request')
        response = send_reasoning_request(ReasoningRequest(state))

        if not response.moves:
            print('No valid moves found by reasoning system. Puzzle unsolvable from current state.')
            break

        # Prompt user to select move from reasoning response
        move = prompt_move_selection(response.moves)
        if move is None:
            print('No move selected, exiting.')
            break

        # Apply move to state
        state = apply_move(state, move)

        # Save state and log move
        save_state(state)
        log_move(move)

        solution_moves.append(move)

    if state.is_goal():
        display_state(state)
        display_solution(solution_moves)


def apply_move(state: PuzzleState, move: Move) -> PuzzleState:
    new_left = set(state.left_bank)
    new_right = set(state.right_bank)

    if move.item is not None:
        if move.from_bank == 'left':
            new_left.remove(move.item)
            new_right.add(move.item)
        else:
            new_right.remove(move.item)
            new_left.add(move.item)

    new_boat_position = move.to_bank

    return PuzzleState(left_bank=new_left, right_bank=new_right, boat_position=new_boat_position)


# Import ReasoningRequest here to avoid circular import issues
from reasoning_models import ReasoningRequest

if __name__ == '__main__':
    main()
