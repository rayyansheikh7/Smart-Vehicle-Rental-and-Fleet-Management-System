
class Customer:
    def __init__(self, customer_id, name, phone, license_number):
        self.customer_id = customer_id
        self.name = name
        self.phone = phone
        self.license_number = license_number

    def display_details(self):
        print("\n----- CUSTOMER DETAILS -----")
        print("Customer ID:", self.customer_id)
        print("Name:", self.name)
        print("Phone:", self.phone)
        print("License:", self.license_number)