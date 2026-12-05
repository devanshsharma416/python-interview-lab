"""Classes & Objects: python3 example.py"""


class Car:
    wheels = 4                                # class attribute: har car ke liye same

    def __init__(self, brand, color):         # object bante hi chalta hai
        self.brand = brand                    # instance attributes: har car ka apna
        self.color = color
        self.speed = 0

    def accelerate(self, amount):             # method = behaviour
        self.speed += amount
        return f"{self.brand} ab {self.speed} km/h pe hai"

    def __str__(self):                        # print(car) pe ye dikhega
        return f"{self.color} {self.brand}"


tata = Car("Tata", "red")
honda = Car("Honda", "blue")

print(tata)                                   # red Tata
print(tata.accelerate(40))                    # Tata ab 40 km/h pe hai
print(Car.accelerate(honda, 20))              # same cheez: obj.method() == Class.method(obj)

print("Dono alag objects?", tata is not honda)
print("tata ka data:", vars(tata))
print("Wheels (class se):", tata.wheels, honda.wheels)
print("type:", type(tata).__name__, "| isinstance:", isinstance(tata, Car))

# Python mein sab object hai: functions aur classes bhi
print(type(5), type(len), type(Car))
