def generate_bill():
    product_name = input("Enter product name: ")
    quantity = int(input("Enter quantity: "))

    price = None

    with open("data/products.txt", "r") as file:
        for line in file:
            name, p = line.strip().split(",")
            if name == product_name:
                price = float(p)
                break

    if price is None:
        print("Product not found")
        return

    total = price * quantity
    print(f"Total Bill Amount: ₹{total}")
