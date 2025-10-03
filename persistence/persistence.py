# Import necessary modules for data persistence
import json, os
from store.store import Store
from users.users import UserManager, Customer

DATA_FILE = "store_data.json"

# Load store and user data from a JSON file
def load_all(store: Store, users: UserManager, path: str = DATA_FILE) -> None:
    if not os.path.exists(path):
        print(f"Info: No existing data file found at {path}. Starting fresh.")
        return
    try:
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
        store.load_from_dict(data.get("store", {}))
        users.load_from_dict(data.get("users", {}))
    except json.JSONDecodeError:
        print(f"Error: Data file {path} is corrupted. Starting with empty data.")
    except Exception as e:
        print(f"Error: Failed to load data from {path}: {e}")

# Save store and user data to a JSON file
def save_all(store: Store, users: UserManager, path: str = DATA_FILE) -> None:
    try:
        data = {"store": store.to_dict(), "users": users.to_dict()}
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)
    except Exception as e:
        print(f"Error: Failed to save data to {path}: {e}")

# Save individual customer data to a JSON file
def save_user_data(customer: Customer) -> None:
    user_file = f"users/{customer.username}_data.json"
    try:
        os.makedirs("users", exist_ok=True)  # Ensure the users directory exists
        with open(user_file, "w", encoding="utf-8") as f:
            json.dump(customer.to_dict(), f, indent=2)
    except Exception as e:
        print(f"Error: Failed to save user data for {customer.username}: {e}")