# Welcome to the Pisay Mystery Escape Room!

## Quick Description
This game is a graded output. This activity is our Summative Assessment 2.3! 
## User Instructions
Hello User! This is the Pisay Mystery Escape Room!
Follow these steps to maximize the fun of your experience.
### 1. **Check Prerequisites:** Make sure you have **Python 3** installed on your computer.
### 2. **Download the Project:** Clone this repository to your local machine using your terminal:
'''bash
git clone [Insert Your GitHub Repository URL Here]
'''
### 3. **Navigate to the Folder:** Open your terminal or command prompt inside the 'PisayMysteryEscapeRoom' directory.
### 4. **Launch the Game:** Run the main script using:
'''bash
python main.py
'''
*(Note: use 'python3 main.py' if you are on macOS/Linux).*
### 5. **Play the Game:** Use the numbered menu ('1' to '4') to check your puzzle progress, attempt the current unlocked challange, view your incorrect attempt records, or exit the game.

## Game Rules & Mechanics
* **Sequential Progression:** You must solve the challanges in strict order: **Cipher Terminal** to **Logic Console** to **Final Security Lock**. Locked puzzles cannot be skipped.
* **Three-Strike Rule:** You are allowed a maximum of **3 incorrect attempts** per puzzle.
* **Security Lockout:** If you reach 3 wrong attempts on any puzzle, the terminal becomes permanently **SECURITY LOCKED** for the rest of the session, preventing you from escaping unless you restart the program.

## Project Structure & OOP Architecture
This program demonstrates the five core pillars of Object-Oriented Programming:

* **'escape_puzzle.py'** - Defines the abstract base class 'EscapePuzzle' using Python's 'abc' module (**Abstraction**) and protects internal puzzle data like answers and attempt counts using private attributes and getter and setter methods (**Encapsulation**).
* **'cipher_puzzle.py'** - Contains the 'CipherPuzzle' child class (**Inheritance**), which costumizes the display and string-checking logic (**Method Overriding**).
* **'logic_puzzle.py'** - Contains the 'LogicPuzzle' child class (**Inheritance**), which overrides answer validation to safely handle integer inputs and invalid text without crashing (**Method Overriding**).
* **'code_vault.py'** - Contains the 'CodeVault' child class (**Inheritance**), which overrides answer validation to enforce a strict 4-digit code based on clues from previous puzzles (**Method Overriding**).
* **'game_system.py'** - Initializes the puzzle objects and processes all three distinct puzzle types through a single unified 'run_puzzle()' function (**Polymorphism**).
* **'main.py'** - Runs the interactive command-line menu loop.

## Developers & Contributions
* **Section:** 9-Helium
* **Developer A - Cayabyag, Andy: Made Parent Class, Logic Puzzle, Cipher Puzzle, and the repository, aswell as feature puzzle classes branch** 
* **Developer B - Villa, Krisha Therese: Made Code Vault, Game system and Main, as well at feature escape system branch** 
