# Assignment 1: SuperHero class example
class SuperHero:
    def __init__(self, name, power, city):
        self.name = name
        self.power = power
        self.city = city

    def introduce(self):
        print(f"My name is {self.name}, I protect {self.city}.")

    def attack(self):
        print(f"{self.name} uses {self.power}!")


# SpiderMan inherits from SuperHero
class SpiderMan(SuperHero):
    def __init__(self, name, city, suit_color):
        # call parent constructor
        super().__init__(name, "Spider powers", city)
        self.suit_color = suit_color

    def swing(self):
        print(f"{self.name} swings around {self.city} in his {self.suit_color} suit.")

    # override attack
    def attack(self):
        print(f"{self.name} shoots webs at the enemy!")


# Activity 2: Polymorphism with vehicles
class Vehicle:
    def move(self):
        print("This vehicle moves.")

class Car(Vehicle):
    def move(self):
        print("The car is driving on the road.")

class Plane(Vehicle):
    def move(self):
        print("The plane is flying in the sky.")

class Boat(Vehicle):
    def move(self):
        print("The boat is sailing on water.")


# test code
if __name__ == "__main__":
    # Assignment 1
    hero = SuperHero("IronMan", "technology suit", "New York")
    spiderman = SpiderMan("SpiderMan", "Queens", "red and blue")

    hero.introduce()
    hero.attack()

    print()

    spiderman.introduce()
    spiderman.swing()
    spiderman.attack()

    print("\n--- Polymorphism Example ---\n")

    # Activity 2
    things = [Car(), Plane(), Boat()]
    for t in things:
        t.move()
