# STEP 8
from cipher_puzzle import CipherPuzzle
from logic_puzzle import LogicPuzzle
from code_vault import CodeVault

escape_puzzles = [
    CipherPuzzle(),
    LogicPuzzle(),
    CodeVault()
]

# STEP 9
def run_puzzle():
    puzzle = get_current_puzzle()
    if not puzzle:
        print("All puzzles solved!")
        return

    puzzle.display_puzzle()
    user_answer = input("Enter your answer: ")

    if puzzle.check_answer(user_answer):
        print("Correct! You've solved the puzzle.")
        return True

    else:
        print("Incorrect answer. Please try again.")
        return False

#   STEP 10
def get_current_puzzle():
    for puzzle in escape_puzzles:
        if not puzzle.solved:
            return puzzle
    return None

# STEP 11
def view_progress():
    print("\n===== ESCAPE PUZZLE PROGRESS =====")
    for index, puzzle in enumerate(escape_puzzles, start=1):
        status = "SOLVED" if puzzle.solved else "UNSOLVED"
        print(f"{index}. {puzzle.name}: {status}")
    print("==================================\n")

# STEP 12
def view_attempts():
    print("\n===== ATTEMPTS PER PUZZLE =====")
    for index, puzzle in enumerate(escape_puzzles, start=1):
        print(f"{puzzle.name}: {puzzle.attempts}")
    print("================================\n")

# STEP 13
def solve_current_puzzle():
    puzzle = get_current_puzzle()
    if puzzle is None:
        print("All puzzles solved!")
        return
    else:
        run_puzzle(puzzle)