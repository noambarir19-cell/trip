# Trip Fund 🧳

> Friends go on a trip. One pays for the food, another pays for the bus —
> and at the end, someone has to do the math. This program does it.

**Trip Fund** is a small Python program that splits trip expenses
between friends. Every expense is split equally between all the
friends, and the program shows each friend's balance and exactly
who should pay whom to settle up.

![Python](https://img.shields.io/badge/Python-3-blue)
![No dependencies](https://img.shields.io/badge/dependencies-none-green)

## ✨ Features

- **Add friends** to the trip, with duplicate and empty-name checks
- **Add expenses** — who paid, for what, and how much
- **Show expenses** — a numbered list with the total
- **Show balances** — who gets money back, who owes, and who is settled
- **Remove an expense** by its number in the list
- **Settle up** — the payments that balance everyone out
- **Friendly error handling** — bad input shows a clear message,
  never a crash

## 🧮 How the calculation works

Every expense is split equally between **all** the friends.

```text
balance = what the friend paid − their share
share   = total expenses ÷ number of friends
```

Example: expenses total 180 and there are 3 friends, so each
friend's share is 60. A friend who paid 120 should get 60 back.
A friend who paid 60 is settled. A friend who paid nothing owes 60.

## ▶️ How to run

You need **Python 3**. No extra packages are required.

```bash
git clone https://github.com/noambarir19-cell/trip.git
cd trip
python main.py
```

> Data is kept in memory only. When you exit, it is deleted.

## 📋 Menu

| Option | What it does |
| --- | --- |
| `1` Add friend | Enter a name and add it to the trip |
| `2` Add expense | Enter who paid, for what, and how much |
| `3` Show expenses | Show all expenses and the total |
| `4` Show balances | Show who gets, who owes, or who is settled |
| `5` Remove expense | Enter an expense number and remove it |
| `6` Settle up | Show who pays whom, until everyone is settled |
| `0` Exit | Exit the program |

## 💻 Example run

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

## ⚠️ Error handling

The user can type anything — the program answers with a clear
message and keeps running. For example:

```text
Choose: 2
Error: No friends in the trip

Choose: 1
Name: Avi
Error: Avi is already in the trip

Choose: 2
Who paid? Moshe
For what? Food
Amount: 50
Error: Moshe is not in the trip

Choose: 5
Expense number: x
Please enter a whole number
Expense number: 9
Error: There is no expense number 9

Choose: 9
Error: Invalid choice
```

Bad input never changes the data.

## 🗂️ Project structure

Each file has one job, so one part can change without touching
the others:

| File | Role | Not allowed |
| --- | --- | --- |
| `trip.py` | The logic: adding, validation, calculations | `print`, `input` |
| `ui.py` | Talking to the user: menu, input, printing | Calculations |
| `main.py` | Connecting: reads the choice, calls `trip.py`, passes results to `ui.py` | Calculations, validation |
| `PLAN.md` | The original plan for the project | — |

Data is passed to functions as parameters. No `global` variables.

Friends are stored as a list of names, and each expense is a
dictionary:

```python
list_name = ["avi", "dani", "yossi"]

list_expend = [
    {"name": "Food", "amount": 120.0, "paid_by": "avi"},
    {"name": "Bus tickets", "amount": 60.0, "paid_by": "dani"},
]
```

## 👥 Authors

Built in pairs as a KodCode course project.
