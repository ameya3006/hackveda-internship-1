from customer import add_customer
from product import add_product
from order import place_order
from billing import generate_bill
from report import sales_report

while True:
    print("\n--- Hackveda Business Operations ---")
    print("1. Add Customer")
    print("2. Add Product")
    print("3. Place Order")
    print("4. Generate Bill")
    print("5. Sales Report")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_customer()
    elif choice == "2":
        add_product()
    elif choice == "3":
        place_order()
    elif choice == "4":
        generate_bill()
    elif choice == "5":
        sales_report()
    elif choice == "6":
        print("Exiting program")
        break
    else:
        print("Invalid choice")
