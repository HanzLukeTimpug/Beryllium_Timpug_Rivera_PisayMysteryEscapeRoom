# Laboratory Escape Room (OOP Python - Summative Assessment 2.3)

## Activity Description
This project is a text-based Python escape room simulation built using Object-Oriented Programming (OOP) principles. Players must sequentially solve three security puzzles that is a cipher Puzzle, logic Puzzle, and a code Vault to unlock the laboratory. The system tracks player progress, enforces a three-attempt security lockout, validates user inputs, and prevents players from skipping locked challenges to ensure fairness and system-wise flow.

### OOP Architecture Overview
* Abstraction: Uses Python's abc module to define EscapePuzzle as an abstract base class with @abstractmethod decorators for display_puzzle() and check_answer().
* Encapsulation: Protects sensitive state variables (__answer, __solved, __attempts) as private attributes, accessible only through controlled methods (get_status(), get_attempts(), is_correct(), mark_solved(), record_attempt(), is_locked_out()).
* Inheritance: Implements CipherPuzzle, LogicPuzzle, and CodeVault as subclasses of EscapePuzzle, utilizing super() to reuse parent attributes and methods.
* Method Overriding: Customizes display_puzzle() and check_answer() inside each subclass to handle text normalization, numeric validation, and four-digit code validation.
* Polymorphism: Processes all puzzle instances uniformly through a single run_puzzle(puzzle) function without puzzle-specific conditional logic.


## Instructions for Running the Program

### Execution Steps
1. Clone the repository:
   
   git clone - https://github.com/HanzLukeTimpug/Beryllium_Timpug_Rivera_PisayMysteryEscapeRoom.git
 
   cd - C:\Users\Hanz Timpug\Documents\Beryllium_Timpug_Rivera_PisayMysteryEscapeRoom
   
2. Run the main program:
   
   python main.py
   
   
3. Gameplay Controls:
   * Follow the on-screen four-option menu to view progress, attempt unlocked puzzles in sequence, or exit.
   * Enter your answers when prompted. Three incorrect attempts on a puzzle will trigger a security lockout.



## Individual Contributions & Reflections

### Developer 1: Hanz Luke C. Timpug
* *GitHub Username:* @HanzLukeTimpug
* *Assigned Tasks:*
  * Designed the EscapePuzzle abstract base class and implemented private attribute encapsulation.
  * Developed the [CipherPuzzle / LogicPuzzle] subclass and its overridden validation methods.
  * Created the main menu loop, sequential unlocking logic, and security lockout handling.
  * Handled branch merging, pull request reviews, and file recovery testing.
* *Reflection on OOP & GitHub Collaboration:*
  * *OOP Experience:* Using the five "OOP" characteristics, it helped us distinguish and properly used its purpose into making our code working properly and efficiently. This gave us a glimpse of the significant role that every "OOP" characteristic carries.
  * *GitHub Experience:* GitHub helped us communicate, accomplish necessary steps, and organize every progress that we made. It all complied into one repository that emphasizes on each part of the project.

### Developer 2: Shimira Gale P. Rivera
* *GitHub Username:* @sprivera
* *Assigned Tasks:*
  * Developed the [LogicPuzzle / CodeVault] subclass(es) with custom input validation.
  * Implemented the polymorphic run_puzzle(puzzle) function and victory display sequence.
  * Conducted edge-case testing for invalid inputs and lockout states.
  * Managed pull requests, code reviews, and repository documentation.
* *Reflection on OOP & GitHub Collaboration:*
  * *OOP Experience:* The Five "OOP" helped us specifically to create certain codes that show the usage of them. Additionally, it proper assessed each parts with precision and careful analyzation.
  * *GitHub Experience:* Using GitHub served as the platform that would assist us from start to end. Making our work get taken care of in GitHub that also happened to carry specific purposes that is intended on our work, hence our project.
