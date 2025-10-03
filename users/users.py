from __future__ import annotations
from dataclasses import dataclass, asdict
from datetime import datetime
from typing import Dict, List

@dataclass
class Customer:
    username: str
    password_hash: str
    history: List[dict]
    login_history: List[str]  # Track login and logout times

    def to_dict(self) -> dict:
        return asdict(self)

    @staticmethod
    def from_dict(d: dict) -> "Customer":
        return Customer(username=d["username"], password_hash=d["password_hash"],
                         history=d.get("history", []), login_history=d.get("login_history", []))

def _hash_password(pw: str) -> str:
    import hashlib
    return hashlib.sha256(pw.encode("utf-8")).hexdigest()

class UserManager:
    def __init__(self) -> None:
        self.manager_user = "admin"
        self.manager_pass = "1234"
        self.customers: Dict[str, Customer] = {}

    def verify_manager(self, username: str, password: str) -> bool:
        return username == self.manager_user and password == self.manager_pass

    def ensure_customer(self, username: str, password: str) -> Customer:
        key = username.strip().lower()
        if key in self.customers:
            cust = self.customers[key]
            if cust.password_hash != _hash_password(password):
                raise ValueError("Invalid password for existing user")
            return cust
        cust = Customer(username=username.strip(), password_hash=_hash_password(password), history=[],
                        login_history=[])
        self.customers[key] = cust
        return cust

    def record_order(self, customer: Customer, items: List[dict], total: float) -> None:
        order = {"timestamp": datetime.now().isoformat(timespec="seconds"),
                 "items": items, "total": round(total, 2)}
        customer.history.append(order)

    def record_login(self, customer: Customer) -> None:
        login_time = datetime.now().isoformat(timespec="seconds")
        customer.login_history.append(f"Login at {login_time}")
        print(f"{customer.username} logged in at {login_time}")

    def record_logout(self, customer: Customer) -> None:
        logout_time = datetime.now().isoformat(timespec="seconds")
        customer.login_history.append(f"Logout at {logout_time}")
        print(f"{customer.username} logged out at {logout_time}")

    def to_dict(self) -> dict:
        return {"customers": [c.to_dict() for c in self.customers.values()]}

    def load_from_dict(self, data: dict) -> None:
        self.customers.clear()
        for d in data.get("customers", []):
            c = Customer.from_dict(d)
            self.customers[c.username.lower()] = c
