# Home Bakery Order Management System

orders = []

def add_order():
    customer = input("Enter customer name: ")
    item = input("Enter bakery item: ")
    quantity = int(input("Enter quantity: "))
    selling_price = float(input("Enter selling price per item: "))
    cost_price = float(input("Enter cost price per item: "))

    total_sales = quantity * selling_price
    total_cost = quantity * cost_price
    profit = total_sales - total_cost

    order = {
        "Customer": customer,
        "Item": item,
        "Quantity": quantity,
        "Total Sales": total_sales,
        "Total Cost": total_cost,
        "Profit": profit
    }

    orders.append(order)
    print("\nOrder added successfully!\n")


def view_orders():
    if not orders:
        print("No orders available.\n")
        return

    print("\n--- Bakery Orders ---")
    for i, order in enumerate(orders, 1):
        print(f"\nOrder {i}")
        for key, value in order.items():
            print(f"{key}: {value}")


def total_profit():
    profit = sum(order["Profit"] for order in orders)
    print(f"\nTotal Profit: ₹{profit}\n")


def menu():
    while True:
        print("===== Home Bakery Management =====")
        print("1. Add Order")
        print("2. View Orders")
        print("3. View Total Profit")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_order()
        elif choice == "2":
            view_orders()
        elif choice == "3":
            total_profit()
        elif choice == "4":
            print("Exiting program...")
            break
        else:
            print("Invalid choice. Try again.\n")


menu()