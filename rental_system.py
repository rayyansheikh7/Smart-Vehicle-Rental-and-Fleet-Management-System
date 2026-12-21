"""Object-oriented vehicle rental and fleet management application."""

from dataclasses import dataclass, field


@dataclass
class Vehicle:
    vehicle_id: str
    make: str
    model: str
    year: int
    daily_rate: float
    available: bool = field(default=True, init=False)

    def __post_init__(self):
        if not self.vehicle_id.strip():
            raise ValueError("Vehicle ID cannot be empty.")
        if self.year < 1886:
            raise ValueError("Vehicle year must be 1886 or later.")
        if self.daily_rate <= 0:
            raise ValueError("Daily rate must be greater than zero.")

    @property
    def vehicle_type(self):
        return "Vehicle"

    def __str__(self):
        status = "Available" if self.available else "Rented"
        return (
            f"{self.vehicle_id}: {self.year} {self.make} {self.model} "
            f"({self.vehicle_type}) - ${self.daily_rate:.2f}/day - {status}"
        )


@dataclass
class Car(Vehicle):
    seats: int = 5

    def __post_init__(self):
        super().__post_init__()
        if self.seats < 1:
            raise ValueError("A car must have at least one seat.")

    @property
    def vehicle_type(self):
        return "Car"


@dataclass
class Motorcycle(Vehicle):
    engine_capacity_cc: int = 150

    def __post_init__(self):
        super().__post_init__()
        if self.engine_capacity_cc < 1:
            raise ValueError("Engine capacity must be greater than zero.")

    @property
    def vehicle_type(self):
        return "Motorcycle"


@dataclass
class Van(Vehicle):
    cargo_capacity_kg: int = 500

    def __post_init__(self):
        super().__post_init__()
        if self.cargo_capacity_kg < 1:
            raise ValueError("Cargo capacity must be greater than zero.")

    @property
    def vehicle_type(self):
        return "Van"


@dataclass
class Customer:
    customer_id: str
    name: str
    phone: str

    def __post_init__(self):
        if not self.customer_id.strip() or not self.name.strip():
            raise ValueError("Customer ID and name cannot be empty.")


@dataclass
class Rental:
    rental_id: str
    customer: Customer
    vehicle: Vehicle
    days: int
    total_cost: float
    active: bool = field(default=True, init=False)

    def complete(self):
        if not self.active:
            raise ValueError("This rental has already been returned.")
        self.active = False
        self.vehicle.available = True


class RentalSystem:
    """Coordinates vehicle inventory, customers, and rental transactions."""

    def __init__(self):
        self.vehicles = {}
        self.customers = {}
        self.rentals = {}
        self._next_rental_number = 1

    def add_vehicle(self, vehicle):
        if vehicle.vehicle_id in self.vehicles:
            raise ValueError(f"Vehicle ID '{vehicle.vehicle_id}' already exists.")
        self.vehicles[vehicle.vehicle_id] = vehicle

    def register_customer(self, customer):
        if customer.customer_id in self.customers:
            raise ValueError(f"Customer ID '{customer.customer_id}' already exists.")
        self.customers[customer.customer_id] = customer

    def rent_vehicle(self, customer_id, vehicle_id, days):
        if not isinstance(days, int) or isinstance(days, bool) or days < 1:
            raise ValueError("Rental duration must be a positive whole number of days.")
        try:
            customer = self.customers[customer_id]
        except KeyError:
            raise ValueError(f"Customer '{customer_id}' was not found.") from None
        try:
            vehicle = self.vehicles[vehicle_id]
        except KeyError:
            raise ValueError(f"Vehicle '{vehicle_id}' was not found.") from None
        if not vehicle.available:
            raise ValueError(f"Vehicle '{vehicle_id}' is not available.")

        rental_id = f"R{self._next_rental_number:04d}"
        rental = Rental(
            rental_id=rental_id,
            customer=customer,
            vehicle=vehicle,
            days=days,
            total_cost=vehicle.daily_rate * days,
        )
        self._next_rental_number += 1
        vehicle.available = False
        self.rentals[rental_id] = rental
        return rental

    def return_vehicle(self, rental_id):
        try:
            rental = self.rentals[rental_id]
        except KeyError:
            raise ValueError(f"Rental '{rental_id}' was not found.") from None
        rental.complete()
        return rental

    def available_vehicles(self):
        return [vehicle for vehicle in self.vehicles.values() if vehicle.available]


def _read_vehicle():
    vehicle_type = input("Vehicle type (car/motorcycle/van): ").strip().lower()
    vehicle_id = input("Vehicle ID: ").strip()
    make = input("Make: ").strip()
    model = input("Model: ").strip()
    year = int(input("Year: "))
    daily_rate = float(input("Daily rental rate: $"))

    if vehicle_type == "car":
        return Car(vehicle_id, make, model, year, daily_rate, int(input("Seats: ")))
    if vehicle_type == "motorcycle":
        return Motorcycle(
            vehicle_id, make, model, year, daily_rate,
            int(input("Engine capacity (cc): ")),
        )
    if vehicle_type == "van":
        return Van(
            vehicle_id, make, model, year, daily_rate,
            int(input("Cargo capacity (kg): ")),
        )
    raise ValueError("Choose car, motorcycle, or van.")


def main():
    system = RentalSystem()
    actions = {
        "1": "Add vehicle",
        "2": "Register customer",
        "3": "Show fleet",
        "4": "Rent vehicle",
        "5": "Return vehicle",
        "6": "Show rentals",
        "0": "Exit",
    }

    while True:
        print("\nSmart Vehicle Rental and Fleet Management")
        for key, label in actions.items():
            print(f"{key}. {label}")
        choice = input("Select an option: ").strip()

        try:
            if choice == "1":
                vehicle = _read_vehicle()
                system.add_vehicle(vehicle)
                print(f"Added {vehicle}.")
            elif choice == "2":
                customer = Customer(
                    input("Customer ID: ").strip(),
                    input("Name: ").strip(),
                    input("Phone: ").strip(),
                )
                system.register_customer(customer)
                print(f"Registered {customer.name}.")
            elif choice == "3":
                fleet = system.vehicles.values()
                if not system.vehicles:
                    print("No vehicles have been added.")
                else:
                    for vehicle in fleet:
                        print(vehicle)
            elif choice == "4":
                rental = system.rent_vehicle(
                    input("Customer ID: ").strip(),
                    input("Vehicle ID: ").strip(),
                    int(input("Rental duration (days): ")),
                )
                print(
                    f"Rental {rental.rental_id} created. "
                    f"Total: ${rental.total_cost:.2f}"
                )
            elif choice == "5":
                rental = system.return_vehicle(input("Rental ID: ").strip())
                print(f"Vehicle {rental.vehicle.vehicle_id} returned.")
            elif choice == "6":
                if not system.rentals:
                    print("No rentals have been made.")
                else:
                    for rental in system.rentals.values():
                        status = "Active" if rental.active else "Returned"
                        print(
                            f"{rental.rental_id}: {rental.customer.name} - "
                            f"{rental.vehicle.vehicle_id}, {rental.days} day(s), "
                            f"${rental.total_cost:.2f} - {status}"
                        )
            elif choice == "0":
                print("Goodbye.")
                break
            else:
                print("Please select a listed option.")
        except (ValueError, KeyError) as error:
            print(f"Error: {error}")


if __name__ == "__main__":
    main()
