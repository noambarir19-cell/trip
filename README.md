# Trip Fund

A small Python program that splits trip expenses between friends.
One friend pays for food, another pays for the bus, and at the end
the program shows who owes whom and how much.

Every expense is split equally between all the friends.
A friend's balance is what they paid minus their share:
positive means they should get money back, negative means they owe.

## How to run

You need Python 3. No extra packages are required.

```bash
git clone https://github.com/noambarir19-cell/trip.git
cd trip
python main.py
```

## Menu

| Option | What it does |
| --- | --- |
| 1. Add friend | Add a friend to the trip |
| 2. Add expense | Enter who paid, for what, and how much |
| 3. Show expenses | Show all expenses and the total |
| 4. Show balances | Show who gets money, who owes, and who is settled |
| 5. Remove expense | Remove an expense by its number in the list |
| 6. Settle up | Show who should pay whom, until everyone is settled |
| 0. Exit | Exit the program |

Data is kept in memory only. When you exit, it is deleted.

## Example run

```text
1. Add friend
2. Add expense
3. Show expenses
4. Show balances
5. Remove expense
6. Settle up
0. Exit
Choose: 1
Name: Avi
Choose: 1
Name: Dani
Choose: 1
Name: Yossi
Choose: 2
Who paid? Avi
For what? Food
Amount: 120
Choose: 2
Who paid? Dani
For what? Bus tickets
Amount: 60
Choose: 3
Total Expend 180.0
1. Food: 120.0 (avi)
2. Bus tickets: 60.0 (dani)
Choose: 4
avi gets 60.00
dani is settled
yossi owes 60.00
Choose: 6
yossi pays to avi 60.00
Choose: 0
Goodbye!
```

## Project structure

| File | Role |
| --- | --- |
| `main.py` | Connects everything: reads the menu choice and calls the right function |
| `trip.py` | The logic: adding friends and expenses, validation, and calculations |
| `ui.py` | Talking to the user: menu, input, and printing |
| `PLAN.md` | The original plan for the project |

## Error handling

Bad input does not crash the program. For example: an empty or
duplicate friend name, an expense paid by someone who is not in
the trip, a negative amount, or an expense number that does not
exist. The program shows a clear error message and keeps running.
