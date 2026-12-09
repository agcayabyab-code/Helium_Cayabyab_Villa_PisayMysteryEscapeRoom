from escape_puzzle import EscapePuzzle

class LogicPuzzle(EscapePuzzle):#child class logic puzzle
    def __init__(self):
        super().__init__("Logic Console", 15)# using super to initialize attributes

    def display_puzzle(self):#show puzzle with task and hint
        print("====LOGIC CONSOLE====")
        print("\nA security code is multiplied by 3,\nthen increased by 12.\nThe result is 57.")
        print("\nWhat is the original Security code?")

    def check_answer(self, user_answer):
        if not self.get_status() and not self.is_locked_out():# condition to check if puzzle is accessible
            try:# try except block for checking if input is an integer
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

    