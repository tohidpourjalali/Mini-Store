# Import necessary modules for customer CLI functionality
import sys, time
from getpass import getpass
from store.store import Store
from users.users import UserManager, Customer
from store.models import Cart
from persistence.persistence import save_user_data  # Import save_user_data for saving customer data
from cli.cli_utils import prompt_int, pause

# Handle customer login or account creation
def customer_login(users: UserManager) -> Customer:
    print("\n--------------------\n🛍️ CUSTOMER PORTAL\n--------------------")
    username = input("Username (new users will be created): ").strip()
    if not username:
        raise ValueError("Username cannot be empty.")
    password = getpass("Password: ") if sys.stdin.isatty() else input("Password: ")
    if not password:
        raise ValueError("Password cannot be empty.")
    try:
        cust = users.ensure_customer(username, password)  # Create or verify customer
        users.record_login(cust)  # Log the login event
        print(f"Hello, {cust.username}!")
        return cust
    except ValueError as e:
        print(f"Login error: {e}")
        raise

# Display available products in the store
def show_products(store: Store) -> None:
    print("Available products:")
    products = store.list_products()
    if not products:
        print("  (No products available)")
        return
    for idx, p in enumerate(products, start=1):
        print(f"[{idx}] {p.display()}  [Category: {p.category}]")

# Customer menu for shopping actions
def customer_menu(store: Store, users: UserManager, customer: Customer) -> None:
    cart = Cart()  # Initialize a new cart for the customer
    while True:
        print("\n--------------------\n🛍️ CUSTOMER PORTAL\n--------------------")
        show_products(store)  # Show available products
        print("\nWhat would you like to do?")
        print("1. Add item to cart")
        print("2. Remove item from cart")
        print("3. View cart")
        print("4. Checkout")
        print("5. View order history")  # New option for order history
        print("6. Logout")
        choice = prompt_int("Enter choice: ")

        if choice == 1:
            # Add item to cart
            name = input("Enter product name: ").strip()
            if not name:
                print("Product name cannot be empty.")
                time.sleep(0.6)
                continue
            p = store.find_product(name)
            if not p:
                print("Product not found.")
                time.sleep(0.6)
                continue
            qty = prompt_int("Enter quantity: ")
            if qty <= 0:
                print("Quantity must be positive.")
                time.sleep(0.6)
                continue
            cart.add_to_cart(p, qty)
            time.sleep(0.6)
        elif choice == 2:
            # Remove item from cart
            name = input("Enter product name to remove: ").strip()
            if not name:
                print("Product name cannot be empty.")
                time.sleep(0.6)
                continue
            cart.remove_from_cart(name)
            time.sleep(0.6)
        elif choice == 3:
            # View cart contents
            lines, total = cart.view_cart()
            print("\n🛒 Your cart:")
            if not lines:
                print("  (Empty)")
            else:
                for line in lines:
                    print(line)
            print(f"\n💰 Total: ${total:.2f}")
            pause()
        elif choice == 4:
            # Checkout process
            if cart.is_empty():
                print("Your cart is empty.")
                time.sleep(0.6)
                continue
            lines, total = cart.view_cart()
            print("\n🧾 Final Checkout:")
            for line in lines:
                print(line)
            print(f"\n💳 Total amount due: ${total:.2f}")
            print("\n🎉 Thank you for shopping with us!")
            users.record_order(customer, cart.snapshot(), total)  # Record the order
            save_user_data(customer)  # Save customer data
            break
        elif choice == 5:
            # View order history
            print("\n📜 Order History:")
            if not customer.history:
                print("  (No orders yet)")
            else:
                for order in customer.history:
                    print(f"Order at {order['timestamp']}:")
                    for item in order['items']:
                        print(f" - {item['name']} x{item['quantity']} @ ${item['price']:.2f} = ${item['line_total']:.2f}")
                    print(f"Total: ${order['total']:.2f}\n")
            pause()
        elif choice == 6:
            # Logout and save customer data
            users.record_logout(customer)
            save_user_data(customer)  # Save customer data
            break
        else:
            # Handle invalid choice
            print("Invalid choice.")
            time.sleep(0.6)