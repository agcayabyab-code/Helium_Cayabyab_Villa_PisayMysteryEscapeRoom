from escape_puzzle import EscapePuzzle

class CipherPuzzle(EscapePuzzle):# cipher puzzle child class
    def __init__(self):
        super().__init__("Cipher Puzzle", "PISAY")# super to initialize attributes

    def display_puzzle(self):#method to display puzzle with hint and task to do
        print("====CIPHER TERMINAL====")
        print("\nDecode the encrypted message:\nQJTBZ")
        print("\nHint: Move each letter one position\nbackward in the alphabet.")

    def check_answer(self, user_answer):# method for chcking answer, with a parameter user_answer
        if not self.get_status() and not self.is_locked_out():#condition to check if puzzle is accessible
            user_answer = user_answer.replace(" ", "").upper()#cleaning the input of all unnecessary spaces
            if self.is_correct(user_answer) == True:
                self.mark_solved()
                return True
            else:
                self.record_attempt()
                return False
        return False        