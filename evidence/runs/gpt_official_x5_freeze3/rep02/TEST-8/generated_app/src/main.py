from puzzle_state import PuzzleState
from move import Move
from reasoning_interface import ReasoningRequest, send_reasoning_request
from persistence import MovesHistory
from ui import display_state, display_moves, get_user_move_choice


def generate_valid_moves(state: PuzzleState) -> list[Move]:
    moves = []
    source_bank = state.left_bank if state.boat_position == 'left' else state.right_bank
    source_name = state.boat_position
    dest_name = 'right' if source_name == 'left' else 'left'

    # Farmer alone
    try:
        new_state = state.move('farmer')
        moves.append(Move('farmer', source_name, dest_name))
    except Exception:
        pass

    # Farmer with each item
    for item in source_bank:
        if item == 'farmer':
            continue
        try:
            new_state = state.move(item)
            moves.append(Move(item, source_name, dest_name))
        except Exception:
            continue

    return moves


def main():
    # Initial puzzle state
    initial_left = {'wolf', 'goat', 'cabbage', 'farmer'}
    initial_right = set()
    state = PuzzleState(initial_left, initial_right, 'left')

    history = MovesHistory()

    print('Welcome to the classic river crossing puzzle!')

    while True:
        display_state(state)

        if state.is_goal():
            print('Congratulations! You solved the puzzle.')
            break

        moves = generate_valid_moves(state)
        display_moves(moves)

        # Ask user for move or get suggestion from reasoning
        user_move = get_user_move_choice(moves)
        if user_move is None:
            print('Exiting the game.')
            break

        # Apply move
        try:
            new_state = state.move(user_move.item)
        except Exception as e:
            print(f'Invalid move: {e}')
            continue

        # Log move
        history.log_move(user_move)

        state = new_state

        # Optionally, get reasoning suggestion for next move
        request = ReasoningRequest(state)
        response = send_reasoning_request(request)
        if response.next_move:
            print(f'Reasoning suggests: {response.next_move}')
        else:
            print('Reasoning has no suggestion.')


if __name__ == '__main__':
    main()
