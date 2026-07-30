#Numeric datatype --> int,float,compex along with boolean

#Input formating -->Accepting input from the user --> input()

#Accepting integer input from user
#by default input() accepts any input -->
#int(input()) --> will accept only integers
'''
age=input("Enter the age:") 
print(age)
print(type(age))

#float(input()) -->accepts integers,float values
age=input("Enter the age:")
print(age)
print(type(age))

#Accepting string input from user

name=input("Enter the age")
print(name)
print(type(name))


#space seperated values
a=input().split()
print(a)
#coma seperated values
a=input("Enter the values;").split(',')
print(a)

#List of integers
marks=int,input("Enter the values;").split(',')
print(marks)

#list of integers
marks=list(map(int,input("Enter the values").split(',')))
print(marks)

#List of integers
marks=list(map(int,input("Enter the values").split(',')))
print(marks)

#Now we want to accept 2 values from user
age,salary,= map(int,input("Enter the values").split(','))
print(age)
print(salary)


#single input --> int(input())
#two inputs -->a,b=map(int,input().split('.')
#any number results as list --> a=list(map(int,input().split(','))

#Accepting input from user --> int,float -> input formatting

#Operaters --> operators perform operations between values (operands)
#7 types --> Arthemetic,Assignment,comparision (Relationship)
#Membership,identify,logical,bitwise

#Arthemetic operators -->Arithemic operations
#+,-,*,/
print(5+3)
print(5-3)
print(5*3)
print(5/3)#Float value
#Floor Division (Integer division) -->returns quotient
print(5//3)
#modules -->divisible rules --> returns reminder
print(5%4) # o/p is 1
#power (exponential)
print(5**3) # o/p is 625

#task--.Accept integer input as length,breadth -->find the area of rectangle
#Area=length*breadth
print(10&7) # o/p is 2
l,b=map(int,input("Enter the length breadth values").split(','))
c=l*b
print('result:',c)#o/p is 2

#Assignment operators -->assign the values
#=, +=, -=
a=45
print(a)
#update the value of a
a = a + 5 #a+= 5
print(a)
b = 35
b += a #b = b + a
print(b)
b -= 5 #b = b-5
print(b)
#Task: *=,/=,//=,%=,**= workout

#comparision Operators -->we commpare thw values -->boolean
# == (equal to),!=(not equal to),<(less than),>(greater than)
# <= (less than or equal to) >= (greater than or equal to)
age=25
print(age==25)
print(age!=35)
print(age<25)
print(age<=25)
print(age>35)
print(age>=35)
print(-5<-1)

#Membership Operators -->in,not in -->boolean
#it checks for the  existence of an object in a collection

marks=[56,75,45,85]
print(35 in marks)
#print(35 in 355) #TypeError

print(25 not in marks)
print('code' in 'codegnan')
print('4' in 'abc$fg')

#Logical Operators --> logical decision making -->and,or,not
#and -->all conditions to be satisfied
#or -->any one condition to be satisfied

a=(25 in [25,45,65]) and 45 < 56
print(a)
b= 45 > 56 or 25 <= 45
print(b)
c = not(True)
print(c)
'''





































