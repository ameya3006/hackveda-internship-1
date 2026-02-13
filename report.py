def sales_report():
    print("\n SALES REPORT\n")

    try:
        with open("data/orders.txt", "r") as file:
            data = file.readlines()

            if not data:
                print("No orders found.")
                return

            for line in data:
                customer, product, quantity = line.strip().split(",")
                print(f"Customer: {customer}, Product: {product}, Quantity: {quantity}")

    except FileNotFoundError:
        print("Orders file not found.")
