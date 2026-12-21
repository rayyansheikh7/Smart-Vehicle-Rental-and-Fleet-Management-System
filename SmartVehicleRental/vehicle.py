
from abc import ABC, abstractmethod


# Abstract Parent Class
class Vehicle(ABC):

    def __init__(self, vehicle_id, brand, model, year, daily_rate):
        self.vehicle_id = vehicle_id
        self.brand = brand
        self.model = model
        self.year = year
        self.daily_rate = daily_rate
        self.is_available = True

    def display_details(self):
        status = "Available" if self.is_available else "Rented"

        print("\n----- VEHICLE DETAILS -----")
        print("ID:", self.vehicle_id)
        print("Brand:", self.brand)
        print("Model:", self.model)
        print("Year:", self.year)
        print("Daily Rate:", self.daily_rate)
        print("Status:", status)

    # Common rent calculation
    def basic_rent(self, days):
        return self.daily_rate * days

    # Abstract Method
    @abstractmethod
    def calculate_rent(self, days):
        pass

    def rent_vehicle(self):
        if self.is_available:
            self.is_available = False
            return True
        return False

    def return_vehicle(self):
        self.is_available = True


# Child Classes

class Car(Vehicle):

    def calculate_rent(self, days):
        return self.basic_rent(days)


class Bike(Vehicle):

    def calculate_rent(self, days):
        return self.basic_rent(days) * 0.9


class Van(Vehicle):

    def calculate_rent(self, days):
        return self.basic_rent(days) * 1.2
