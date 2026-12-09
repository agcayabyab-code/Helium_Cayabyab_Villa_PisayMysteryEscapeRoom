from escape_puzzle import EscapePuzzle

class CodeVault(EscapePuzzle):
    def __init__(self):
        # Initialize the final vault puzzle with its title and correct 4-digit code
        super().__init__("Final Security Lock", "5152")

    def display_puzzle(self):
        # show the instructions and clues needed to figure out the 4-digit code
        print("\n===== FINAL SECURITY LOCK =====")
        print("Combine the following clues:")
        print("1. Number of letters in the decoded")
        print("   message from Puzzle 1.")
        print("2. Original security code from Puzzle 2.")
        print("3. Number of puzzles before this vault.")
        print("Enter the final four-digit code.")

    def check_answer(self, user_answer):
        # Prevent answering if the puzzle is already solved or permanently locked out
        if self.get_status() or self.is_locked_out():
            return False

        # clean up spaces from the player's input
        user_answer = user_answer.strip().replace(" ", "")

        # Reject the answer immediately if it is not a 4-digit number
        if len(user_answer) != 4 or not user_answer.isdigit():
            self.record_attempt()
            return False

        # Check if the entered code matches the correct solution
        if self.is_correct(user_answer):
            self.mark_solved()
            return True
        else:
            # Record a failed attempt if the code is wrong
            self.record_attempt()
            return False