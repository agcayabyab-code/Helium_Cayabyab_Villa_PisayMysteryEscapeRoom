from escape_puzzle import EscapePuzzle

class LogicPuzzle(EscapePuzzle):
    def __init__(self):
        super().__init__("Logic Console", 15)

    def display_puzzle(self):
        print("====LOGIC CONSOLE====")
        print("\nA security code is multiplied by 3,\nthen increased by 12.\nThe result is 57.")
        print("\nWhat is the original Security code?")

    def check_answer(self, user_answer):
        if not self.get_status() and not self.is_locked_out():
            try:
                user_answer = int(str(user_answer).replace(" ", ""))
            except ValueError:
                self.record_attempt()
                return False
            if self.is_correct(user_answer):
                self.mark_solved()
                return True
            else:
                self.record_attempt()
                return False
        return False

    