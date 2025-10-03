# Import necessary types and models
from typing import Dict, Optional, List
from store.models import Product

# Store class to manage inventory
class Store:
    def __init__(self) -> None:
        self.products: Dict[str, Product] = {}

    def add_product(self, name: str, price: float, stock: int, category: str = "General") -> Product:
        # Validate product name
        name = name.strip()
        if not name:
            raise ValueError("Product name cannot be empty.")
        key = name.lower()
        if key in self.products:
            p = self.products[key]
            p.price = price
            p.stock += stock
            p.category = category or p.category
        else:
            p = Product(name=name, price=price, stock=stock, category=category)
            self.products[key] = p
        print(f"✅ Product added/updated: {p.display()} [Category: {p.category}]")
        return p

    def list_products(self) -> List[Product]:
        return sorted(self.products.values(), key=lambda p: (p.category.lower(), p.name.lower()))

    def find_product(self, name: str) -> Optional[Product]:
        return self.products.get(name.strip().lower())

    def remove_product(self, name: str) -> bool:
        name = name.strip()
        if not name:
            return False
        key = name.lower()
        return self.products.pop(key, None) is not None

    def to_dict(self) -> dict:
        return {"products": [p.to_dict() for p in self.list_products()]}

    def load_from_dict(self, data: dict) -> None:
        self.products.clear()
        for d in data.get("products", []):
            p = Product.from_dict(d)
            self.products[p.name.lower()] = p