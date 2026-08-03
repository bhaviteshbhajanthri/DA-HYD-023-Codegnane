'''5
#even odd checker09
num = int(input("enter a number:"))
if num == 0:
    print("zero neither even nor odd")
elif num < 0 and num % 2 == 0:          
    print("negetive even number")
elif num < 0 and num % 2!=0:
    print("negitive odd number")
elif num >0 and num  % 2 == 0:
    print("even number")
else:
    print("odd number")
'''
#month
num=int(input("enter the month mumbers:"))
if num in (12,1,2):
    print("winter")
elif num in (3,4,5):
    print("spring")
elif num in (6,7,8):
    print("summer")
elif num in (9,10,11):
    print("autumn")
else:
    print("if month number < 12 invalid")
        
