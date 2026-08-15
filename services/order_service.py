from repository.order_repo import OrderRepo
from repository.cart_repo import CartRepo
from repository.product_repo import ProductRepo
from models.order import Order, OrderItem
from models.product import Product
from services.inventory_service import InventoryService
from services.cart_service import CartService
from services.payment_service import PaymentService
from exceptions.exception import *

class OrderService:
    def __init__(self):
        self.order_repo = OrderRepo()
        self.product_repo = ProductRepo()
        self.cart_repo = CartRepo()
        self.inventory_service = InventoryService()
        self.cart_service = CartService()
        self.payment_service = PaymentService()

    def get_order(self,order_id):
        if not order_id:
            raise ValueError("Input field can't be empty")
        order = self.order_repo.get_order(order_id)
        if order is None:
            raise NotExistError("Order not exist")
        order_items = self.order_repo.get_order_item(order_id)
        items = []
        for item in order_items:
            items.append(OrderItem(*item))
        return Order(*order,items)

    def update_status(self, order_id, status):
        if not order_id or not status:
            raise ValueError("Input field can't be empty")
        order = self.get_order(order_id)            # Calling above fun
        if order is None:
            raise NotExistError("Order not found")
        valid_statuses = ["placed","shipped","delivered","cancelled","returned"]
        if status not in valid_statuses:
            raise ValueError("Invalid order status")

        self.order_repo.update_status(order_id, status)

    def calculate_total(self, cart):
        total = 0
        
        for item in cart.items:
            product = self.product_repo.get_product_by_id(item.product_id)
            if product is None:
                raise ValueError("Product not found")
            product = Product(*product)
            total += product.unit_price * item.quantity
        return total

    def calculate_discount(self, total):
        if total >= 50000:
            return 5000
        elif total >= 30000:
            return 2500
        elif total >= 10000:
            return 500
        return 0

    def create_order_items(self, cart):
        items = []
        for cart_item in cart.items:
            product = self.product_repo.get_product_by_id(cart_item.product_id)
            product = Product(*product)
            item = OrderItem(
                product_id=cart_item.product_id,
                product_name=cart_item.product_name,
                quantity=cart_item.quantity,
                unit_price=product.unit_price
            )
            items.append(item)
        return items

    def checkout(self, user_id):
        cart = self.cart_service.get_cart(user_id)
        if cart is None:
            raise ValueError("Cart not found")
        #Calculate total
        total = self.calculate_total(cart)

        #Calculate discount
        discount = self.calculate_discount(total)

        #Calculate final amount
        final_amount = total - discount

        return cart , total , discount , final_amount

    def place_order(self,user_id):
        cart , total, discount, final_amount = self.checkout(user_id)
        if cart is None:
            raise ValueError("Cart not exist")
        #Create Order object
        order = Order(None,user_id,total,discount,final_amount,"placed",None,[])
 
        #Insert Order
        order_id = self.order_repo.create_order(order)

        #Create OrderItems
        items = self.create_order_items(cart)
        for item in items:
            self.order_repo.add_order_item(order_id,item)

        #Reduce inventory
        for item in items:
            self.inventory_service.update_inventory(item.product_id,-item.quantity)

        #Empty cart
        self.cart_repo.clear_cart(cart.cart_id)

        return order_id

    def cancel_order(self, order_id):
        if not order_id:
            raise ValueError("Order ID can't be empty")
        order = self.get_order(order_id)
        if order is None:
            raise NotExistError("Order not found")
        if order.status != "placed":
            raise ValueError("Only placed orders can be cancelled")

        for item in order.items:
            self.inventory_service.update_inventory(item.product_id,item.quantity)

        self.order_repo.update_status(order_id,"cancelled")
        self.payment_service.process_refund(order_id)
    
    def order_status(self,order_id):
        order = self.order_repo.get_order(order_id)
        if order is None:
            raise ValueError("Order not exist")
        return order[5]     #status

    def order_history(self,user_id):
        history = self.order_repo.get_order_history(user_id)
        if not history:
            raise ValueError("No order history available")
        
        order_history = []

        for item in history:
            order_id = item[0]
            order_items = self.order_repo.get_order_item(order_id)

            items = []

            for order_item in order_items:
                items.append(OrderItem(*order_item))

            order_history.append(Order(*item,items))

        return order_history

    def display_order(self,orders):
            print("                 ORDER                    ")
            for order in orders:
                print("===========================================")
                print(f"\nOrder ID:           {order.order_id}")
                print(f"Date:               {order.ordered_at}")
                print(f"Status:             {order.status}")
                print(f"Total:            ₹ {order.total_amount}")
                print(f"Discount:         ₹ {order.discount_amount}")
                print("-------------------------------------------")
                print(f"Final Amount:     ₹ {order.final_amount}")
                print("============================================")
    
                print("Items-")
                for item in order.items:
                    print(f"Product ID:       {item.product_id}")
                    print(f"Product name:     {item.product_name}")
                    print(f"Quantity:         {item.quantity}")
                    print(f"Unit Price:     ₹ {item.unit_price}")
                    print("-------------------------------------------")

    def display_order_history(self,user_id):
        orders = self.order_history(user_id)
        print("                 HISTORY                    ")
        for order in orders:
            print("===========================================")
            print(f"\nOrder ID:           {order.order_id}")
            print(f"Date:               {order.ordered_at}")
            print(f"Status:             {order.status}")
            print(f"Total:            ₹ {order.total_amount}")
            print(f"Discount:         ₹ {order.discount_amount}")
            print("-------------------------------------------")
            print(f"Final Amount:     ₹ {order.final_amount}")
            print("============================================")

            print("Items-")
            for item in order.items:
                print(f"Product ID:       {item.product_id}")
                print(f"Product name:     {item.product_name}")
                print(f"Quantity:         {item.quantity}")
                print(f"Unit Price:     ₹ {item.unit_price}")
                print("-------------------------------------------")
