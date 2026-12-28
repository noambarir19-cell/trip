import trip
from ui import *
def main():
    list_expend =[]
    list_name = []
    while True :
        show_menu()
        choice = get_choice()
        if choice == "3":
            total = trip.calc_expense(trip.list_expend)
            print_expend(total)
            
        if choice == "0":
            print("Goodbye")
       

main()       