import anthropic
import os
import sys

def solve_wolf_goat_cabbage():
    api_key = os.environ.get('ANTHROPIC_API_KEY')
    if not api_key:
        print('Error: ANTHROPIC_API_KEY environment variable not set')
        sys.exit(1)
    
    client = anthropic.Anthropic(api_key=api_key)
    
    puzzle_prompt = """Solve the classic wolf, goat, and cabbage puzzle:

A farmer needs to transport a wolf, a goat, and a cabbage across a river.
The boat can only carry the farmer and one item at a time.
If left alone together:
- The wolf will eat the goat
- The goat will eat the cabbage

Provide a step-by-step solution showing:
1. What the farmer takes across each trip
2. The state on each bank after each trip
3. Verification that no forbidden combinations are left alone

Format your response as a clear numbered list of moves."""
    
    print('Solving the Wolf, Goat, and Cabbage puzzle using Claude...')
    print('=' * 70)
    print()
    
    message = client.messages.create(
        model='claude-3-5-sonnet-20241022',
        max_tokens=2000,
        messages=[
            {'role': 'user', 'content': puzzle_prompt}
        ]
    )
    
    solution = message.content[0].text
    print(solution)
    print()
    print('=' * 70)
    print('Puzzle solved successfully!')

if __name__ == '__main__':
    solve_wolf_goat_cabbage()
