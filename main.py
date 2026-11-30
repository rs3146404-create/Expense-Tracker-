import add_expense
import view
import total_amount
try:
    while True:
        user = int(input("--- Add Expense = 1 , View Amount = 2 , View All = 3  , Exit = 4 ---\n"))  
        if user == 1:
            try:
                catogary = input("Enter Catogary : ")
                amount = int(input("Enter Amount : "))
                add_expense.add_expense(catogary,amount)
            except ValueError:
                print("Enter Catogary and Amount !!!")
                
        elif user == 2:
            user1 = int(input("View month = 1 , View week = 2 , View Catogary = 3 \n"))
            c = input("Enter : ")
            amu = total_amount.total()
            if user1 == 1:
                amu.month(int(c))
            elif user1 == 2:
                amu.week(int(c))
            elif user1 == 3:
                amu.catogary(c)
        elif user == 3:
            view.all()  
        else:
            print("")               
except ValueError:
    print("---Samthing Error---")
