total = 0

print("===== Expense Tracker =====")
print("Enter your expenses one by one.")
print("Type 'done' to finish.\n")

while True:
    expense = input("Enter expense: ")

    if expense.lower() == "done":
        break

    total += float(expense)

print("\nTotal Spent =", total)