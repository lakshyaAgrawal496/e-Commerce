from repository.return_repo import ReturnRepo
from repository.payment_repo import PaymentRepo
from services.inventory_service import InventoryService
from services.payment_service import PaymentService
from services.order_service import OrderService
from models.return_request import ReturnRequest

class ReturnService:
    def __init__(self):
        self.return_repo = ReturnRepo()
        self.payment_repo = PaymentRepo()
        self.inventory_service = InventoryService()
        self.payment_service = PaymentService()
        self.order_service = OrderService()

    def process_return(self,order_id,reason):
        if not order_id or not reason:
            raise ValueError("Field can't be empty")
        if len(reason)<10:
            raise ValueError("Reason must be greater than 10 characters")
        order = self.order_service.get_order(order_id)
        if order.status != "delivered":
            raise ValueError("Undelivered order can't be returned")
        
        return_req = ReturnRequest(None,order_id,reason,"pending")

        #create return
        self.return_repo.create_return(return_req)

        #update
        for item in order.items:
            self.inventory_service.update_inventory(item.product_id,item.quantity)
    
        self.order_service.update_status(order_id,"returned")

    


        
