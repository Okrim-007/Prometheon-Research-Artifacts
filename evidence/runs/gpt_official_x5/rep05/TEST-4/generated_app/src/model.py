from typing import List

class UserInput:
    def __init__(self, text: str) -> None:
        self.text = text

class InputStorage:
    _inputs: List[UserInput] = []

    @classmethod
    def add_input(cls, user_input: UserInput) -> None:
        cls._inputs.append(user_input)

    @classmethod
    def get_all_inputs(cls) -> List[UserInput]:
        return cls._inputs.copy()
