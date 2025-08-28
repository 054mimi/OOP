# Base class
class Smartphone:
    def __init__(self, brand, model, storage):
        self.brand = brand
        self.model = model
        self.storage = storage
        self.battery = 100  # percentage
    
    def make_call(self, number):
        print(f"{self.brand} {self.model} is calling {number}...")
    
    def charge(self):
        self.battery = 100
        print(f"{self.brand} {self.model} is now fully charged.")
    
    def __str__(self):
        return f"{self.brand} {self.model} ({self.storage}GB, Battery: {self.battery}%)"

# Child class (inheritance)
class GamingSmartphone(Smartphone):
    def __init__(self, brand, model, storage, cooling_system):
        super().__init__(brand, model, storage)
        self.cooling_system = cooling_system
    
    # Polymorphism: override method
    def make_call(self, number):
        print(f"{self.brand} {self.model} (Gaming Edition) is calling {number} with crystal-clear sound!")

    def play_game(self, game):
        if self.battery > 20:
            self.battery -= 20
            print(f"Playing {game}... Battery now at {self.battery}%.")
        else:
            print("Battery too low! Please charge your phone.")

# Example usage
phone1 = Smartphone("Samsung", "Galaxy S21", 128)
gaming_phone = GamingSmartphone("Asus", "ROG Phone 6", 256, "Liquid Cooling")

print(phone1)
phone1.make_call("0722000000")

print(gaming_phone)
gaming_phone.make_call("0799000000")
gaming_phone.play_game("PUBG Mobile")


class Car:
    def move(self):
        print("Driving 🚗")

class Plane:
    def move(self):
        print("Flying ✈️")

class Boat:
    def move(self):
        print("Sailing 🚤")

class Bicycle:
    def move(self):
        print("Pedaling 🚲")

# Demonstration of polymorphism
vehicles = [Car(), Plane(), Boat(), Bicycle()]

for vehicle in vehicles:
    vehicle.move()   # Same method name, different behavior!
