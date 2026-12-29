import trip
from ui import *
from trip import *

def main():
    list_expend =[]
    list_name = []
    while True :
        show_menu()
        choice = get_choice()

        
            
        
       

        if choice == "0":
            print("Goodbye!")
            break
        elif choice == "1":
            try :
                name = get_friend_name().strip()
                add_friend(list_name,name)
            except ValueError as error:
                show_error(error)

        elif choice == "2":
            try:
                paid_by = input("Who paid? ")
                name = input("For what? ")
                amount = float(input("Amount: "))

                add_expense(
                    list_name,
                    list_expend,
                    paid_by,
                    name,
                    amount
          elif choice == "3":
            total = trip.calc_expense(trip.list_expend)
            print_expend(total)
               

            except ValueError as error:
                print(f"Error: {error}")

    




if __name__ == "__main__":
    main()      