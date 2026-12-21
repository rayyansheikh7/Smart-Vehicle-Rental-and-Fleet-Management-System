from summary import Summary
from vehicle import Car, Bike, Van
from customer import Customer
from rental import Rental
from payment import Payment
from fleet_manager import FleetManager
from storage import Storage

manager = FleetManager()
storage = Storage()
summary = Summary(manager)

# Load previously saved vehicles and customers

def load_data():
    vehicles = storage.load_data("vehicles")
    customers = storage.load_data("customers")

    # Restore vehicles
    for v in vehicles:
        if v["type"] == "Car":
            vehicle = Car(v["id"], v["brand"], v["model"],
                          v["year"], v["rate"])
        elif v["type"] == "Bike":
            vehicle = Bike(v["id"], v["brand"], v["model"],
                           v["year"], v["rate"])
        else:
            vehicle = Van(v["id"], v["brand"], v["model"],
                          v["year"], v["rate"])

        vehicle.is_available = v["available"]
        manager.vehicles.append(vehicle)

    # Restore customers
    for c in customers:
        customer = Customer(
            c["id"], c["name"], c["phone"], c["license"]
        )
        manager.customers.append(customer)

    # Create lookup dictionaries
    vehicle_lookup = {
        v.vehicle_id: v for v in manager.vehicles
    }

    customer_lookup = {
        c.customer_id: c for c in manager.customers
    }

    # Restore rentals
    saved_rentals = storage.load_data("rentals")

    for r in saved_rentals:
        customer = customer_lookup.get(r.get("customer_id"))
        vehicle = vehicle_lookup.get(r.get("vehicle_id"))

        # Support records created by the earlier version
        if customer is None:
            customer = next(
                (c for c in manager.customers
                 if c.name == r.get("customer")), None
            )

        if vehicle is None:
            vehicle = next(
                (v for v in manager.vehicles
                 if v.model == r.get("vehicle")), None
            )

        if customer is None or vehicle is None:
            print("Warning: A saved rental could not be restored.")
            continue

        rental = Rental(
            r["id"], customer, vehicle, r["days"]
        )

        rental.is_returned = r["returned"]
        manager.rentals.append(rental)

    # Restore payments
    saved_payments = storage.load_data("payments")

    for p in saved_payments:
        rental = next(
            (r for r in manager.rentals
             if r.rental_id == p.get("rental_id")), None
        )

        if rental is None:
            print("Warning: A saved payment could not be linked.")
            continue

        payment = Payment(p["id"], rental)
        payment.payment_status = p["status"]
        manager.payments.append(payment)


# Save project data

def save_data():
    vehicles = []

    for v in manager.vehicles:
        vehicles.append({
            "id": v.vehicle_id,
            "brand": v.brand,
            "model": v.model,
            "year": v.year,
            "rate": v.daily_rate,
            "available": v.is_available,
            "type": type(v).__name__
        })

    customers = []

    for c in manager.customers:
        customers.append({
            "id": c.customer_id,
            "name": c.name,
            "phone": c.phone,
            "license": c.license_number
        })

    rentals = []

    for r in manager.rentals:
        rentals.append({
            "id": r.rental_id,
            "customer_id": r.customer.customer_id,
            "vehicle_id": r.vehicle.vehicle_id,
            "customer": r.customer.name,
            "vehicle": r.vehicle.model,
            "days": r.days,
            "amount": r.total_amount,
            "returned": r.is_returned
        })

    payments = []

    for p in manager.payments:
        payments.append({
            "id": p.payment_id,
            "rental_id": p.rental.rental_id,
            "amount": p.amount,
            "status": p.payment_status
        })

    storage.save_data("vehicles", vehicles)
    storage.save_data("customers", customers)
    storage.save_data("rentals", rentals)
    storage.save_data("payments", payments)


def add_vehicle():
    print("\n1. Car")
    print("2. Bike")
    print("3. Van")

    choice = input("Select vehicle type: ")

    if choice not in ["1", "2", "3"]:
        print("Invalid vehicle type.")
        return

    vehicle_id = input("Vehicle ID: ")

    if any(v.vehicle_id == vehicle_id for v in manager.vehicles):
        print("Error: Vehicle ID already exists.")
        return

    brand = input("Brand: ")
    model = input("Model: ")

    try:
        year = int(input("Year: "))
        rate = float(input("Daily rental rate: "))

        if year <= 0 or rate <= 0:
            print("Year and rate must be positive.")
            return

    except ValueError:
        print("Please enter valid numbers.")
        return

    if choice == "1":
        vehicle = Car(vehicle_id, brand, model, year, rate)
    elif choice == "2":
        vehicle = Bike(vehicle_id, brand, model, year, rate)
    else:
        vehicle = Van(vehicle_id, brand, model, year, rate)

    manager.add_vehicle(vehicle)
    save_data()

def add_customer():
    customer_id = input("Customer ID: ")

    if any(c.customer_id == customer_id for c in manager.customers):
        print("Error: Customer ID already exists.")
        return

    name = input("Customer name: ")
    phone = input("Phone number: ")
    license_number = input("Driving license number: ")

    customer = Customer(customer_id, name, phone, license_number)

    manager.add_customer(customer)
    save_data()

def rent_vehicle():
    if not manager.vehicles or not manager.customers:
        print("Register a vehicle and customer first.")
        return

    manager.show_vehicles()

    vehicle_id = input("\nEnter vehicle ID: ")

    vehicle = next(
        (v for v in manager.vehicles
         if v.vehicle_id == vehicle_id), None
    )

    if vehicle is None or not vehicle.is_available:
        print("Vehicle not found or unavailable.")
        return

    customer_id = input("Enter customer ID: ")

    customer = next(
        (c for c in manager.customers
         if c.customer_id == customer_id), None
    )

    if customer is None:
        print("Customer not found.")
        return

    try:
        days = int(input("Number of rental days: "))
        if days <= 0:
            print("Days must be greater than zero.")
            return
    except ValueError:
        print("Invalid number of days.")
        return

    rental_id = "R" + str(len(manager.rentals) + 1)

    rental = Rental(rental_id, customer, vehicle, days)

    if rental.start_rental():
        manager.rentals.append(rental)
        print("Total rental cost:", rental.total_amount)
        save_data()

def return_vehicle():
    active = [r for r in manager.rentals if not r.is_returned]

    if not active:
        print("No active rentals.")
        return

    for rental in active:
        rental.display_rental()

    rental_id = input("Enter rental ID to return: ")

    rental = next(
        (r for r in active if r.rental_id == rental_id), None
    )

    if rental is None:
        print("Invalid rental ID.")
        return

    rental.return_rental()

    payment = Payment(
        "P" + str(len(manager.payments) + 1), rental
    )

    payment.process_payment()
    manager.payments.append(payment)

    save_data()

def show_menu():
    while True:
        print("\n================================")
        print(" SMART VEHICLE RENTAL SYSTEM")
        print("================================")
        print("1. Add Vehicle")
        print("2. Register Customer")
        print("3. View Vehicles")
        print("4. View Customers")
        print("5. Rent Vehicle")
        print("6. Return Vehicle & Payment")
        print("7. Fleet Statistics")
        print("8. Business Summary")
        print("9. Exit")
        print("================================")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_vehicle()

        elif choice == "2":
            add_customer()

        elif choice == "3":
            manager.show_vehicles()

        elif choice == "4":
            manager.show_customers()

        elif choice == "5":
            rent_vehicle()

        elif choice == "6":
            return_vehicle()

        elif choice == "7":
            manager.show_statistics()

        elif choice == "8":
            summary.display_summary()

        elif choice == "9":
            save_data()
            print("Thank you for using Smart Vehicle Rental System!")
            break

        else:
            print("Invalid choice. Try again.")

# Start application
load_data()
show_menu()