# Assignment 1: Design a Superhero Class with Inheritance
class Superhero:
    def __init__(self, name, power_level, city):
        self._name = name           # Encapsulation with protected attribute
        self._power_level = power_level
        self._city = city
        self._is_active = True

    # Getter for encapsulation
    @property
    def name(self):
        return self._name

    # Method to display hero info
    def display_info(self):
        return f"{self._name} | Power Level: {self._power_level} | City: {self._city} | Active: {self._is_active}"

    # Method to toggle active status
    def toggle_status(self):
        self._is_active = not self._is_active
        return f"{self._name} is now {'active' if self._is_active else 'retired'}!"

    # Abstract-like method for polymorphism (to be overridden)
    def move(self):
        pass

# Assignment 2: Polymorphism with Inherited Classes
class FlyingHero(Superhero):
    def __init__(self, name, power_level, city, flight_speed):
        super().__init__(name, power_level, city)
        self.flight_speed = flight_speed

    def move(self):
        return f"{self._name} is flying at {self.flight_speed} mph! ✈️"

class SpeedsterHero(Superhero):
    def __init__(self, name, power_level, city, run_speed):
        super().__init__(name, power_level, city)
        self.run_speed = run_speed

    def move(self):
        return f"{self._name} is running at {self.run_speed} mph! 🏃"

class TeleportingHero(Superhero):
    def __init__(self, name, power_level, city, teleport_range):
        super().__init__(name, power_level, city)
        self.teleport_range = teleport_range

    def move(self):
        return f"{self._name} teleports up to {self.teleport_range} miles instantly! 🌌"

# Testing the classes
def main():
    # Create superhero instances
    iron_man = FlyingHero("Iron Man", 90, "New York", 500)
    flash = SpeedsterHero("The Flash", 85, "Central City", 1000)
    nightcrawler = TeleportingHero("Nightcrawler", 75, "Munich", 10)

    # List of heroes for polymorphism demonstration
    heroes = [iron_man, flash, nightcrawler]

    # Demonstrate polymorphism and class functionality
    print("Superhero Database:")
    print("-" * 50)
    for hero in heroes:
        print(hero.display_info())
        print(hero.move())
        print(hero.toggle_status())
        print()

if __name__ == "__main__":
    main()