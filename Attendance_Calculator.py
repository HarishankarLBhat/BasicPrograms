import sys
n=int(input("Enter the number of subjects you want to calculate attendance for:"))
conducted=[]
attended=[]
subject=[]
for i in range(n):
    subject.append(input("Enter subject name:"))
    conducted.append(int(input("Enter total class conducted:")))
    attended.append(int(input("Enter total class attended:")))
    print("\n")
    if conducted[i] <=0 :
         sys.exit("you need to attend atleast 1 class to calculate attendance percentage")
    if attended[i]>conducted[i]:
         sys.exit("invalid input,you cannot attend classes more than conducted classes")
for q in range(n):    
    per=attended[q]/conducted[q]*100
    x=0
    y=0
    while((attended[q]+x)/(conducted[q]+x)*100 < 75):
        x=x+1
    while((attended[q])/(conducted[q]+y)*100>=75):
        y=y+1
    print("You have ",per,"%"" attendance for ",subject[q])
    if per>= 75:
        print("you have met attendance requirement")
        print("You can bunk ",y-1,"",subject[q]," classes and still meet attendance requirement \n")
    else:
            print("you haven't met attendance requirement")
            print("you need to attend ",x,subject[q],"classes to meet requirement \n")  
