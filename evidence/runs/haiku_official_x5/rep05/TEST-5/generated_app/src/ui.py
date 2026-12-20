from src.utils import grid_to_string, parse_grid_string
from src.solver import solve
from src.persistence import Database
import time

def display_menu():
    print('\n=== Sudoku Solver ===')
    print('1. Solve a new puzzle')
    print('2. View solve history')
    print('3. Exit')
    return input('Choose an option: ').strip()

def get_puzzle_input():
    print('\nEnter a 9x9 Sudoku puzzle (0 for empty cells):')
    print('Example format: 530070000 600195000 098000060 800060003 400803001 700020006 060000280 000419005 000080079')
    puzzle_str = input('Enter puzzle (9 lines of 9 digits or single line): ').strip()
    
    if len(puzzle_str.replace(' ', '')) == 81:
        if '\n' not in puzzle_str and len(puzzle_str) == 81:
            grid = []
            for i in range(9):
                row = [int(puzzle_str[i*9 + j]) for j in range(9)]
                grid.append(row)
            return grid
        else:
            return parse_grid_string(puzzle_str)
    return None

def display_puzzle(grid):
    print('\nPuzzle:')
    print(grid_to_string(grid))

def display_solution(grid, steps):
    print('\nSolution:')
    print(grid_to_string(grid))
    print(f'\nSteps taken: {steps}')

def get_user_choice(prompt):
    return input(prompt).strip().lower()
