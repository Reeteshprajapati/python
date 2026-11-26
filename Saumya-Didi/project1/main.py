#Expence Tracker
expensesList =[]
print("Welcome to expence Tracker :")

while True:
    print("===Menu===")
    print("1.Add Expense")
    print("2.View All ExpensesList")
    print("3.View Total ")
    print("4.Exit")

    choice = int(input("Please Enter Your Choice : "))

#Add Expense
    if(choice==1):
        date = input("Enter a Date ")
        category = input("kis type ka kharcha kiya such as cloths,car ")
        description = input("Enter Details ")
        amount = float(input("Enter a amount : "))

        expense = {
            "date":date,
            "category":category,
            "description":description,
            "amount":amount
        }

        expensesList.append(expense)
        print("---------------------------------------")
        print("\nExpensesList is added successfully! ")
        print("---------------------------------------")
#2. View All Expense
    elif(choice==2):
        if(len(expensesList)==0):
            print("---------------------------------------")
            print("NO ExpensesList Added. Jao pehle Kharcha karo broo. ")
            print("---------------------------------------")
        else:
            print("---------------------------------------")
            print("ye h aapka sara expensesList ")
            print("---------------------------------------")
            count=1
            for eachkharcha in expensesList:
                print(f"kharcha Number {count} -> {eachkharcha ["date"]}, {eachkharcha["category"]}, {eachkharcha["description"], {eachkharcha["amount"]}}")
                print("---------------------------------------")
#3.View TotalSpending
    elif(choice == 3):
        total =0 
        for eachkrcha in expensesList:
            total = total + eachkrcha["amount"]
        print("-----------------------------")
        print("\n Total kharcha ", total)
        print("-----------------------------")
#4.Exit
    elif(choice==4):
        print("---------------------------")
        print("Dhanyawad !")
        print("---------------------------")
        break
    else:
        print("---------------------------")
        print("Invalid Choice!")
        print("---------------------------")

