class Superhero:
    def __init__(self, name, power, strength):
        self.name = name
        self._power = power           # Encapsulated attribute (protected)
        self.strength = strength

    def introduce(self):
        return f"I am {self.name}, and I have the power of {self._power}!"

    def attack(self):
        return f"{self.name} attacks with {self._power} causing {self.strength} damage!"
class FlyingHero(Superhero):
    def __init__(self, name, power, strength, flight_speed):
        super().__init__(name, power, strength)
        self.flight_speed = flight_speed

    # Overriding attack method (Polymorphism)
    def attack(self):
        return f"{self.name} swoops down at {self.flight_speed} km/h and strikes with {self._power}!"
class TechHero(Superhero):
    def __init__(self, name, power, strength, gadget):
        super().__init__(name, power, strength)
        self.gadget = gadget

    def attack(self):
        return f"{self.name} uses the {self.gadget} to amplify {self._power} and deal {self.strength + 20} damage!"
hero1 = Superhero("Alemu", "Lightning", 70)
hero2 = FlyingHero("Alexo", "Wind Slash", 60, 300)
hero3 = TechHero("Alex", "Laser Beam", 50, "IT Specialist")

print(hero1.introduce())
print(hero1.attack())

print(hero2.introduce())
print(hero2.attack())

print(hero3.introduce())
print(hero3.attack())
