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
                paid_by = input("Who paid? ").lower()
                name = input("For what? ")
                amount = float(input("Amount: "))

                add_expense( list_name,list_expend,paid_by,name,amount)
                   
            except ValueError as error:
                 print(f"Error: {error}")
                
        elif choice == "3":
            total = trip.calc_expense(list_expend)
            print_expend(total, list_expend)

        elif choice == "4":
            if not list_name:
                show_error("No friends in the trip")
            else:
                balances = trip.calc_balances(list_name, list_expend)
                print_balances(balances)

        elif choice == "5":
            try:
                choice = get_what_to_pop()
                removed = pop_expend(list_expend,choice)
                print(f"removed: {removed} ")
            except ValueError as error:
                show_error(error)

        elif choice == "6":
            if not list_name:
                show_error("No friends in the trip")
            else:
                payments = trip.calc_settle(list_name, list_expend)
                print_settle(payments)

 
if __name__ == "__main__":
    main()      