from typing import List, Optional
from puzzle_state import PuzzleState
from move import Move


def display_state(state: PuzzleState) -> None:
    print('Current puzzle state:')
    print(state)
    print()


def display_moves(moves: List[Move]) -> None:
    print('Available moves:')
    for i, move in enumerate(moves, 1):
        print(f'{i}. {move}')
    print()


def get_user_move_choice(moves: List[Move]) -> Optional[Move]:
    if not moves:
        print('No moves available.')
        return None
    while True:
        try:
            choice = input(f'Select move (1-{len(moves)}) or q to quit: ').strip()
            if choice.lower() == 'q':
                return None
            index = int(choice) - 1
            if 0 <= index < len(moves):
                return moves[index]
            else:
                print('Invalid choice, try again.')
        except ValueError:
            print('Invalid input, enter a number or q.')
