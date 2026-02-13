def place_order():
    customer = input("Enter customer name: ")
    product = input("Enter product name: ")
    quantity = input("Enter quantity: ")

    with open("data/orders.txt", "a") as file:
        file.write(f"{customer},{product},{quantity}\n")

    print("Order placed successfully")
