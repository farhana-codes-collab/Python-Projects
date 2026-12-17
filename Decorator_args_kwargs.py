# Smart Order Management System Using Decorators , args , kwargs
def order_tracker(func):
    def wrapper():
        print("Order Processing Started")
        func()
        print("Order Processing Completed")
    return wrapper
@order_tracker
def place_order():
    print("Your Order has been placed")
place_order()


def order_details(*args, **kwargs):
    print("Products:")
    for products in args:
        print(products)

    print ("Customer Information:")
    for key, value in kwargs.items():
        print(key, ":" , value)

order_details(
    "Laptop",
    "Mouse",
    "Keyboard",

    customer = "Ali",
    city = "Karachi",
    payment = "Cash"
)


