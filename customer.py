def add_customer():
    name = input("Enter customer name: ")
    phone = input("Enter phone number: ")

    with open("data/customers.txt", "a") as file:
        file.write(f"{name},{phone}\n")

    print("Customer added successfully")
