import sys
import time
from src.ui import display_menu, get_puzzle_input, display_puzzle, display_solution, get_user_choice
from src.solver import solve
from src.persistence import Database

def main():
    db = Database('sudoku.db')
    
    while True:
        choice = display_menu()
        
        if choice == '1':
            grid = get_puzzle_input()
            if grid is None:
                print('Invalid puzzle format. Please try again.')
                continue
            
            display_puzzle(grid)
            
            print('\nSolving...')
            start_time = time.time()
            solution, steps = solve(grid)
            duration = time.time() - start_time
            
            if solution:
                display_solution(solution, steps)
                puzzle_id = db.save_puzzle(grid)
                db.save_session(puzzle_id, solution, steps, duration)
                print(f'\nSolution saved (Puzzle ID: {puzzle_id})')
            else:
                print('No solution found for this puzzle.')
        
        elif choice == '2':
            history = db.get_history(10)
            if history:
                print('\n=== Recent Solve History ===')
                for session in history:
                    print(f'Session {session[0]}: Puzzle {session[1]}, {session[2]} steps, {session[3]:.2f}s')
            else:
                print('No history found.')
        
        elif choice == '3':
            print('Goodbye!')
            break
        
        else:
            print('Invalid choice. Please try again.')

if __name__ == '__main__':
    main()
