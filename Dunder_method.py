# Using Dunder Method Shopping Cart project

class ShoppingCart:

    def __init__  (self, owner,  products):
        self.owner = owner
        self.products = products

    def __str__ (self):
        return (f"{self.owner}'s cart: {self.products}")

    def __len__(self):
        return len(self.products)


cart1 = ShoppingCart("Ali" , ["Milk" , "Bread" , "Soda"])

print(cart1)
print("Total Products:" , len (cart1))