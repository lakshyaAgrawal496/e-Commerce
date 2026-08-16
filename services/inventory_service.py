from models.inventory import Inventory
from repository.inventory_repo import InventoryRepo
from repository.product_repo import ProductRepo
from exceptions.exception import ProductNotFoundError, InventoryNotFoundError, InsufficientStockError

class InventoryService:
    def __init__(self):
        self.inventory_repo = InventoryRepo()
        self.product_repo = ProductRepo()

    def add_inventory(self,product_id,quantity):
        if not product_id or not quantity:
            raise ValueError("Input field can't be empty")

        product = self.product_repo.get_product_by_id(product_id)

        if product is None:
            raise ProductNotFoundError("Product not exist")
        if quantity <= 0:
            raise ValueError("Quantity must be greater than 0")

        self.inventory_repo.add_inventory(product_id,quantity)

    def get_inventory(self,product_id):
        if not product_id:
            raise ValueError("Input field can't be empty")
        inventory = self.inventory_repo.get_inventory(product_id)
        if inventory is None:
            raise InventoryNotFoundError("Product not in inventory")
        return Inventory(*inventory)

    def increase_inventory(self,product_id,quantity):
        if not product_id or not quantity:
            raise ValueError("Input field can't be empty")
        if quantity <= 0:
            raise ValueError("Quantity must be greater than 0")
        inven = self.inventory_repo.get_inventory(product_id)
        if inven is None:
            raise InventoryNotFoundError("Inventory not found")

        self.inventory_repo.adjust_inventory(product_id, quantity)

    def decrease_inventory(self,product_id,quantity):
        if not product_id or not quantity:
            raise ValueError("Input field can't be empty")
        if quantity <= 0:
            raise ValueError("Quantity must be greater than 0")

        inventory = self.inventory_repo.get_inventory(product_id)
        if inventory is None:
            raise InventoryNotFoundError("Inventory not found")
        inv = Inventory(*inventory)
        if inv.quantity - quantity < 0:
            raise InsufficientStockError("Insufficient stock")

        self.inventory_repo.adjust_inventory(product_id, -quantity)

    def set_inventory(self,product_id,quantity):
        if not product_id:
            raise ValueError("Input field can't be empty")
        if quantity <= 0:
            raise ValueError("Quantity must be greater than 0")
        inven = self.inventory_repo.get_inventory(product_id)
        if inven is None:
            raise InventoryNotFoundError("Inventory not found")

        self.inventory_repo.set_inventory(product_id, quantity)
