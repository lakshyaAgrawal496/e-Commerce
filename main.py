from getpass import getpass

from database.db import Database
from services.auth_service import AuthService
from services.cart_service import CartService
from services.inventory_service import InventoryService
from services.order_service import OrderService
from services.payment_service import PaymentService
from services.product_service import ProductService
from services.return_service import ReturnService
from exceptions.exception import AppError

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
        print("5. Preview Total (Checkout Preview)")
        print("6. Place Order & Pay")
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
            except AppError as e:
                print(e)
            except ValueError as e:
                print(e)

        elif choice == "2":
            try:
                product_id = int(input("Product ID: "))
                quantity = int(input("Quantity: "))
                cart_service.add_to_cart(user.user_id,product_id,quantity)
                print(f"Product added to cart successfully")
            except AppError as e:
                print(e)
            except ValueError as e:
                print(e)

        elif choice == "3":
            try:
                product_id = int(input("Product ID: "))
                cart_service.remove_from_cart(user.user_id,product_id)
                print("Product removed successfully")
            except AppError as e:
                print(e)
            except ValueError as e:
                print(e)

        elif choice == "4":
            try:
                cart = cart_service.get_cart(user.user_id)
                cart_service.display(cart)
            except AppError as e:
                print(e)

        elif choice == "5":
            try:
                cart , total, discount, final_amount = order_service.checkout(user.user_id)
                print("Checkout Preview: ")
                print("==============================")
                print(f"Total amount : {total}")
                print(f"Discount     : {discount}")
                print("------------------------------")
                print(f"Final amount : {final_amount}")
                print("==============================")
            except AppError as e:
                print(e)
            except ValueError as e:
                print(e)

        elif choice == "6":
            try:
                order_id = order_service.place_order(user.user_id)
            except AppError as e:
                print(e)
            except ValueError as e:
                print(e)
            else:
                try:
                    payment_id = payment_service.process_payment(order_id)
                except ValueError as e:
                    print(e)
                    try:
                        order_service.cancel_order(order_id, user.user_id)
                    except ValueError as e:
                        print(e)
                else:
                    print("==============================")
                    print(f"Order placed")
                    print(f"Order ID : {order_id}")
                    print(f"Payment ID : {payment_id}")
                    print("==============================")

        elif choice == "7":
            try:
                order_id = int(input("Enter Order ID: "))
                pay = payment_service.view_details(order_id, user.user_id)
                payment_service.display(pay)
            except AppError as e:
                print(e)
            except ValueError as e:
                print(e)

        elif choice == "8":
            try:
                order_id = int(input("Enter Order ID: "))
                order_service.cancel_order(order_id, user.user_id)
                print("======================================================")
                print(f"Order with order ID {order_id} cancelled successfully")
                print("======================================================")
            except AppError as e:
                print(e)
            except ValueError as e:
                print(e)

        elif choice == "9":
            try:
                order_id = int(input("Enter Order ID: "))
                reason = input("Reason for return: ")
                return_service.process_return(order_id,reason,user.user_id)
                print("================================================")
                print(f"Order will be returned in 4-5 working days")
                print("=================================================")
            except AppError as e:
                print(e)
            except ValueError as e:
                print(e)

        elif choice == "10":
            try:
                order_id = int(input("Order ID: "))
                status = order_service.order_status(order_id, user.user_id)
                print(f"Order status : {status}")
            except AppError as e:
                print(e)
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
        print("3. Create & Add Inventory")
        print("4. View Inventory")
        print("5. Update Inventory (quantity)")
        print("6. View all Orders")
        print("7. View specific Order")
        print("8. Update Order Status")
        print("9. Update Payment Status")
        print("10. Logout")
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
            except AppError as e:
                print(e)
            except ValueError as e:
                print(e)

        elif choice == "3":
            try:
                print("Add Inventory-")
                product_id = int(input("Product ID: "))
                quantity = int(input("Quantity: "))
                inventory_service.add_inventory(product_id,quantity)
                print(f"Product {product_id} added to inventory ")
            except AppError as e:
                print(e)
            except ValueError as e:
                print(e)

        elif choice == "4":
            try:
                product_id = int(input("Product ID: "))
                inventory = inventory_service.get_inventory(product_id)
                print(f"Product : {product_id}    -->    Quantity : {inventory.quantity}")
            except AppError as e:
                print(e)
            except ValueError as e:
                print(e)

        elif choice == "5":
            try:
                print("Set inventory-")
                product_id = int(input("Product ID: "))
                quantity = int(input("New quantity (absolute): "))
                inventory_service.set_inventory(product_id,quantity)
                print(f"Product {product_id} stock set to {quantity}")
            except AppError as e:
                print(e)
            except ValueError as e:
                print(e)

        elif choice == "6":
            try:
                order_service.display_all_orders()
            except AppError as e:
                print(e)
            except ValueError as e:
                print(e)

        elif choice == "7":
            try:
                print("View Order-")
                order_id = int(input("Order ID: "))
                order = order_service.get_order(order_id)
                order_service.print_order(order)
            except AppError as e:
                print(e)
            except ValueError as e:
                print(e)

        elif choice == "8":
            try:
                print("Update order status-")
                order_id = int(input("Order ID: "))
                status = input("Enter new status: ").lower()
                order_service.update_status(order_id,status)
            except AppError as e:
                print(e)
            except ValueError as e:
                print(e)

        elif choice =="9":
            try:
                print("Update payment status-")
                order_id = int(input("Order ID: "))
                user_id = int(input("User ID: "))
                pay = payment_service.view_details(order_id,user_id)
                valid_statuses = ["pending", "success", "refunded", "failed"]
                print(valid_statuses)
                status = input("New Status: ").strip().lower()
                payment_service.update_status(pay.payment_id, status)
                print(f"Payment {pay.payment_id} status updated to '{status}'.")

            except AppError as e:
                print(e)
            except ValueError as e:
                print(e)

        elif choice == "10":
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

            password = getpass("Password: ")

            print("\nRegister as:")
            print("1.Customer")
            print("2.Admin")
            role = input("Role: ")

            auth_service.register(user_name,email,password,role)
            print("-------------------------------")
            print(f"{user_name} registered successfully")
            print("-------------------------------")
        except AppError as e:
            print(e)
        except ValueError as e:
            print(e)

    elif op == "2":
        try:
            print("Enter Login details: ")
            email = input("Email: ")
            password = getpass("Password: ")
            user = auth_service.login(email,password)
            if user.role == "customer":
                customer_menu(user)
            else:
                admin_menu()
        except AppError as e:
            print(e)
        except ValueError as e:
            print(e)

    elif op == "3":
        break

    else:
        print("Enter valid choice")

db.close()
