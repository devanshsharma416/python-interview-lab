"""Inheritance ke saare types: python3 example.py"""


class Animal:                                   # base class
    def __init__(self, name):
        self.name = name

    def eat(self):
        return f"{self.name} kha raha hai"

    def speak(self):
        return "..."


# 1. Single: Animal -> Dog
class Dog(Animal):
    def __init__(self, name, breed):
        super().__init__(name)                  # parent ka __init__ chalao
        self.breed = breed

    def speak(self):                            # override
        return "Bhow"


# 2. Multilevel: Animal -> Dog -> Puppy
class Puppy(Dog):
    def speak(self):
        return super().speak() + " (choti si)"  # parent ka version + extra


# 3. Hierarchical: Animal -> Cat (Dog ke saath same parent)
class Cat(Animal):
    def speak(self):
        return "Meow"


# 4. Multiple: do parents
class Swimmer:
    def swim(self):
        return f"{self.name} tair raha hai"


class Duck(Animal, Swimmer):
    def speak(self):
        return "Quack"


tommy = Dog("Tommy", "Labrador")
print(tommy.eat())                              # parent se mila
print(tommy.speak(), "|", tommy.breed)

print(Puppy("Bruno", "Pug").speak())
print(Cat("Kitty").speak())

d = Duck("Donald")
print(d.speak(), "|", d.swim(), "|", d.eat())

print("isinstance(tommy, Animal):", isinstance(tommy, Animal))
print("issubclass(Puppy, Animal):", issubclass(Puppy, Animal))
print("Duck MRO:", [c.__name__ for c in Duck.__mro__])

# 5. Hybrid (diamond) -> 07-mro-and-super mein detail
