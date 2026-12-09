from escape_puzzle import EscapePuzzle

class CodeVault(EscapePuzzle):
    def __init__(self, code="5152"):
        super().__init__("Final Security Lock", code)

    def display_puzzle(self):
        print("===== FINAL SECURITY LOCK =====")
        print("\nCombine the following clues:")
        print("\n1. Number of letters in the decoded message from Puzzle 1.")
        print("\n2. Original security code from Puzzle 2.")
        print("\n3. Number of puzzles before this vault.")
        print("\nEnter the final four-digit code.")

    def check_answer(self, user_answer):
        correct_code = str(user_answer).strip()

        if len(user_answer) != 4 or not user_answer.isdigit():
            print("Invalid input. Please enter a four-digit code.")
            self.record_attempt()
            return False

        if correct_code == user_answer:
            self.mark_solved()
            return True

        else:
            self.record_attempt()
            return False

