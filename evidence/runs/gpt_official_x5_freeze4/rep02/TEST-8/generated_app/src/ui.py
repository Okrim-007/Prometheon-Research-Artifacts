from typing import Optional
from src.models import PuzzleState, Move

def display_puzzle_state(state: PuzzleState) -> None:
    print('Current Puzzle State:')
    for row in state.board:
        print(' '.join(str(x) if x != 0 else '.' for x in row))
    print()

def prompt_user_move(valid_moves: list[Move]) -> Optional[Move]:
    if not valid_moves:
        print('No valid moves available.')
        return None
    print('Valid moves:')
    for i, move in enumerate(valid_moves, 1):
        print(f'{i}: from {move.from_pos} to {move.to_pos}')
    while True:
        choice = input(f'Select move (1-{len(valid_moves)}) or q to quit: ').strip()
        if choice.lower() == 'q':
            return None
        if choice.isdigit():
            idx = int(choice)
            if 1 <= idx <= len(valid_moves):
                return valid_moves[idx - 1]
        print('Invalid input, please try again.')

def display_success() -> None:
    print('Congratulations! Puzzle solved!')
