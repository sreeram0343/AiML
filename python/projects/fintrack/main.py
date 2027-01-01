print("========== FINTRACK AI ==========")
print("Welcome to FinTrack, your AI Expense Tracker\n")

expense_name: str = input("Enter expense name: ")
expense_amount: int = int(input("Enter expense amount: "))
expense_category: str = input("Enter expense category: ")
monthly_budget: int = int(input("Enter monthly budget: "))

remaining_budget: int = monthly_budget - expense_amount

print("\n========== EXPENSE SUMMARY ==========\n")
print(f"Expense Name     : {expense_name}")
print(f"Expense Category : {expense_category}")
print(f"Expense Amount   : ₹{expense_amount:,.2f}")
print(f"Monthly Budget   : ₹{monthly_budget:,.2f}")
print(f"Remaining Budget : ₹{remaining_budget:,.2f}")
print("\n=====================================")
