'''
usage of else with for --> the else keyword will only be executed when the loop is completely

#for with else...
work_log = [0,1,1,1,0,1,0]
#result variable --> longest streak
longest_streak = 0 #target variable
current_streak = 0
for day in work_log:
    if day == 1:
        #print(day)
        current_streak = current_streak = 1
        if current_streak > longest_streak:
           longest_streak = current_streak
           print(longest_streak)
           break
       else:
           current_streak = 0 #streak break
else:
    print(f'Longest_streak is {longest_streak}')
print("Execution done")    

#for-else with notifications scenario

#notification =[0,0,0,0]
#try to take notification from user --> list of integers
notifications = list(map(int,input("Enter rhe values --> 0 or 1:").split(',')))
for notification in notifications:
 if notification == 1:                
        print('unread notification')
        break
else:
    print('no notifications')
'''

#While --> it relies on condition,it will be completly executed untill the condition is satisfied

'''
syntax while:

while<conditions>:
    statements(s).....
    ........
    .......


while True:
    print("Yes")
    break

#It runs an infinite loop we need to press ctrl+c (keyboard interrupt)

i =10 #initialised statement
while i>=0:
    print(i)
    i=i-1 #counter

#get the counter from 10 to 1
i = 10
while i>=1:
    print(i)
    i=i-1#decrement i-=1
    
i = 0
while i<=10:
    print(10-i)
    i =i+1
'''

#banking scenario --> PIN authentaction if more than 3 attempts
#Account locked..

pin = "1777"
max_attempts = 3
current_attempt = 0
while current_attempt <= max_attempts:
    entered_pin = input("Enter the ATM PIN:")
    if entered_pin == pin:
        print("Login_successful")
        break
        #continue #it holds for this conditions and skips to the next part 0
    else:
       print("Entered PIN is wrong..Try again carefully")
       current_attempt +=1
else:
    print("Account Locked,try after 24hours...")
    
     
    









































    
