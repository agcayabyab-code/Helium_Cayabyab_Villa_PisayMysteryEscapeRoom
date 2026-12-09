from cipher_puzzle import CipherPuzzle
from logic_puzzle import LogicPuzzle
from code_vault import CodeVault


# Create puzzle objects
cipher_terminal = CipherPuzzle()
logic_console = LogicPuzzle()
final_vault = CodeVault()

# Store puzzles in the correct order
escape_puzzles = [
    cipher_terminal,
    logic_console,
    final_vault
]


def run_puzzle(puzzle):
    # Display the puzzle instructions and clues
    puzzle.display_puzzle()

    user_answer = input("\nEnter your answer: ")

    # Check the user's answer and get the result (True for correct, False for incorrect)
    result = puzzle.check_answer(user_answer)

    if result:
        print("\nCorrect answer!")
        print(puzzle.puzzle_name, "has been solved!")
    else:
        if puzzle.is_locked_out():
            print("\nSECURITY WARNING!")
            print("Maximum incorrect attempts reached.")
            print("This puzzle is now permanently locked.")
        elif puzzle.get_status():
            print("\nThis puzzle has already been solved.")
        else:
            remaining = 3 - puzzle.get_attempts()

            print("\nIncorrect answer!")
            print("Incorrect attempts:",
                  puzzle.get_attempts())
            print("Remaining attempts:", remaining)

    return result


def get_current_puzzle():

    for puzzle in escape_puzzles:
        if not puzzle.get_status():
            return puzzle

    return None


def view_progress():

    print("\n===== PUZZLE PROGRESS =====")

    found_unsolved = False

    for index, puzzle in enumerate(escape_puzzles, start=1):

        if puzzle.get_status():
            status = "SOLVED"

        elif not found_unsolved:
            found_unsolved = True

            if puzzle.is_locked_out():
                status = "SECURITY LOCKED"
            else:
                status = "AVAILABLE"

        else:
            status = "LOCKED"

        print(f"{index}. {puzzle.puzzle_name} - {status}")


def view_attempts():

    print("\n===== INCORRECT ATTEMPTS =====")

    total_attempts = 0

    for puzzle in escape_puzzles:

        attempts = puzzle.get_attempts()

        print(f"{puzzle.puzzle_name}: {attempts}")

        total_attempts += attempts

    print("----------------------------")
    print("Total Incorrect Attempts:", total_attempts)


def solve_current_puzzle():

    puzzle = get_current_puzzle()

    if puzzle is None:
        print("\n====================================")
        print("        ESCAPE SUCCESSFUL!")
        print(" You have unlocked the laboratory!")
        print("====================================")
        return

    if puzzle.is_locked_out():
        print("\nSECURITY WARNING!")
        print("This puzzle is permanently locked.")
        print("You cannot proceed to the next puzzle.")
        return

    result = run_puzzle(puzzle)

    if result:

        next_puzzle = get_current_puzzle()

        if next_puzzle is None:
            print("\n====================================")
            print("        ESCAPE SUCCESSFUL!")
            print(" You have unlocked the laboratory!")
            print("====================================")
        else:
            print("\nThe next puzzle is now available!")
            print("Next:", next_puzzle.puzzle_name)

    else:
        if not puzzle.is_locked_out():
            print("\nYou may return to the main menu.")