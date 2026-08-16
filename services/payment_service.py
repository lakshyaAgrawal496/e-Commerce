from repository.payment_repo import PaymentRepo
from repository.order_repo import OrderRepo
from models.payment import Payment
from exceptions.exception import OrderNotFoundError, PaymentNotFoundError

class PaymentService:
    def __init__(self):
        self.payment_repo = PaymentRepo()
        self.order_repo = OrderRepo()

    def process_payment(self, order_id):
        order = self.order_repo.get_order(order_id)
        if order is None:
            raise OrderNotFoundError("Order not found")
        final_amount = order["final_amount"]

        method = input("Enter payment method (COD/Card): ").lower().strip()

        if method not in ["cod", "card"]:
            raise ValueError("Invalid payment method")

        while method == "card":
            card_no = input("Card Number: ")
            pin = input("Card pin: ")
            if not card_no or not pin:
                raise ValueError("Input field can't be empty")
            if len(card_no)!=10 or len(pin)!=4:
                raise ValueError("Invalid card details")
            status = "success"
            break
        else:
            status = "pending"

        payment = Payment(None,order_id,final_amount,method,status)
        return self.payment_repo.create_payment(payment)

    def update_status(self, payment_id,status):
        valid_statuses = ["pending", "success", "refunded", "failed"]
        if status not in valid_statuses:
            raise ValueError(f"Invalid status. Must be one of {valid_statuses}")
        self.payment_repo.update_status(payment_id,status)

    def process_refund(self,order_id):
        payment = self.payment_repo.get_payment_by_order(order_id)
        if payment is None:
            raise PaymentNotFoundError("Payment not exist")
        self.update_status(payment[0],"refunded")            #payment id

    def view_details(self,order_id,user_id):
        order = self.order_repo.get_order(order_id)
        if order is None:
            raise OrderNotFoundError("Order not exist")

        payment = self.payment_repo.get_payment_by_order(order_id)
        if payment is None:
            raise PaymentNotFoundError("Payment not exist for this order")
        return Payment(*payment)

    def display(self,payment):
        print(
            f"{'Payment ID':<15}"
            f"{'Order ID':<15}"
            f"{'Amount':<20}"
            f"{'Method':<25}"
            f"{'Status':<25}"
        )
        print("-" * 100)
        print(f"{payment.payment_id:<15}"
            f"{payment.order_id:<15}"
            f"{payment.amount:<20}"
            f"{payment.method:<25}"
            f"{payment.status:<25}")
