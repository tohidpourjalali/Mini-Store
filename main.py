# Import necessary modules for the application
from store.store import Store  # Manages store inventory and operations
from users.users import UserManager  # Handles user management and authentication
from persistence.persistence import load_all, save_all  # Manages data persistence (loading/saving)
from cli.cli_manager import manager_login, manager_menu  # CLI functions for manager role
from cli.cli_customer import customer_login, customer_menu  # CLI functions for customer role
from cli.cli_utils import select_role, pause  # Utility functions for CLI interactions
import time  # Used for adding delays in the application

# Main function to run the application
def main() -> None:
    # Initialize the store and user manager
    store = Store()  # Create a new Store instance for inventory management
    users = UserManager()  # Create a new UserManager instance for user handling
    
    # Load existing data into store and users
    load_all(store, users)  # Load persisted data from storage
    
    # Main application loop
    while True:
        try:
            # Prompt user to select a role (manager, customer, or exit)
            choice = select_role()
        except KeyboardInterrupt:
            # Handle Ctrl+C to exit gracefully
            print("\nExiting...")
            break
        
        if choice == 1:
            # Manager login flow
            if manager_login(users):  # Authenticate manager
                manager_menu(store)  # Show manager menu for store operations
                save_all(store, users)  # Save changes to storage
        elif choice == 2:
            # Customer login flow
            try:
                customer = customer_login(users)  # Authenticate customer
            except Exception:
                # Handle login errors and pause before continuing
                pause()
                continue
            customer_menu(store, users, customer)  # Show customer menu
            save_all(store, users)  # Save changes to storage
        elif choice == 3:
            # Exit the application
            print("\n👋 Goodbye! See you next time.")
            save_all(store, users)  # Save data before exiting
            break
        else:
            # Handle invalid role selection
            print("Invalid choice.")
            time.sleep(0.6)  # Brief pause for user feedback

# Entry point for the application
if __name__ == "__main__":
    main()