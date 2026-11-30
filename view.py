class view:
    def __init__(self,user,nav,gaps):
        for i in range(len(user)):
            item = str(nav[i])
            gap = gaps[item]
                
            padding = gap + len(item)
            item = user[i]
            print(f"{item:>{padding}}", end="")
        print(end='\n')
            
def all():
    with open("Expense.csv","r") as file:
        nav = ["Date","Catogary","Amount"]
        gaps = {
        "Date":25,
        "Catogary":10,
        "Amount":10
        }
    
        for i in range(len(nav)):
            item = nav[i]
            gap = gaps[item]
        
            padding = gap + len(item)
            print(f'{item:>{padding}}',end="")
        print(end="\n")
        print("-"*63)
        isfrist = True
        for i in file:
            if isfrist == True:
                isfrist = False
                continue
            view(i.split(","),nav,gaps)

    
