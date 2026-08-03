'''
#control statement --> control of flow of execution of the program
                   --> conditional statements --> if,elif,else...
                   --> Repetition statements(Loops) --> for,while (for with else)
                                                            (while with else)
                   --> Jumping statements --> break,continue,pass
'''
#Loops --> loops helpful for repetition (Automative tasks)
#for keyword will be helpful to iterate over a sequence / range 
#syntax for (For Keyword):
'''
for <temparory_var> in sequence/range:
     statements(s)....
     .......

#range(start,stop,step)
#by default range picks 0 as start value
for i in range(10):
    print(i)
#In above case we got 10 iterations
for i in range(1,10):
    #if i > 5:
        #print(f'value of i is -->{i}')
    #Now i want to get only even numbers with above conditions
    if i > 5 and i%2 ==0:
       print(f'final value of i is --> {i}')
       
#range(start,stop,stop,) -->here step -->interval...
for i in range(1,10,-1):
    print(i)
    print("Done")
    
for i in range(10,1,-1):
    print(i)
for i in range(-10,0,1):
    print(i)
    
#print-10 to -1
for i in range(-10,0,1):
    print(i)
    

#[] --> we generally Lists
names = ['bhavitesh','bablu','bhavitesh']
print(len(names)) #len(obj) --> returns the number of items in a container
for name in names:
    #print(name)
    #print(f'student name is {name}')
    if name == "sai ram":
        print(f"student name is {name}")

#Calculate the sum of first 10 numbers
#first understand your input --> range (11) -->10 numbers
#second understand your output --> sum 9numbers)
#third we need to map the logic

result = 0 #target variable
for i in range(11):
    #print(i)
    #print(f'result id {i+i}')
    result = result + i #result +=i
    print(f'Now the result is {result}')
print(f'sum of 10 numbers is {result}')

#Calculate the sum of first 10 even numbers
result = 0 #target variable
for i in range(11):
   if i % 2 == 0:
    result = result + i #result +=i
    print(f'now the result is {result}')
print(f'sum of 10 numbers is {result}')   
'''
#Understand the usage with Fitness streak example










































































    
    
