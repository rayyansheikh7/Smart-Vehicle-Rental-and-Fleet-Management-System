
from datetime import date


class Rental:
    def __init__(self, rental_id, customer, vehicle, days):
        self.rental_id = rental_id
        self.customer = customer
        self.vehicle = vehicle
        self.days = days
        self.rental_date = str(date.today())
        self.total_amount = vehicle.calculate_rent(days)
        self.is_returned = False

    def start_rental(self):
        if self.vehicle.rent_vehicle():
            print("Vehicle rented successfully!")
            return True

        print("Vehicle is already rented.")
        return False

    def return_rental(self):
        if not self.is_returned:
            self.vehicle.return_vehicle()
            self.is_returned = True
            print("Vehicle returned successfully!")
        else:
            print("Vehicle has already been returned.")

    def display_rental(self):
        print("\n----- RENTAL DETAILS -----")
        print("Rental ID:", self.rental_id)
        print("Customer:", self.customer.name)
        print("Vehicle:", self.vehicle.brand, self.vehicle.model)
        print("Days:", self.days)
        print("Amount:", self.total_amount)
        print("Returned:", self.is_returned)
