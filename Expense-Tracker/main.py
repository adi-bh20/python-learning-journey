# Personal Finance Tool - Expense Tracker




expenseList = [] # List of expenses in form of dictionary
print("Welcome to Expense Tracker 💰")


while True:
    print("=====MENU=====")
    print("1. Add Expense")
    print("2. View all Expenses")
    print("3. View all Kharcha")
    print("4. Exit")

    choice = int(input("Enter your Choice :"))

    if(choice == 1):
        date = input("Enter date (dd/mm/yyyy):")
        category = input("Enter category :")
        description = input("Enter short description : ")
        amount = float(input("Enter amount :"))

        expense = {
        "date" : date,
        "category" : category,
        "description" : description,
        "amount" : amount
        }

        expenseList.append(expense)
        print("\nExpenses added successfully!")


    elif(choice == 2):
        if(len(expenseList) == 0):
            print("No expenses added.Make some expense.")
        else:
            print("=====Your Expenses=====")
            count = 1
            for eachexpense in expenseList:
                print(eachexpense)
                print(f"{count}. {eachexpense["date"]},{eachexpense["category"]},{eachexpense["description"]},{eachexpense["amount"]}")
                count += 1
    
    elif(choice == 3):
            total = 0
            for eachkharcha in expenseList:
                total += eachkharcha["amount"]

            print("\n Total expenses :",total)


    elif(choice == 4):
        print("Thank you for using our system.")
        print("Let's check your account summary\n")
        break
    else:
        print("INVALID CHOICE. TRY AGAIN")

income = float(input("Enter your total account balance: "))

total_expense = float(input("Enter your total expense: "))

remaining_balance = income - total_expense

print("\n----- Account Summary -----")
print("Initial Balance: ", income)
print("Total Expense: ", total_expense)
print("Remaining Balance: ", remaining_balance)

if remaining_balance > 0:
    print("You still have money in your account!")
elif remaining_balance == 0:
    print("Your account balance is zero.")
else:
    print("Warning! You have exceeded your budget.")
    


