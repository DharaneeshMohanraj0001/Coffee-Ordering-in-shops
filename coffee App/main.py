class Coffee:
    def __init__(self, name, price):
        self.name = name
        self.price = price


class OrderItem:
    def __init__(self, coffee, quantity):
        self.coffee = coffee
        self.quantity = quantity

    def item_total(self):
        return self.coffee.price * self.quantity


class Order:
    def __init__(self):
        self.items = []

    def add_item(self, coffee, quantity):
    
        for item in self.items:
            if item.coffee.name == coffee.name:
                item.quantity += quantity
                print(f"Updated {coffee.name} quantity to {item.quantity}.")
                return
      

      #append
        self.items.append(OrderItem(coffee, quantity))
        print(f"Added {quantity} x {coffee.name} to your order.")

    def total(self):
        return sum(item.item_total() for item in self.items)

    def show_order(self):
        if not self.items:
            print("No items in your order.")
            return

        print("\nYour Order:")
        for i, item in enumerate(self.items, 1):
            print(f"{i}. {item.coffee.name} x {item.quantity} - ${item.item_total():.2f}")
        print(f"Total: ${self.total():.2f}\n")

    def checkout(self):
        if not self.items:
            print("Your cart is empty.")
            return

        self.show_order()
        confirm = input("Proceed to checkout? (yes/no): ").strip().lower()

        if confirm == 'yes':
            print(" Your order is confirmed. Thank you, have a good vibe!")
            self.items.clear()
        else:
            print(" Your order was cancelled.")


def main():
    menu = [
        Coffee("Cappuccino", 2.5),
        Coffee("Americano", 3.5),
        Coffee("Black Coffee", 1.7),
        Coffee("Latte", 3.0),
        Coffee("Cold Coffee", 2.8),
        Coffee("Chocofilly Coffee", 4.0)
    ]

    order = Order()

    while True:
        print("\n--- Coffee Menu ---")
        for i, coffee in enumerate(menu, 1):
            print(f"{i}. {coffee.name} - ${coffee.price}")

        print("7. View Order")
        print("8. Checkout")
        print("9. Exit")

        choice = input("Choose an Option: ")

        if choice in ['1', '2', '3', '4', '5', '6']:
            coffee_choice = menu[int(choice) - 1]
            try:
                quantity = int(input(f"How many {coffee_choice.name}s would you like? "))
                if quantity > 0:
                    order.add_item(coffee_choice, quantity)
                else:
                    print("Quantity must be at least 1.")
            except ValueError:
                print("Please enter a valid number for quantity.")
        elif choice == '7':
            order.show_order()
        elif choice == '8':
            order.checkout()
        elif choice == '9':
            print(" Thanks for visiting! Goodbye.")
            break
        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
      