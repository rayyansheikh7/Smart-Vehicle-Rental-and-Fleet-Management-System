
from vehicle import Car, Bike, Van


class FleetManager:

    def __init__(self):
        self.vehicles = []
        self.customers = []
        self.rentals = []
        self.payments = []

    # Add vehicle with duplicate ID protection
    def add_vehicle(self, vehicle):

        if any(v.vehicle_id == vehicle.vehicle_id
               for v in self.vehicles):
            print("Error: Vehicle ID already exists.")
            return False

        self.vehicles.append(vehicle)
        print("Vehicle added successfully!")
        return True

    # Add customer with duplicate ID protection
    def add_customer(self, customer):

        if any(c.customer_id == customer.customer_id
               for c in self.customers):
            print("Error: Customer ID already exists.")
            return False

        self.customers.append(customer)
        print("Customer registered successfully!")
        return True

    # Display all vehicles
    def show_vehicles(self):

        if not self.vehicles:
            print("No vehicles registered.")
            return

        cars = [v for v in self.vehicles if isinstance(v, Car)]
        bikes = [v for v in self.vehicles if isinstance(v, Bike)]
        vans = [v for v in self.vehicles if isinstance(v, Van)]

        print("\n========== VEHICLES ==========")

        print("\n========== CARS ==========")
        if cars:
            for vehicle in cars:
                vehicle.display_details()
        else:
            print("No cars registered.")

        print("\n========== BIKES ==========")
        if bikes:
            for vehicle in bikes:
                vehicle.display_details()
        else:
            print("No bikes registered.")

        print("\n========== VANS / OTHER ==========")
        if vans:
            for vehicle in vans:
                vehicle.display_details()
        else:
            print("No vans registered.")

    # Display all customers
    def show_customers(self):

        if not self.customers:
            print("No customers registered.")
            return

        for customer in self.customers:
            customer.display_details()

    # Display fleet statistics
    def show_statistics(self):

        total = len(self.vehicles)

        available = sum(
            v.is_available for v in self.vehicles
        )

        rented = total - available

        revenue = sum(
            p.amount for p in self.payments
            if p.payment_status == "Paid"
        )

        print("\n----- FLEET STATISTICS -----")
        print("Total vehicles:", total)
        print("Available vehicles:", available)
        print("Rented vehicles:", rented)
        print("Total revenue:", revenue)
