from dataclasses import dataclass

# ----- Product and CartItem -----
@dataclass
class Product:
    sku: str
    name: str
    price: float

@dataclass
class CartItem:
    product: Product
    qty: int

    def subtotal(self):
        return self.product.price * self.qty

# ----- ShoppingCart -----
class ShoppingCart:

    def __init__(self):
        self.items = {}  # key = sku, value = CartItem

    def add(self, product, qty=1):
        if product.sku in self.items:
            self.items[product.sku].qty += qty
        else:
            self.items[product.sku] = CartItem(product, qty)

    def remove(self, sku):
        if sku in self.items:
            del self.items[sku]

    def subtotal(self):
        total = 0
        for item in self.items.values():
            total += item.subtotal()
        return total

    def list_items(self):
        return [(item.product.sku, item.product.name, item.qty, item.subtotal()) for item in self.items.values()]