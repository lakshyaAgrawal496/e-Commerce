class ReturnRequest:
    def __init__(self,return_id,order_id,reason,status):
        self.return_id = return_id
        self.order_id = order_id
        self.reason = reason
        self.status = status
