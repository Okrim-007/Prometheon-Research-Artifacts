import sys
from src.sudoku_puzzle import SudokuPuzzle
from src.solver import solve_sudoku
from src.persistence import load_puzzle, save_puzzle


def main() -> None:
    args = sys.argv[1:]
    if not args:
        print("Usage: python cli.py <puzzle_file> [--solve] [--save <output_file>]")
        return

    puzzle_file = args[0]
    solve_flag = '--solve' in args
    save_index = None
    if '--save' in args:
        try:
            save_index = args.index('--save') + 1
            output_file = args[save_index]
        except IndexError:
            print("Error: --save option requires a filename")
            return
    else:
        output_file = None

    try:
        puzzle = load_puzzle(puzzle_file)
    except Exception as e:
        print(f"Failed to load puzzle from {puzzle_file}: {e}")
        return

    print("Loaded puzzle:")
    print(puzzle)

    if solve_flag:
        result = solve_sudoku(puzzle)
        if result.solved:
            print("\nSolved puzzle:")
            print(result.puzzle)
            if output_file:
                try:
                    save_puzzle(result.puzzle, output_file)
                    print(f"Solved puzzle saved to {output_file}")
                except Exception as e:
                    print(f"Failed to save solved puzzle: {e}")
        else:
            print("No solution found for the puzzle.")
    else:
        print("Use --solve to solve the puzzle.")


if __name__ == "__main__":
    main()
