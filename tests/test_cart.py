import unittest
from src.cart import Product, ShoppingCart

class TestCart(unittest.TestCase):

    def setUp(self):
        self.cart = ShoppingCart()
        self.p1 = Product("P1","Laptop",1000)
        self.p2 = Product("P2","Mouse",50)

    def test_add_item(self):
        self.cart.add(self.p1,1)
        self.assertEqual(self.cart.items["P1"].qty,1)

    def test_add_same_item(self):
        self.cart.add(self.p1,1)
        self.cart.add(self.p1,2)
        self.assertEqual(self.cart.items["P1"].qty,3)

    def test_remove_item(self):
        self.cart.add(self.p1,1)
        self.cart.remove("P1")
        self.assertNotIn("P1", self.cart.items)

    def test_subtotal(self):
        self.cart.add(self.p1,1)
        self.cart.add(self.p2,2)
        self.assertEqual(self.cart.subtotal(),1100)

if __name__ == "__main__":
    unittest.main()