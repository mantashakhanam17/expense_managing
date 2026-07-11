expenses = []

while True:
    print("\n===== EXPENSE TRACKER =====")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Total Spending")
    print("4. Category-wise Spending")
    print("5. Highest Expense")
    print("6. Delete Expense")
    print("7. Exit")

    choice = input("Enter your choice: ")

    # Add Expense
    if choice == "1":
        name = input("Expense Name: ")
        amount = float(input("Amount: "))
        category = input("Category (Food, Travel, Shopping, etc.): ")

        expenses.append({
            "name": name,
            "amount": amount,
            "category": category
        })

        print("Expense Added Successfully!")

    # View Expenses
    elif choice == "2":
        if len(expenses) == 0:
            print("No Expenses Recorded.")
        else:
            print("\n--- Expense List ---")
            for i, expense in enumerate(expenses, start=1):
                print(
                    f"{i}. {expense['name']} | ₹{expense['amount']} | {expense['category']}"
                )

    # Total Spending
    elif choice == "3":
        total = sum(expense["amount"] for expense in expenses)
        print("Total Spending: ₹", total)

    # Category-wise Spending
    elif choice == "4":
        categories = {}

        for expense in expenses:
            cat = expense["category"]
            amt = expense["amount"]

            if cat in categories:
                categories[cat] += amt
            else:
                categories[cat] = amt

        print("\n--- Category Summary ---")
        for cat, amt in categories.items():
            print(cat, ": ₹", amt)

    # Highest Expense
    elif choice == "5":
        if len(expenses) == 0:
            print("No Expenses Recorded.")
        else:
            highest = max(expenses, key=lambda x: x["amount"])

            print("\nHighest Expense:")
            print("Name:", highest["name"])
            print("Amount: ₹", highest["amount"])
            print("Category:", highest["category"])

    # Delete Expense
    elif choice == "6":
        if len(expenses) == 0:
            print("No Expenses To Delete.")
        else:
            for i, expense in enumerate(expenses, start=1):
                print(f"{i}. {expense['name']}")

            delete_index = int(input("Enter expense number to delete: ")) - 1

            if 0 <= delete_index < len(expenses):
                removed = expenses.pop(delete_index)
                print(removed["name"], "deleted successfully!")
            else:
                print("Invalid Choice!")

    # Exit
    elif choice == "7":
        print("Thank You For Using Expense Tracker!")
        break

    else:
        print("Invalid Choice!")