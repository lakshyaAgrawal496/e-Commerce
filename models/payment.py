class Payment:
    def __init__(self,payment_id,order_id,amount,method,status):
        self.payment_id = payment_id
        self.order_id = order_id
        self.amount = amount
        self.method = method        #UPI/Card/COD
        self.status = status
        