from ui import *

def calc_expense(list_expend):
    total = 0
    for expense in list_expend:
        total += expense["amount"]
    return total

   





def add_friend(list_name:list,name:str):
    
    if name == "":
        raise ValueError("Name is empty")
    
    for friend in list_name:
        if friend.lower() == name.lower():
            raise ValueError(f"{name} is already in the trip")
    list_name.append(name)

def add_expense(list_name, list_expend, paid_by, name, amount):

    if len(list_name) == 0:
        raise ValueError("No friends in the trip")

    if paid_by not in list_name:
        raise ValueError(f"{paid_by} is not in the trip")

    if name.strip() == "":
        raise ValueError("Expense name is empty")

    if amount <= 0:
        raise ValueError("Amount must be positive")

    expense = {
        "name": name,
        "amount": amount,
        "paid_by": paid_by
    }

    list_expend.append(expense)


def pop_expend(list_expend,choice):
    
    if choice < 1 or choice > len(list_expend):
         raise ValueError(f"There is no expense number {choice}")

    removed = list_expend.pop(choice-1)
    return removed["name"]
   

def calc_balances(list_name, list_expend):
    total = calc_expense(list_expend)
    share = total / len(list_name)
    balances = {}
    for name in list_name :
        paid =0
        for expense in list_expend:
           if name == expense["paid_by"] :
               paid += expense["amount"]
        balances[name] = paid-share
    return balances


def calc_settle(list_name, list_expend):
    balances = calc_balances(list_name,list_expend)
    payments = []
    for name in list_name:
        while balances[name] <0 :
            for other in list_name :
                if balances[other] >0:
                        amount = min(-balances[name], balances[other])
                        payments.append({"from": name, "to": other, "amount": amount})
                        balances[name] += amount
                        balances[other] -= amount
                        break
    return payments

