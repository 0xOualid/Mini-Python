### Stock Manager ###

# ---------- Helper Functions ----------

def get_positive_integer(message):
    """Ask the user for a positive integer."""
    while True:
        try:
            value = int(input(message))

            if value < 0:
                print("Number cannot be negative.")
            else:
                return value

        except ValueError:
            print("Invalid input. Please enter a number.")


def find_product(stock, product_name):
    """Check if product exists in stock."""
    return product_name in stock


# ---------- Initial Setup ----------

stock = {}

number_of_products = get_positive_integer(
    "Enter the number of products: "
)

for i in range(number_of_products):

    print(f"\nProduct {i + 1}")

    name = input("Enter product name: ").strip()

    quantity = get_positive_integer(
        "Enter quantity: "
    )

    stock[name] = quantity


# ---------- Menu Loop ----------

while True:

    print("\n========= MENU =========")
    print("1. Display stock")
    print("2. Add stock")
    print("3. Remove stock")
    print("4. Search product")
    print("5. Quit")

    choice = get_positive_integer(
        "Choose an option: "
    )


# ---------- Option 1 ----------

    if choice == 1:

        if len(stock) == 0:
            print("Stock is empty.")

        else:
            print("\n--- Current Stock ---")

            for product, quantity in stock.items():
                print(f"{product} : {quantity}")


# ---------- Option 2 ----------

    elif choice == 2:

        product = input("Enter product name: ").strip()

        quantity = get_positive_integer(
            "Enter quantity to add: "
        )

        if find_product(stock, product):

            stock[product] += quantity

        else:

            stock[product] = quantity

        print("Stock updated.")


# ---------- Option 3 ----------

    elif choice == 3:

        product = input("Enter product name to remove: ").strip()

        if find_product(stock, product):

            quantity = get_positive_integer(
                "Enter quantity to remove: "
            )

            if quantity > stock[product]:

                print("Not enough quantity in stock.")

            else:

                stock[product] -= quantity

                if stock[product] == 0:
                    del stock[product]
                    print("Product removed from stock.")

                else:
                    print("Stock updated.")

        else:
            print("Product not found.")


# ---------- Option 4 ----------

    elif choice == 4:

        product = input("Enter product name to search: ").strip()

        if find_product(stock, product):

            print(f"Quantity : {stock[product]}")

        else:

            print("Product not found.")


# ---------- Option 5 ----------

    elif choice == 5:

        print("Program ended.")
        break


# ---------- Invalid Choice ----------

    else:

        print("Invalid choice.")

