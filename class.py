class Car:
    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year

    def display_info(self):
        return f"{self.year} {self.make} {self.model}"

class ElectricCar(Car):
    def __init__(self, make, model, year, battery_size):
        super().__init__(make, model, year)
        self.battery_size = battery_size

    def display_info(self):
        return f"{self.year} {self.make} {self.model} with a {self.battery_size}-kWh battery"


car1 = Car("Toyota", "Camry", 2020)
car2 = ElectricCar("Tesla", "Model S", 2021, 100)
print(car1.display_info())  # Output: 2020 Toyota Camry
print(car2.display_info())  # Output: 2021 Tesla Model S with a 100-kWh battery
