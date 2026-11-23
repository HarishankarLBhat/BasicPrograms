Expense=[]
total=0
Category=[]
x=0
i=0
n=int(input("Enter number of Expenses:"))
for i in range(n):
    Expense.append(int(input("Expense:")))
    Category.append(input("category:"))
    print("Expense Added Succesfully!\n")
    highest=Expense[0]
    s=Category[0]
    total=total+Expense[i]
print("Total Expense =",total)
Average=total/n
for x in range(n):
    if(Expense[x]>highest):
        highest=Expense[x]
        s=Category[x]
print("Highest Expense is",highest)
print("Category of Expense is",s)
print("Average Expense is :",Average)