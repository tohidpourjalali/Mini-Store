import os

def clear() -> None:
    os.system("cls" if os.name == "nt" else "clear")

def pause(msg: str = "Press Enter to continue...") -> None:
    try:
        input(msg)
    except EOFError:
        pass

def print_header(title: str) -> None:
    print("-" * 32)
    print(title)
    print("-" * 32)

def prompt_float(prompt: str) -> float:
    while True:
        try:
            return float(input(prompt).strip())
        except ValueError:
            print("Please enter a valid number.")

def prompt_int(prompt: str) -> int:
    while True:
        try:
            return int(input(prompt).strip())
        except ValueError:
            print("Please enter a valid integer.")

def select_role() -> int:
    print("""\n=================================
🛍️  MINI STORE MANAGEMENT SYSTEM
=================================""")
    print("👋 Welcome! Please select your role:")
    print("1. Store Manager")
    print("2. Customer")
    print("3. Exit Program")
    return prompt_int("Enter choice: ")
