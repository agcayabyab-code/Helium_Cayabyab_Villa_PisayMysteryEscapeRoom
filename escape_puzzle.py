from abc import ABC, abstractmethod

class EscapePuzzle(ABC):#escape puzzle base class
    def __init__(self, puzzle_name, answer):
        self.puzzle_name = puzzle_name
        self.__answer = answer
        self.__solved  = False
        self.__attempts = 0

    def get_status(self):#method to return if solved or not
        return self.__solved

    def get_attempts(self):#method to show attempts taken
        return self.__attempts

    def is_correct(self, user_answer):#method for comparing both answers
        return user_answer == self.__answer

    def mark_solved(self):#mark puzzle as solved
        self.__solved = True

    def record_attempt(self):#add up attempts
        if self.__attempts < 3:
            self.__attempts += 1

    def is_locked_out(self):#checking if puzzle attempts are 3
        if self.__attempts == 3:
            return True
        else:
            return False

    @abstractmethod
    def display_puzzle(self):#abstract method
        pass

    @abstractmethod
    def check_answer(self, user_answer):#absttract method
        pass

    

    
