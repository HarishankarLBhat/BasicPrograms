x=int(input("Enter number of  tasks you wanna do today:"))
task=[]
category=[]
deadline=[]
for i in range(x):
    task.append(input("\nEnter your task:"))
    category.append(input("Enter category:"))
    deadline.append(int(input("Enter the starting hour of task in 24hr format")))
#variables used to store above 3 temporarily
for j in range (x-1):
    for i in range(x-1):
        if deadline[i]>deadline[i+1]:
            t3=deadline[i]
            deadline[i]=deadline[i+1]
            deadline[i+1]=t3
            t2=category[i]
            category[i]=category[i+1]
            category[i+1]=t2
            t1=task[i]
            task[i]=task[i+1]
            task[i+1]=t1
print("Today's task in order are:[the are printed in order-task,category,deadline]")
for x in range (len(task)):
    print(task[x],"",category[x],"",deadline[x])