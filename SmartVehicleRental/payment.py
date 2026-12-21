
class Payment:
    def __init__(self, payment_id, rental):
        self.payment_id = payment_id
        self.rental = rental
        self.amount = rental.total_amount
        self.payment_status = "Pending"

    def process_payment(self):
        self.payment_status = "Paid"
        print("Payment successful!")
        print("Amount paid:", self.amount)

    def display_payment(self):
        print("\n----- PAYMENT DETAILS -----")
        print("Payment ID:", self.payment_id)
        print("Amount:", self.amount)
        print("Status:", self.payment_status)
