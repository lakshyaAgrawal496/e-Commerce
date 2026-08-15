from database.db import Database
from services.auth_service import AuthService
from services.cart_service import CartService
from services.inventory_service import InventoryService
from services.order_service import OrderService
from services.payment_service import PaymentService
from services.product_service import ProductService
from services.return_service import ReturnService
from exceptions.exception import *

db = Database()
db.create_table()

auth_service = AuthService()
cart_service = CartService()
inventory_service = InventoryService()
order_service = OrderService()
payment_service =  PaymentService()
product_service = ProductService()
return_service = ReturnService()

print("=========================================")
print("Welcome to E-Commerce Management System")
print("=========================================")


def customer_menu(user):

    print(f"Welcome {user.user_name}")

    while True:
        print("=====================")
        print(" CUSTOMER DASHBOARD ")
        print("---------------------")
        print("1. Search Product")
        print("2. Add to Cart")
        print("3. Remove from cart")
        print("4. View Cart")
        print("5. Checkout")
        print("6. Place Order")
        print("7. View Payment details")
        print("8. Cancel Order")
        print("9. Request Return")
        print("10. Order status")
        print("11. Order history")
        print("12. Logout")
        print("======================")
        choice = input("Enter choice: ")

        if choice == "1":
            try:
                product_name = input("Search product name: ").strip().lower()
                product = product_service.search_product_by_name(product_name)
                product_service.display(product)
            except ValueError as e:
                print(e)
            except ProductSearchError as e:
                print(e)

        elif choice == "2":
            try:
                product_id = int(input("Product ID: "))
                quantity = int(input("Quantity: "))
                product = product_service.search_product_by_id(product_id)
                cart_service.add_to_cart(user.user_id,product_id,product.product_name,quantity)
                print(f"Product added to cart successfully")
            except NotExistError as e:
                print(e)
            except ValueError as e:
                print(e)
            except InsufficientError as e:
                print(e)

        elif choice == "3":
            try:
                product_id = int(input("Product ID: "))
                cart_service.remove_from_cart(user.user_id,product_id)
                print("Product removed successfully")
            except ValueError as e:
                print(e)

        elif choice == "4":
            try:
                cart = cart_service.get_cart(user.user_id)
                cart_service.display(cart)
            except NotExistError as e:
                print(e)

        elif choice == "5":
            try:
                cart , total, discount, final_amount = order_service.checkout(user.user_id)
                print("Checkout: ")
                print("==============================")
                print(f"Total amount : {total}")
                print(f"Discount     : {discount}")
                print("------------------------------")
                print(f"Final amount : {final_amount}")
                print("==============================")
            except ValueError as e:
                print(e)
        
        elif choice == "6":
            try:
                order_id = order_service.place_order(user.user_id)
                payment_id = payment_service.process_payment(order_id)
                print("==============================")
                print(f"Order placed")
                print(f"Order ID : {order_id}")
                print(f"Payment ID : {payment_id}")
                print("==============================")
            except ValueError as e:
                print(e)

        elif choice == "7":
            try:
                order_id = int(input("Enter Order ID: "))
                pay = payment_service.view_details(order_id)
                payment_service.display(pay)
            except NotExistError as e:
                print(e)

        elif choice == "8":
            try:
                order_id = int(input("Enter Order ID: "))
                order_service.cancel_order(order_id)
                print("======================================================")
                print(f"Order with order ID {order_id} cancelled successfully")
                print("======================================================")
            except ValueError as e:
                print(e)
            except NotExistError as e:
                print(e)

        elif choice == "9":
            try:
                order_id = int(input("Enter Order ID: "))
                reason = input("Reason for return: ")
                return_service.process_return(order_id,reason)
                payment_service.process_refund(order_id)
                print("================================================")
                print(f"Order will be returned in 4-5 working days")
                print("=================================================")
            except ValueError as e:
                print(e)
            except NotExistError as e:
                print(e)
            except InsufficientError as e:
                print(e)

        elif choice == "10":
            try:
                order_id = int(input("Order ID: "))
                status = order_service.order_status(order_id)
                print(f"Order status : {status}")
            except ValueError as e:
                print(e)

        elif choice == "11":
            try:
                order_service.display_order_history(user.user_id)
            except ValueError as e:
                print(e)

        elif choice == "12":
            print("User logged out successfully.")
            break

        else:
            print("Enter valid choice")

def admin_menu():
    while True:
        print("=====================")
        print(" ADMIN DASHBOARD ")
        print("---------------------")
        print("1. Add Product")
        print("2. Search Product")
        print("3. Add Inventory")
        print("4. View Inventory")
        print("5. Update Inventory")
        print("6. View Order")
        print("7. Update Order Status")
        print("8. Update Payment Status")
        print("9. Logout")
        print("=====================")

        choice = input("Enter choice: ")

        if choice == "1":
            try:
                print("Add product- ")
                product_name = input("Product name: ").strip().lower()
                category = input("Category : ").strip().lower()     #('phone', 'laptop')
                product_description = input("Product description: ")
                unit_price = float(input("Unit price of product: "))
                product_id = product_service.add_product(product_name,category,product_description,unit_price)
                print(f"Product {product_name} added successfully.")
            except ValueError as e:
                print(e)

        elif choice == "2":
            try:
                print("Search product-")
                product_name = input("Product name: ").strip().lower()
                products = product_service.search_product_by_name(product_name)
                product_service.display(products)
            except ValueError as e:
                print(e)
            except ProductSearchError as e:
                print(e)

        elif choice == "3":
            try:
                print("Add Inventory-")
                product_id = int(input("Product ID: "))
                quantity = int(input("Quantity: "))
                inventory_service.add_inventory(product_id,quantity)
                print(f"Product {product_id} added to inventory ")
            except ValueError as e:
                print(e)
            except NotExistError as e:
                print(e)

        elif choice == "4":
            try:
                product_id = int(input("Product ID: "))
                inventory = inventory_service.get_inventory(product_id)
                print(f"Product : {product_id}    -->    Quantity : {inventory.quantity}")
            except ValueError as e:
                print(e)
            except NotExistError as e:
                print(e)

        elif choice == "5":
            try:
                print("Update inventory-")
                product_id = int(input("Product ID: "))
                quantity = int(input("New quantity: "))
                inventory_service.update_inventory(product_id,quantity)
                print(f"Product {product_id} updated to Quantity {quantity}")
            except ValueError as e:
                print(e)
            except NotExistError as e:
                print(e)
            except InsufficientError as e:
                print(e)

        elif choice == "6":
            try:
                print("View Order-")
                order_id = int(input("Order ID: "))
                order = order_service.get_order(order_id)
                order_service.display_order(order)
            except ValueError as e:
                print(e)
            except NotExistError as e:
                print(e)

        elif choice == "7":
            try:
                print("Update order status-")
                order_id = int(input("Order ID: "))
                status = input("Enter new status: ").lower()
                order_service.update_status(order_id,status)
            except ValueError as e:
                print(e)
            except NotExistError as e:
                print(e)

        elif choice =="8":
            try:
                print("Update payment status-")
                payment_id = int(input("Payment ID: ").strip())
                valid_statuses = ["pending", "success", "refunded", "failed"]
                print(valid_statuses)
                status = input("New Status: ").strip().lower()
                payment_service.update_status(payment_id, status)
                print(f"Payment {payment_id} status updated to '{status}'.")
                
            except ValueError as e:
                print(e)  

        elif choice == "9":
            print("User logged out successfully.")
            break

        else:
            print("Invalid choice.")


while True:
    print("1.Register new user")
    print("2.Login")
    print("3.Exit")
    op = input("Enter choice: ")

    if op == "1":
        try:
            print("Enter details: ")
            user_name = input("User name: ")
            email = input("Email: ")
            password = input("Password: ")

            print("\nRegister as:")
            print("1.Customer")
            print("2.Admin")
            role = input("Role: ")

            auth_service.register(user_name,email,password,role)
            print("-------------------------------")
            print(f"{user_name} registered successfully")
            print("-------------------------------")
        except ValueError as e:
            print(e)
        except EmailFormattingError as e:
            print(e)
        except UserAlreadyExistsError as e:
            print(e)
        except InvalidCredentialsError as e:
            print(e)

    elif op == "2":
        try:
            print("Enter Login details: ")
            email = input("Email: ")
            password = input("Password: ")
            user = auth_service.login(email,password)
            if user.role == "customer":
                customer_menu(user)
            else:
                admin_menu()
        except ValueError as e:
            print(e)
        except EmailFormattingError as e:
            print(e)
        except UserNotFoundError as e:
            print(e)
        except InvalidCredentialsError as e:
            print(e)

    elif op == "3":
        break

    else:
        print("Enter valid choice")

db.close()