import time 
class add_expense:
    def __init__(self,catogary,amount):
        with open("Expense.csv","+a") as file:
            file.write(f'{time.ctime()},{catogary},{amount}\n')
            file.close()
