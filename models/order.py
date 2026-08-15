class Order:
    def __init__(self,order_id,user_id,total_amount,discount_amount,final_amount,status,ordered_at,items:list):
        self.order_id = order_id
        self.user_id = user_id
        self.total_amount = total_amount
        self.discount_amount = discount_amount
        self.final_amount = final_amount
        self.status = status        #Placed/Shipped/Delivered/Cancelled/Returned
        self.ordered_at = ordered_at
        self.items = items
        

class OrderItem:
    def __init__(self,product_id,product_name,quantity,unit_price):
        self.product_id = product_id
        self.product_name = product_name
        self.quantity = quantity
        self.unit_price = unit_price