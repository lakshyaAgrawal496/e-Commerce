class Cart:
    def __init__(self,cart_id,user_id,items):
        self.cart_id = cart_id
        self.user_id = user_id
        self.items = items


class CartItem:
    def __init__(self,product_id,product_name,quantity):
        self.product_id = product_id
        self.product_name = product_name
        self.quantity = quantity
