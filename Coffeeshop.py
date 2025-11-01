def show_menu(menu):
    print("\nHere's our menu:")
    for i, (name, price) in enumerate(menu.items(), start=1):
        print(f"{i}. {name} - ₹{price}")
    print()

def take_order(menu):
    order = {}
    items = list(menu.keys())

 
    choice = input("Enter item numbers (e.g. 1 2 3 or 1,2,3 or 123): ")

    
    choice = choice.replace(",", " ")
    parts = choice.split()

   
    if len(parts) == 1 and parts[0].isdigit() and len(parts[0]) > 1:
        parts = list(parts[0])

    for part in parts:
        if not part.isdigit():
            print(f"Skipping invalid input: {part}")
            continue

        index = int(part)
        if index < 1 or index > len(items):
            print(f"Invalid item number: {index}")
            continue

        item_name = items[index - 1]
        try:
            qty = int(input(f"How many {item_name}? "))
        except ValueError:
            print("Invalid quantity. Using 1.")
            qty = 1

        order[item_name] = order.get(item_name, 0) + qty

    
    if not order:
        print("No valid items selected.")
        return

    print("\n🧾 Order Summary:")
    total = 0
    for item, qty in order.items():
        price = menu[item] * qty
        total += price
        print(f"{item} x{qty} = ₹{price}")
    print(f"\nTotal Bill: ₹{total}")

    try:
        money = int(input("Enter payment amount ₹"))
        if money >= total:
            print(f"Payment successful! Change: ₹{money - total}")
        else:
            print("Not enough money. Payment failed.")
    except ValueError:
        print("Invalid payment amount.")


def main():
    print("Welcome to Python Coffee Shop!")
    menu = {
        "Espresso": 50,
        "Latte": 80,
        "Cappuccino": 100,
        "Mocha": 120,
        "Cold Coffee": 70,
        "Americano": 90,
        "Macchiato": 110,
        "Black Coffee": 60,
        "Iced Latte": 95,
        "Caramel Frappe": 130
    }

    while True:
        show_menu(menu)
        take_order(menu)

        again = input("\nWould you like to order again? (yes/no): ").lower()
        if again != "yes":
            print("\nThank you for visiting! ☕ Come again soon!")
            break

main()