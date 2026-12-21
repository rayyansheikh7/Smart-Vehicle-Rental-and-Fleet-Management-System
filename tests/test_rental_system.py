import unittest

from rental_system import Car, Customer, RentalSystem


class RentalSystemTests(unittest.TestCase):
    def setUp(self):
        self.system = RentalSystem()
        self.vehicle = Car("CAR-1", "Toyota", "Corolla", 2022, 45.0, seats=5)
        self.customer = Customer("CUS-1", "Alex Smith", "555-0100")
        self.system.add_vehicle(self.vehicle)
        self.system.register_customer(self.customer)

    def test_renting_vehicle_calculates_cost_and_marks_unavailable(self):
        rental = self.system.rent_vehicle("CUS-1", "CAR-1", 3)

        self.assertEqual(rental.rental_id, "R0001")
        self.assertEqual(rental.total_cost, 135.0)
        self.assertFalse(self.vehicle.available)
        self.assertEqual(self.system.available_vehicles(), [])

    def test_return_makes_vehicle_available(self):
        rental = self.system.rent_vehicle("CUS-1", "CAR-1", 1)

        self.system.return_vehicle(rental.rental_id)

        self.assertFalse(rental.active)
        self.assertTrue(self.vehicle.available)
        self.assertEqual(self.system.available_vehicles(), [self.vehicle])

    def test_invalid_rental_does_not_change_fleet(self):
        with self.assertRaises(ValueError):
            self.system.rent_vehicle("CUS-1", "CAR-1", 0)
        with self.assertRaises(ValueError):
            self.system.rent_vehicle("CUS-1", "MISSING", 1)

        self.assertTrue(self.vehicle.available)
        self.assertEqual(self.system.rentals, {})

    def test_vehicle_cannot_be_rented_twice(self):
        self.system.rent_vehicle("CUS-1", "CAR-1", 1)

        with self.assertRaisesRegex(ValueError, "not available"):
            self.system.rent_vehicle("CUS-1", "CAR-1", 1)

    def test_rental_cannot_be_returned_twice(self):
        rental = self.system.rent_vehicle("CUS-1", "CAR-1", 1)
        self.system.return_vehicle(rental.rental_id)

        with self.assertRaisesRegex(ValueError, "already been returned"):
            self.system.return_vehicle(rental.rental_id)

    def test_duplicate_ids_are_rejected(self):
        with self.assertRaisesRegex(ValueError, "already exists"):
            self.system.add_vehicle(Car("CAR-1", "Honda", "Civic", 2021, 40.0))
        with self.assertRaisesRegex(ValueError, "already exists"):
            self.system.register_customer(Customer("CUS-1", "Jamie", "555-0101"))


if __name__ == "__main__":
    unittest.main()
