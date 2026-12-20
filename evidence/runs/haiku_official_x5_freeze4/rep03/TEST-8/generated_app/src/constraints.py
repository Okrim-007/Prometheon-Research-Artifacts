from typing import List
from src.puzzle_state import PuzzleState

class ConstraintRule:
    def __init__(self, name: str, description: str):
        self.name = name
        self.description = description
    
    def validate(self, state: PuzzleState) -> bool:
        raise NotImplementedError

class WolfGoatConstraint(ConstraintRule):
    def __init__(self):
        super().__init__('wolf_goat', 'Wolf and goat cannot be alone together')
    
    def validate(self, state: PuzzleState) -> bool:
        if 'wolf' in state.left_bank and 'goat' in state.left_bank:
            if state.boat_location != 'left':
                return False
        if 'wolf' in state.right_bank and 'goat' in state.right_bank:
            if state.boat_location != 'right':
                return False
        return True

class GoatCabbageConstraint(ConstraintRule):
    def __init__(self):
        super().__init__('goat_cabbage', 'Goat and cabbage cannot be alone together')
    
    def validate(self, state: PuzzleState) -> bool:
        if 'goat' in state.left_bank and 'cabbage' in state.left_bank:
            if state.boat_location != 'left':
                return False
        if 'goat' in state.right_bank and 'cabbage' in state.right_bank:
            if state.boat_location != 'right':
                return False
        return True

class BoatCapacityConstraint(ConstraintRule):
    def __init__(self, capacity: int = 2):
        super().__init__('boat_capacity', f'Boat capacity is {capacity}')
        self.capacity = capacity
    
    def validate(self, state: PuzzleState) -> bool:
        return True

def get_all_constraints() -> List[ConstraintRule]:
    return [
        WolfGoatConstraint(),
        GoatCabbageConstraint(),
        BoatCapacityConstraint()
    ]

def validate_state(state: PuzzleState) -> bool:
    constraints = get_all_constraints()
    for constraint in constraints:
        if not constraint.validate(state):
            return False
    return True
