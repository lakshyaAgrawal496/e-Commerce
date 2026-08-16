from repository.product_repo import ProductRepo
from models.product import Product
from exceptions.exception import ProductSearchError

class ProductService:
    def __init__(self):
        self.repo = ProductRepo()

    def add_product(self,product_name,category,product_description,unit_price):
        if not product_name or not category or not product_description or not unit_price:
            raise ValueError("Input field can't be empty")
        if unit_price<=0:
            raise ValueError("Price must be greater than 0")

        return self.repo.add_product(product_name,category,product_description,unit_price)

    def search_product_by_name(self,product_name):
        if not product_name:
            raise ValueError("Input field can't be empty")
        rows = self.repo.get_product_by_name(product_name)
        if not rows:
            raise ProductSearchError("Product not found")
        products = []
        for row in rows:
            products.append(Product(*row))
        return products
    
    def search_product_by_id(self,product_id):
        if not product_id:
            raise ValueError("Input field can't be empty")
        rows = self.repo.get_product_by_id(product_id)
        if not rows:
            raise ProductSearchError("Product not found")
        
        return Product(*rows)

    def display(self,products):
        print(
            f"{'ID':<5}"
            f"{'Name':<20}"
            f"{'Category':<15}"
            f"{'Description':<55}"
            f"{'Price':<10}"
        )
        print("-" * 105)
        for product in products:
            print(f"{product.product_id:<5}"
                f"{product.product_name:<20}"
                f"{product.category:<15}"
                f"{product.description:<55}"
                f"₹ {product.unit_price:<10}")