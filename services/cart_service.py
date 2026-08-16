from repository.cart_repo import CartRepo
from repository.product_repo import ProductRepo
from repository.inventory_repo import InventoryRepo
from exceptions.exception import ProductNotFoundError, InventoryNotFoundError, InsufficientStockError, CartNotFoundError
from models.cart import CartItem,Cart

class CartService:
    def __init__(self):
        self.cart_repo = CartRepo()
        self.inventory_repo = InventoryRepo()
        self.product_repo = ProductRepo()

    def create_cart(self,user_id):
        return self.cart_repo.create_cart(user_id)

    def add_to_cart(self,user_id,product_id,quantity):
        if not user_id or not product_id or not quantity:
            raise ValueError("Field can't be empty")

        product = self.product_repo.get_product_by_id(product_id)
        if product is None:
            raise ProductNotFoundError("Product not found")

        cart_id = self.cart_repo.get_cart_id(user_id)
        if cart_id is None:                             #cart not exist->create it
            cart_id = self.create_cart(user_id)

        row = self.inventory_repo.get_inventory(product_id)
        if row is None:
            raise InventoryNotFoundError("Product not in Inventory")
        if quantity>row["quantity"]:                            #inventory quantity
            raise InsufficientStockError("Quantity is higher than inventory stock")

        self.cart_repo.add_to_cart(cart_id,product_id,quantity)

    def get_cart(self,user_id):
        cart_id = self.cart_repo.get_cart_id(user_id)
        if cart_id is None:
            raise CartNotFoundError("Cart not exist")

        cart = self.cart_repo.get_cart(cart_id)
        items = []
        for cart_item in cart:
            items.append(CartItem(*cart_item))

        return Cart(cart_id, user_id, items)

    def remove_from_cart(self,user_id, product_id):
        if not product_id:
            raise ValueError("Input field can't be empty")
        cart = self.get_cart(user_id)

        self.cart_repo.remove_from_cart(cart.cart_id,product_id)

    def display(self,cart):
        print("Cart: ")
        print(f"Cart ID : {cart.cart_id}")
        print("-" * 60)
        print(
            f"{'Product ID':<20}"
            f"{'Product Name':<30}"
            f"{'Quantity':<10}"
        )
        print("-" * 60)
        for cart_item in cart.items:
            print(f"{cart_item.product_id:<20}"
                f"{cart_item.product_name:<30}"
                f"{cart_item.quantity:<10}")
