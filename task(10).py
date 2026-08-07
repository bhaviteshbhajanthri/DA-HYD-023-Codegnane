'''#Cricket innings...
runs = [4,6,1,0,2,4,0,6]
total_score = 0
boundaries = 0
dot_balls = 0

for run in runs:
    total_score += run
    if run == 4 or run == 6:
        boundaries += 1
    elif run == 0:
        dot_balls += 1

print(f"Total_score: {total_score}")
print(f"Boundaries: {boundaries}")
print(f"dot balls: {dot_balls}")

'''
#ATM Pin Genarator...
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
    
    
    
   
