"""Interface to external LLM-based reasoning system via HTTP."""
import json
import urllib.request
import urllib.error
from src.puzzle_state import PuzzleState, Move
from src.config import REASONER_API_URL


def format_state_prompt(state: PuzzleState, valid_moves: list[Move], history: list[PuzzleState]) -> str:
    """Format the current state into a prompt for the external reasoner."""
    prompt = f"""Current puzzle state:
- Farmer: {state.farmer} bank
- Wolf: {state.wolf} bank
- Goat: {state.goat} bank
- Cabbage: {state.cabbage} bank

Goal: Get all entities to the right bank.

Valid moves from current state:
"""
    for i, move in enumerate(valid_moves, 1):
        prompt += f"{i}. {move}\n"
    
    prompt += "\nSelect the best move number (1-" + str(len(valid_moves)) + ") to progress toward the goal."
    return prompt


def parse_reasoner_response(response_text: str, num_moves: int) -> int | None:
    """Parse the reasoner's response to extract the selected move index."""
    try:
        data = json.loads(response_text)
        if "move" in data:
            move_idx = int(data["move"])
            if 1 <= move_idx <= num_moves:
                return move_idx - 1
    except (json.JSONDecodeError, ValueError, KeyError):
        pass
    
    # Try to extract a number from the text
    for word in response_text.split():
        try:
            num = int(word)
            if 1 <= num <= num_moves:
                return num - 1
        except ValueError:
            continue
    
    return None


def query_reasoner(state: PuzzleState, valid_moves: list[Move], history: list[PuzzleState]) -> int | None:
    """Query the external reasoner and return the selected move index."""
    prompt = format_state_prompt(state, valid_moves, history)
    
    try:
        request_data = json.dumps({"prompt": prompt}).encode("utf-8")
        req = urllib.request.Request(
            REASONER_API_URL,
            data=request_data,
            headers={"Content-Type": "application/json"}
        )
        
        with urllib.request.urlopen(req, timeout=30) as response:
            response_text = response.read().decode("utf-8")
            return parse_reasoner_response(response_text, len(valid_moves))
    
    except (urllib.error.URLError, urllib.error.HTTPError, TimeoutError) as e:
        print(f"Error querying reasoner: {e}")
        return None
