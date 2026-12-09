# STEP 14
from game_system import get_current_puzzle, view_progress, view_attempts, solve_current_puzzle

def main():
    while True:
        print("\n===== ESCAPE PUZZLE GAME MENU =====")
        print("1. View Puzzle Progress")
        print("2. Solve Current Puzzle")
        print("3. View Incorrect Attempts")
        print("4. Exit Game")
        choice = input("Enter your choice: ")

        if choice == "1":
            solve_current_puzzle()
        elif choice == "2":
            view_progress()
        elif choice == "3":
            view_attempts()
        elif choice == "4":
            print("Exiting the game. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()