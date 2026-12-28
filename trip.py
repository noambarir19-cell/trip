list_expend =[{"name":"elazar"  , "expend": 50 , "what":"food"}, 
              {"name":"noam", "expend": 80, "what": "water"  }  ]
def calc_expense(list_expend):
    total = 0
    for expense in list_expend:
        total += expense["expend"]
    return total

