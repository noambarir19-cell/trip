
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
    return input("Name: ").lower()


def show_error(message):
    print(f"Error: {message}")


def print_expend(total,list_expend):
    print(f"Total Expend {total}")    
    for exp in list_expend :
        print(f"{exp["name"]}: {exp["amount"]} ({exp["paid_by"]})")

def get_what_to_pop():
    
    return int(input("Expense number: "))
   
        



