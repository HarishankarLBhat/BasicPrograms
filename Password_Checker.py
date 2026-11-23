import getpass
s=getpass.getpass("Enter password to access:")
print("\033[32mPassword Recieved!")
l=len(s)
upper=False
lower=False
sp=False
score=0
x=""
digit=False
for i in range(l):
    x=s[i]
    if x.isupper()==True:
        upper=True
    elif x.islower()==True:
        lower=True
    elif x.isdigit()==True:
        digit=True
    elif  x.isalnum()==False:
        sp=True
    else:
        continue
print("\033[31mCriteria check:\033[0m")
if l>=8:
    print("\033[32mLength>=8!")
    score+=1
else:
    print("\033[31mLength<8!")
if upper==True:
    print("\033[32mUppercase Letters ae present!")
    score+=1
else:
    print("\033[31mNo Upperase Letters!")
if lower==True:
    score+=1
    print("\033[32mLowercase Letters are present!")
else:
    print("\033[31mNo Lowercase Letters!")
if digit==True:
    print("\033[032mDigits are Present!")
    score+=1
else:
    print("\033[031mNo Digits!")
if sp==True:
    score+=1
    print("\033[32mSpecial Character Present!")
else:
    print("\033[31mNo Special Characters!")
print("\n")
if score>=5:
    print("\033[034mAll Basic Criteria Met!")
    print("\033[32mStrong Password!\033[0m")
elif score>=3 and score<5:
    print("\033[031mAll Basic Criteria Didn't Met!")
    print("\033[33mModerate Password!\033[0m")
else:
    print("\033[031mAll Basic Criteria Didn't Met!")
    print("\033[31mWeak Password!\033[0m")
