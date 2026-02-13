def add_product():
    name = input("Enter product name: ")
    price = float(input("Enter product price: "))

    with open("data/products.txt", "a") as file:
        file.write(f"{name},{price}\n")

    print("Product added successfully")
