from __future__ import annotations
from dataclasses import dataclass, asdict
from typing import Dict, List

@dataclass
class Product:
    name: str
    price: float
    stock: int
    category: str = "General"

    def __post_init__(self):
        if self.price < 0:
            raise ValueError("Price cannot be negative")
        if self.stock < 0:
            raise ValueError("Stock cannot be negative")
        self.name = self.name.strip()
        self.category = self.category.strip() or "General"

    def display(self) -> str:
        return f"{self.name} - ${self.price:.2f} (Stock: {self.stock})"

    def to_dict(self) -> dict:
        return asdict(self)

    @staticmethod
    def from_dict(d: dict) -> "Product":
        return Product(**d)


@dataclass
class CartItem:
    product: Product
    quantity: int

    def line_total(self) -> float:
        return self.product.price * self.quantity


class Cart:
    def __init__(self) -> None:
        self.items: Dict[str, CartItem] = {}

    def add_to_cart(self, product: Product, quantity: int) -> bool:
        if quantity <= 0:
            print("Quantity must be positive.")
            return False
        if product.stock < quantity:
            print("Not enough stock available.")
            return False
        key = product.name.lower()
        if key in self.items:
            self.items[key].quantity += quantity
        else:
            self.items[key] = CartItem(product=product, quantity=quantity)
        product.stock -= quantity
        print(f"✅ Added {quantity} x {product.name} to cart.")
        return True

    def remove_from_cart(self, product_name: str) -> bool:
        key = product_name.strip().lower()
        if key not in self.items:
            print("Item not found in cart.")
            return False
        item = self.items.pop(key)
        item.product.stock += item.quantity
        print(f"🗑️ Removed {item.product.name} from cart.")
        return True

    def view_cart(self):
        lines = []
        total = 0.0
        for ci in self.items.values():
            lt = ci.line_total()
            lines.append(f" - {ci.product.name} x{ci.quantity} - ${lt:.2f}")
            total += lt
        return lines, total

    def total_price(self) -> float:
        return sum(ci.line_total() for ci in self.items.values())

    def is_empty(self) -> bool:
        return not self.items

    def snapshot(self) -> List[dict]:
        return [{"name": ci.product.name, "price": ci.product.price, "quantity": ci.quantity, "line_total": round(ci.line_total(), 2)} for ci in self.items.values()]
