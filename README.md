This Python program demonstrates object-oriented programming (OOP) concepts including classes, inheritance, encapsulation, and polymorphism. It features a base Superhero class with derived classes (FlyingHero, SpeedsterHero, TeleportingHero) that showcase different movement behaviors, fulfilling two assignments:Designing a custom class with attributes, methods, and inheritance.
Implementing polymorphism with a shared move() method that behaves differently for each hero type.

FeaturesBase Class (Superhero): Defines core attributes (name, power_level, city, is_active) and methods (display_info, toggle_status, move).
Derived Classes: FlyingHero: Moves by flying with a specified speed.
SpeedsterHero: Moves by running with a specified speed.
TeleportingHero: Moves by teleporting with a specified range.

Polymorphism: Each hero type implements a unique move() method.
Encapsulation: Uses protected attributes (e.g., _name) and a property getter for controlled access.
Sample Program: Creates instances of different heroes and demonstrates their functionality.

PrerequisitesPython 3.x: Ensure Python is installed on your system. You can download it from python.org.
No external libraries are required.

SetupClone or Download the Code:Save the provided Python code in a file named superhero.py.

Verify Python Installation:Open a terminal or command prompt.
Run python --version or python3 --version to confirm Python 3.x is installed.

Prepare the Environment:Ensure you have a text editor (e.g., VS Code, PyCharm, or Notepad) or an IDE to edit/run the code.
Place superhero.py in a directory where you want to run the program.

How to RunNavigate to the Directory:Open a terminal and navigate to the folder containing superhero.py using:bash

cd path/to/your/directory

Execute the Program:Run the script using:bash

python superhero.py

orbash

python3 superhero.py

This will execute the main() function, which creates three superhero instances and demonstrates their attributes and methods.

Expected Output:The program will print details for each superhero, their movement style, and their updated status after toggling. Example:
```
Superhero Database:Iron Man | Power Level: 90 | City: New York | Active: True
Iron Man is flying at 500 mph! 
Iron Man is now retired!The Flash | Power Level: 85 | City: Central City | Active: True
The Flash is running at 1000 mph! 
The Flash is now retired!Nightcrawler | Power Level: 75 | City: Munich | Active: True
Nightcrawler teleports up to 10 miles instantly! 
Nightcrawler is now retired!

Code Structuresuperhero.py:Superhero Class: Base class with core attributes and methods.
FlyingHero Class: Inherits from Superhero, adds flight_speed, and overrides move().
SpeedsterHero Class: Inherits from Superhero, adds run_speed, and overrides move().
TeleportingHero Class: Inherits from Superhero, adds teleport_range, and overrides move().
main() Function: Creates hero instances and demonstrates functionality.

CustomizationYou can modify the code to:Add New Heroes: Create new classes that inherit from Superhero with unique move() implementations.
Change Attributes: Adjust power_level, city, or movement-specific attributes (e.g., flight_speed).
Extend Methods: Add new methods to the Superhero class, such as attack() or heal().
Change Theme: Replace superheroes with animals, vehicles, or other entities by modifying class names and move() behaviors.

Example: To create a new hero type, add a class like:python

class SwimmingHero(Superhero):
    def __init__(self, name, power_level, city, swim_speed):
        super().__init__(name, power_level, city)
        self.swim_speed = swim_speed

    def move(self):
        return f"{self._name} is swimming at {self.swim_speed} mph! 🏊"

Then, instantiate it in main():python

aquaman = SwimmingHero("Aquaman", 80, "Atlantis", 200)
heroes.append(aquaman)

NotesThe program uses protected attributes (e.g., _name) to demonstrate encapsulation, with a getter for name.
The move() method is overridden in each child class to showcase polymorphism.
The code is lightweight and runs without external dependencies.

TroubleshootingPython Not Found: Ensure Python is installed and added to your system's PATH.
Syntax Errors: Verify you're using Python 3.x, as the code uses features like f-strings.
File Not Found: Confirm superhero.py is in the correct directory when running the command.

LicenseThis project is for educational purposes and is not licensed for commercial use.

