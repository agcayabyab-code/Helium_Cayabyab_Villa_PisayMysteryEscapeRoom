import escape_puzzle

class CipherPuzzle(escape_puzzle.EscapePuzzle):
    def __init__(self, puzzle_name, answer):
        super().__init__(puzzle_name, answer)

    def display_puzzle(self):
        print("====CIPHER TERMINAL====")
        print("\nDecode the encrypted message:\nQJTBZ")
        print("\nHint: Move each letter one position\nbackward in the alphabet.")

    def check_answer(self, user_answer):
        if self.__solved == False:
            user_answer = user_answer.replace(" ", "")
            try:
                user_answer = int(user_answer)
            except ValueError:
                super().record_attempt
            if user_answer == self.__answer():
                self.mark_solved()
                return True
            else:
                self.record_attempt()
                return False


            
            