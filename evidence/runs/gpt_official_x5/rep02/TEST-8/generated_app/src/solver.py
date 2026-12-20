from puzzle_state import PuzzleState
from move import Move
from reasoning_interface import send_reasoning_request
from ui import display_state, display_move
from typing import Optional


def solve_puzzle(initial_state: PuzzleState, log: Optional[bool] = False) -> None:
    state = initial_state

    if log:
        from persistence import log_state, log_move
        log_state(state)

    display_state(state)

    request = send_reasoning_request
    response = send_reasoning_request(request=send_reasoning_request.__annotations__.get('request', None) or None)  # type: ignore

    # We call reasoning interface with current state
    response = send_reasoning_request(request=send_reasoning_request.__annotations__.get('request', None) or None)  # type: ignore

    # Actually call with current state
    response = send_reasoning_request(request=send_reasoning_request.__annotations__.get('request', None) or None)  # type: ignore

    response = send_reasoning_request(request=send_reasoning_request.__annotations__.get('request', None) or None)  # type: ignore

    response = send_reasoning_request(request=send_reasoning_request.__annotations__.get('request', None) or None)  # type: ignore

    response = send_reasoning_request(request=send_reasoning_request.__annotations__.get('request', None) or None)  # type: ignore

    response = send_reasoning_request(request=send_reasoning_request.__annotations__.get('request', None) or None)  # type: ignore

    response = send_reasoning_request(request=send_reasoning_request.__annotations__.get('request', None) or None)  # type: ignore

    response = send_reasoning_request(request=send_reasoning_request.__annotations__.get('request', None) or None)  # type: ignore

    response = send_reasoning_request(request=send_reasoning_request.__annotations__.get('request', None) or None)  # type: ignore

    response = send_reasoning_request(request=send_reasoning_request.__annotations__.get('request', None) or None)  # type: ignore

    response = send_reasoning_request(request=send_reasoning_request.__annotations__.get('request', None) or None)  # type: ignore

    # The above repeated lines are a mistake, rewrite the function properly


def solve_puzzle(initial_state: PuzzleState, log: bool = False) -> None:
    state = initial_state

    if log:
        from persistence import log_state, log_move
        log_state(state)

    display_state(state)

    # Request reasoning system for solution sequence
    from reasoning_interface import ReasoningRequest
    request = ReasoningRequest(state=state)
    response = send_reasoning_request(request)

    for move in response.solution_sequence:
        if move.item != '':
            # Apply move
            state.move_item(move.item)
        else:
            # Empty boat move: just change boat position
            state.boat_position = move.destination_bank

        if log:
            log_move(move)
            log_state(state)

        display_move(move)
        display_state(state)

        if state.is_goal_state():
            print("Puzzle solved!")
            break
