# STEP 14
from game_system import get_current_puzzle, run_puzzle, view_progress, view_attempts, solve_current_puzzle

def main():
    while True:
        print("\n===== ESCAPE PUZZLE GAME MENU =====")
        print("1. View Puzzle Progress")
        print("2. Solve Current Puzzle")
        print("3. View Incorrect Attempts")
        print("4. Exit Game")
        choice = input("Enter your choice: ")

        if choice == "1":
            view_progress()
        elif choice == "2":
            solve_current_puzzle()
            if get_current_puzzle() is None:
                print("\nYou unlocked every room and escaped! Thanks for playing!")
        elif choice == "3":
            view_attempts()
        elif choice == "4":
            print("Exiting the game. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()