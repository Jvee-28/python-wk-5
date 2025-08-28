# Assignment 1: Class Design - Smartphone Example

class Smartphone:
    # Constructor to initialize attributes
    def __init__(self, brand, model, battery_life):
        self.brand = brand
        self.model = model
        self.battery_life = battery_life  # in hours

    # Method to display phone details
    def display_info(self):
        print(f"Brand: {self.brand}, Model: {self.model}, Battery Life: {self.battery_life} hours")

    # Method to simulate charging
    def charge(self):
        print(f"{self.model} is now charging... Battery will be full in 1 hour.")

# Subclass to show inheritance
class GamingSmartphone(Smartphone):
    def __init__(self, brand, model, battery_life, cooling_system):
        super().__init__(brand, model, battery_life)
        self.cooling_system = cooling_system

    def display_info(self):
        # Polymorphism (overrides the parent method)
        print(f"Brand: {self.brand}, Model: {self.model}, Battery Life: {self.battery_life} hours, Cooling System: {self.cooling_system}")

# Creating objects
phone1 = Smartphone("Samsung", "Galaxy S22", 20)
phone2 = GamingSmartphone("Asus", "ROG Phone 6", 18, "Advanced Cooling Tech")

# Display details
phone1.display_info()
phone1.charge()

phone2.display_info()
phone2.charge()
