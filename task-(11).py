'''
#Guessing secrete number

secret_number = 123
guess = None

print("Welcome to the Number Guessing Game!")

while guess != secret_number:
    try:
        guess = int(input("Enter your guess: "))
        
        if guess < secret_number:
            print("Too low! Try again.")
        elif guess > secret_number:
            print("Too high! Try again.")
        else:
            print("Congratulations! You guessed the secret number (123)!")
    except ValueError:
        print("Invalid input. Please enter a valid number.")
        


# otp verification
otp = "1777"
max_attempts = 8
current_attempt = 0
while current_attempt <= max_attempts:
    entered_otp = input("Enter the otp:")
    if entered_otp == otp:
        print("Login_successful")
        break
        #continue #it holds for this conditions and skips to the next part 0
    else:
       print("Entered otp is wrong..Try again carefully")
       current_attempt +=1
else:
    print("Account Locked,try after 24hours...")
'''
'''
secret="python"
max_attempts = 3
while current<max_attempts:
    a=input()
    if (a==secret()
        print("access granted")
        break
    else:
        remaining=max_attempts-current_attempt
        print(f"wrong guess and you have only attempts")
        current +=1
        else:
            print("chances over")
'''
secret = "Python"
chances=3
answer = input()
while chances>0 and answer!=secret:
    chances =chances-1
    if chances >0:
        answer = input()
if answer == secret:
    print("You won the game")
    print("Remaining chances",chances)
else:
    print("You lost the game")
    print("remaining chances",chances)









              
    
