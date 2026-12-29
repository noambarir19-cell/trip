def show_menu():
    print("1. Add friend")
    print("2. Add expense")
    print("3. Show expenses")
    print("4. Show balances")
    print("5. Remove expense")
    print("6. Settle up")
    print("0. Exit")


def get_choice():
    return input("Choose: ")


def get_friend_name():
    return input("Name: ")


def show_error(message):
    print(f"Error: {message}")


def print_expend(total):
    print(f"Total Expend {total}")    


def get_expense_details():
    paid_by = input("Who paid? ")
    name = input("For what? ")
    amount = input("Amount: ")

    return paid_by, name, amount

