from escape_puzzle import EscapePuzzle

class CipherPuzzle(EscapePuzzle):
    def __init__(self):
        super().__init__("Cipher Puzzle", "PISAY")

    def display_puzzle(self):
        print("====CIPHER TERMINAL====")
        print("\nDecode the encrypted message:\nQJTBZ")
        print("\nHint: Move each letter one position\nbackward in the alphabet.")

    def check_answer(self, user_answer):
        if not self.get_status() and not self.is_locked_out():
            user_answer = user_answer.replace(" ", "").upper()
            if self.is_correct(user_answer) == True:
                self.mark_solved()
                return True
            else:
                self.record_attempt()
                return False
        return False



            
            