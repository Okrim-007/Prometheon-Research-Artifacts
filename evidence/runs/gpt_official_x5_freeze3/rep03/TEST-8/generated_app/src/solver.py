from src.puzzle_state import PuzzleState
from src.move import Move
from src.solution_sequence import SolutionSequence
from src.reasoning_client import ReasoningClient
from src.persistence import save_state, load_state
from src.ui import display_state, display_move, display_solution


def solve_puzzle() -> None:
    # Load previous state if any
    state, solution = load_state()

    if state is None or solution is None:
        # Initialize puzzle with classic items on left bank
        initial_items = {'fox', 'goose', 'grain'}
        state = PuzzleState(left_bank=initial_items, right_bank=set(), boat_on_left=True)
        solution = SolutionSequence()

    reasoning_client = ReasoningClient()

    display_state(state)

    while not state.is_completed():
        move = reasoning_client.get_next_move(state)
        if move is None:
            print('No valid moves returned by reasoning client. Puzzle may be unsolvable or completed.')
            break

        try:
            new_state = state.apply_move(move)
        except ValueError as e:
            print(f'Invalid move suggested by reasoning client: {e}')
            break

        solution.add_move(move)
        state = new_state

        display_move(move)
        display_state(state)

        save_state(state, solution)

    if state.is_completed():
        print('Puzzle solved!')
        display_solution(solution)
    else:
        print('Puzzle not solved.')


if __name__ == '__main__':
    solve_puzzle()
