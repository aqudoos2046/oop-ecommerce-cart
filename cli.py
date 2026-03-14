from src.cart import ShoppingCart, Product

cart = ShoppingCart()

# Sample products
p1 = Product("P1","Laptop",1000)
p2 = Product("P2","Mouse",50)

cart.add(p1,1)
cart.add(p2,2)

print("Items in cart:")
for sku, name, qty, subtotal in cart.list_items():
    print(f"{name} x{qty} = ${subtotal}")

print(f"Total: ${cart.subtotal()}")
