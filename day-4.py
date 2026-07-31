'''
Identity Operators --> check the identity of an object --> id()

a=5
b=a
print(id(a))
print(id(b))
c=5
print(id(c))
print(a is c)
print(5==5)

a=[1,3,5,6]
b=a
print(id(a))
print(id(b))
c=[1,3,5,6]
print(id(c))
#As we have List(Mutable Collection)
#ids where as values are same
print(c is a) #output False
print(c==a) #output True
print(a is not c)

#Bitwise Operations --> we perform bitwise operations over operands
#& (and),|(or),^(XOR),shifting operators(<<,>>)
#Number eill be converted to binary format

print(5&3) #both 5 and 3 to be converted binary and bitwise and is performed

print(5|3) #bitwise or

print(5^3) #Bitwise XOR

print(5 and 3)#here and is logical operator checks for both existaances
#returns 5 is in above case

print(5 or 3)#return 3 in this case

#Leftshift Operator << ,Right shift Operator >>


print(5<1) #False
print(5<<1)#o/p is 10 #Left shift operations by 1 position
print(5>>1)#Right shift operation

print(15<<2)#Convert 15 to binary and perform 2 times shifting

print(15>>2)#same 2 times right shifting


#Input Formating --> input(),int(input),float(input())
#you know -->single input
#2 or 3 integers --> list(map(int,input().split(',')

names= input ("Enter the names:").split(',')
print(names)

name1,name2=map(str,input,("Enter the Friends names:").split(','))
print(name1,name2)

#Tokens -->Numeric Datatypes --> Operators -->flow of the program
#control Block Statements -->thet control the flowf the program
#When to execute,how to execute
#Conditional statements-->if,else,elif(rely on condition to be executed)
#repetition statement (loop)-->for,while
#Conditional statement-->if usage

syntax:

if<condition>:
    statement(s)...
    ......
    
#age=15
age=int(input("Enter the age:"))
if age>=18:
        print('your age is:',age)

age=int(input("Enter the age:"))
if age>=18 and age in [19,21,20]:
    print('your age is',age)
    print(age)

#else:
     statement(s)..

     if-else usage as below:

     if<condition>:
     statement(s)...
     ....
     else:
     statement(s).....
     ....

'''
#Vote Eligibility->To check his/her voter eligiablity and give access...

age=int(input("Enter the age:"))
if age>=18:
    print("you have voter eligiablity and age is",age)
    print("Acess granted")
else:
        age=18-age
        print("You dont have eligiablity as your age is",age,"years") 







































































































