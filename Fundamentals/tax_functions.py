### Tax Functions ###

def get_total(price, quantity):
    return price * quantity 


def apply_tax(total, tax_rate):
    return total + (total * tax_rate)


def print_receipt(final_amount):
    print(f"You owe: ${final_amount:.2f}")


def main():
    total = get_total(50, 3) 
    taxed = apply_tax(total, 0.08)

    print_receipt(taxed) 


main()

