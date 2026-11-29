from datetime import datetime #to indicate date and time of order
APP_NAME = "SUPERB TREATS!"
CURRENCY = "KES"
TAX_RATE = 0.05

MENU = {
    "sku1": {"name": "Rice", "price": 20.00},
    "sku2": {"name": "Pasta", "price": 55.00},
    "sku3": {"name": "Salad", "price": 24.50},
    "sku4": {"name": "Steak", "price": 120.50},
    "sku5": {"name": "Chicken", "price": 250.00},
    "sku6": {"name": "Fish", "price": 300.00},
    "sku7": {"name": "Vegetables", "price": 69.50},
    "sku8": {"name": "Soup", "price": 30.00},
    "sku9": {"name": "Bread", "price": 67.00},
    "sku10": {"name": "Dessert", "price": 88.50},
}

MENU_ACTIONS = {
    "1": "View Menu",
    "2": "Add an Item to Cart",
    "3": "Remove an Item from Cart",
    "4": "Modify a Cart's Item Quantity",
    "5": "View Cart",
    "6": "Checkout",
    "7": "Exit",
}

cart = {}


def money(amount):
    return f"{CURRENCY} {amount:.2f}"
def timestamp():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def show_actions():
    print("\nPlease select an option:")
    for key, value in MENU_ACTIONS.items():
        print(f"{key} : {value}")


def show_menu():
    print("\nMenu:")
    for sku, item in MENU.items():
        print(f"{sku} : {item['name']} - {money(item['price'])}")

def ask_yes_no(prompt):
    #Keep asking until the user answers y or n.
    while True:
        answer = input(prompt).strip().lower()
        if answer in ("y", "yes"):
            return True
        if answer in ("n", "no"):
            return False
        print("Please enter y or n.")

def read_sku(prompt="Enter the SKU of the item: "):
    return input(prompt).strip().lower()

def add_items_loop():
    show_menu()
    while True:
        sku = read_sku("Enter the SKU of the item (or press enter to go back): ")
        if sku == "":
            print("Returning to the main menu.")
            return
        if sku not in MENU:
            print("I am sorry, that item is not on the menu. Please try again.")
            continue

        quantity = read_quantity()
        add_to_cart(sku, quantity)

        if not ask_yes_no("Do you want to add more items? (y/n): "):
            return
def read_quantity(allow_zero=False):
    """Keep asking until the user enters a valid whole number."""
    minimum = 0 if allow_zero else 1
    while True:
        try:
            quantity = int(input("Enter the quantity: "))
        except ValueError:
            print("Please enter a whole number.")
            continue
        if quantity < minimum:
            print(f"Quantity must be at least {minimum}.")
            continue
        return quantity


def add_to_cart(sku, quantity):
    if sku not in MENU:
        print("I am sorry, that item is not on the menu.")
        return
    cart[sku] = cart.get(sku, 0) + quantity
    print(f"Item added to cart: {MENU[sku]['name']} x{quantity}")


def remove_from_cart(sku):
    if sku not in cart:
        print(f"I am sorry, {sku} is not in the cart.")
        return
    removed_qty = cart.pop(sku)
    print(f"Item removed from cart: {MENU[sku]['name']} x{removed_qty}")


def modify_cart(sku, quantity):
    if sku not in cart:
        print(f"I am sorry, {sku} is not in the cart.")
        return
    if quantity == 0:
        remove_from_cart(sku)
        return
    cart[sku] = quantity
    print(f"Item quantity updated: {MENU[sku]['name']} x{quantity}")


def view_cart():
    if not cart:
        print("Your cart is empty.")
        return
    print("\nItems in your cart:")
    subtotal = 0.0
    for sku, quantity in cart.items():
        line_total = MENU[sku]["price"] * quantity
        subtotal += line_total
        print(f"{MENU[sku]['name']} x{quantity} - {money(line_total)}")
    tax = subtotal * TAX_RATE
    print(f"Subtotal: {money(subtotal)}")
    print(f"Tax: {money(tax)}")
    print(f"Total: {money(subtotal + tax)}")


def checkout():
    if not cart:
        print("Your cart is empty, so there is nothing to check out.")
        return False
    print("Checking out...")
    print(f"Order time: {timestamp()}")
    view_cart()
    print("Thank you for your purchase. Enjoy your meal!\n")
    cart.clear()
    return True


def order_loop():
    print("Welcome to","***"+ APP_NAME+"***")
    show_menu()
    while True:
        show_actions()
        choice = input("Enter your choice (1-7): ").strip()
        if choice == "1":
            show_menu()
        elif choice == "2":
            add_items_loop()
            
        elif choice == "3":
            remove_from_cart(read_sku())
        elif choice == "4":
            modify_cart(read_sku(), read_quantity(allow_zero=True))
        elif choice == "5":
            view_cart()
        elif choice == "6":
            if checkout():
                break
        elif choice == "7":
            print("Exiting the application. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")


def main():
    order_loop()


if __name__ == "__main__":
    main()