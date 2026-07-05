# -------------------------------
# EXPENSE TRACKER
# DecodeLabs - Project 2
# -------------------------------

total = 0

while True:
    print("\n====== Expense Tracker ======")
    print("1. Add Expense")
    print("2. View Total Expense")
    print("3. Exit")

    choice = input("Enter your choice (1-3): ")

    if choice == "1":
        try:
            expense = float(input("Enter expense amount: ₹"))
            total = total + expense
            print("✅ Expense added successfully!")
        except ValueError:
            print("❌ Please enter a valid number.")

    elif choice == "2":
        print(f"\n💰 Total Expense: ₹{total:.2f}")

    elif choice == "3":
        print("\nThank you for using Expense Tracker!")
        break

    else:
        print("❌ Invalid choice. Please try again.")