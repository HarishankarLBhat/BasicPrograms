x=int(input("Enter number of pending tasks:"))
task=[]
category=[]
for i in range(x):
    task.append(input("\nEnter your task:"))
    category.append(input("Enter category:"))
c=len(category)
cat=input("Which category tasks you want to know:")
for i in range (c):
    if category[i].upper()==cat.upper():
        print(task[i])