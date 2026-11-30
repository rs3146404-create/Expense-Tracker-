class total:
    def catogary(self,catogary):
        list = []
        ful_data = []
        with open("Expense.csv","r") as file:
            
            file_lines = file.readlines()

            for i in range(1, len(file_lines)):
                Date,Catogary,Amount = file_lines[i].strip().split(",")
                if Catogary == str(catogary):
                    list.append(int(Amount))
                    ful_data.append(f'{Date},{Catogary},{Amount}\n')
        for j in ful_data:
            print(j)
        print(f'Total {catogary} bill :{sum(list)}')
        
    def month(self,num):
        self.num = (((num-num)-num)*31)-1
        with open("Expense.csv","r") as file:
           f = file.read().split("\n")
           output = f[self.num:-1]
           for i in output:
               print(i)
                
           
            
    
    def week(self,num):
        self.num = (((num-num)-num)*7)-1
        
        with open("Expense.csv","r") as file:
            f = file.read().split("\n")
            output = f[self.num:-1]
            for i in output:
               print("1",i)
               
                
                    

# s = total()
# s.catogary("food")
# # s.month(1)
# s.week(4)