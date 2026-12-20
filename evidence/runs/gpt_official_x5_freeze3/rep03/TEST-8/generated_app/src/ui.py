from src.puzzle_state import PuzzleState
from src.move import Move
from src.solution_sequence import SolutionSequence


def display_state(state: PuzzleState) -> None:
    print('Current Puzzle State:')
    print(f'  Left bank: {sorted(state.left_bank)}')
    print(f'  Right bank: {sorted(state.right_bank)}')
    print(f'  Boat is on the {"left" if state.boat_on_left else "right"} bank')
    print()


def display_move(move: Move) -> None:
    print(f'Move: {move.item} from {move.source} to {move.destination}')


def display_solution(solution: SolutionSequence) -> None:
    print('Solution sequence:')
    for i, move in enumerate(solution.moves, 1):
        print(f'  Step {i}: {move.item} from {move.source} to {move.destination}')
    print(f'Total moves: {len(solution)}')
