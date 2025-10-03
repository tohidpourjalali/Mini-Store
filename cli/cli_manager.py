# Import necessary modules for manager CLI functionality
import sys, time
from getpass import getpass
from store.store import Store
from users.users import UserManager
from cli.cli_utils import print_header, prompt_int, prompt_float, pause

# Handle manager login
def manager_login(users: UserManager) -> bool:
    print_header("🔐 Store Manager Login")
    username = input("Username: ").strip()
    if not username:
        print("Username cannot be empty.")
        return False
    password = getpass("Password: ") if sys.stdin.isatty() else input("Password: ")
    if not password:
        print("Password cannot be empty.")
        return False
    if users.verify_manager(username, password):
        print("\n✅ Login successful! Welcome, Manager.")
        return True
    print("\n❌ Login failed! Please try again or return to main menu.")
    return False

# Manager menu for product management
def manager_menu(store: Store) -> None:
    while True:
        print_header("📦 Product Management")
        print("1. Add product")
        print("2. List products")
        print("3. Remove product")
        print("4. Edit product")  # New option for editing products
        print("5. Back to main menu")
        choice = prompt_int("Enter choice: ")

        if choice == 1:
            while True:
                name = input("Enter product name (or 'done' to finish): ").strip()
                if name.lower() == "done":
                    break
                if not name:
                    print("Product name cannot be empty.")
                    continue
                price = prompt_float("Enter product price: ")
                stock = prompt_int("Enter product stock quantity: ")
                category = input("Enter category (optional): ").strip() or "General"
                try:
                    store.add_product(name=name, price=price, stock=stock, category=category)
                except ValueError as e:
                    print(f"Error: {e}")
            print("Returning to manager menu...")
        elif choice == 2:
            print_header("📋 Products")
            products = store.list_products()
            if not products:
                print("No products yet.")
            else:
                for idx, p in enumerate(products, start=1):
                    print(f"[{idx}] {p.display()}  [Category: {p.category}]")
            pause()
        elif choice == 3:
            name = input("Enter product name to remove: ").strip()
            if store.remove_product(name):
                print("Product removed.")
            else:
                print("Product not found.")
            time.sleep(0.6)
        elif choice == 4:
            name = input("Enter product name to edit: ").strip()
            if not name:
                print("Product name cannot be empty.")
                time.sleep(0.6)
                continue
            product = store.find_product(name)
            if not product:
                print("Product not found.")
                time.sleep(0.6)
                continue
            new_name = input(f"Enter new name (leave blank to keep '{product.name}'): ").strip() or product.name
            new_price = input(f"Enter new price (leave blank to keep ${product.price:.2f}): ").strip()
            new_price = float(new_price) if new_price else product.price
            new_stock = input(f"Enter new stock (leave blank to keep {product.stock}): ").strip()
            new_stock = int(new_stock) if new_stock else product.stock
            new_category = input(f"Enter new category (leave blank to keep '{product.category}'): ").strip() or product.category
            try:
                store.add_product(name=new_name, price=new_price, stock=new_stock, category=new_category)
                if new_name.lower() != name.lower():
                    store.remove_product(name)  # Remove old product if name changed
                print("Product updated successfully.")
            except ValueError as e:
                print(f"Error: {e}")
            time.sleep(0.6)
        elif choice == 5:
            break
        else:
            print("Invalid choice.")
            time.sleep(0.6)