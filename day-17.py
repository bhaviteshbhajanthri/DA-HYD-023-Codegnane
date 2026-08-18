'''
Tokens,Datatypes --> Control Flow Statements --> if,elif,else,for,while,break,continue...

Procedure Oriented programming

Functions --> A Function is a block of code which performs a specific task
Its a reusable block of code where we define using def keyword
Advantages -->Code reusability,code Maintanablity,ease of debugging,avoiding code duplication...

def fname(parameters): Function defn
    """Doc String"""Description
    Statement(s)....
    ..........          Function body
    return value(s)....
fname(args)            Function call
'''

#To perform sum of given objects)
'''def add(a,b):
    """Sum of objets"""
    c = a+b
    return c
print(add(12,3)) #Addition
print(add('code','gnan')) #Concatenation
print(add([12,5],[12,34])) #merging
c,d = map(int,input("Enter the values:").split(','))
print(c,d)
print(add(c,d))


def add(a,b):
    """Sum of objects without return"""
    print(a+b)
add('code','gnan')
print(add(12,-34)) #It returns result along with None

name,age,salary = 'Bhavitesh',25,1000000
#Usage of return

def details():
    return name,age,salary
print(details())

There are 5 types of arguments:

--> Positional Arguments
--> Default Arguments
--> Keyword Arguments
--> Variable length arguments  (*args)
--> keyword  variable length arguments  (**kwargs)

#Positional Arguments  --> Number of arguments in function defn should
#match with functional call (order has to be maintained)
#print(len(123,234)) this is as per built-in len (obj) will accept one argument

def details(name,place):
    """To store the details"""
    #name = "codegnan"
    #place = "hyderabadh"
    #return name,place
    print(f'Name is {name}')
    print(f'Place is {place}')
#print(details("Bhavitesh","codegnan"))
#print(details("Bablu","vizag"))
#print(details("vizag","shyam",34)) #raises TypeError as only 2 positional arguments but 3 were given

#Default arguments -->we can make arguments as default but not first argument
#as default
#def grocery(item,price=35):
#def grocery(item
def grocery(item,"Burger"price):
    """usage of default arguments"""
    print(f'the item is {item}  and the price is {price}')

grocery("Milk",32)
#grocery(32,"Milk")
grocery("Bread",45)#by default we have given price as 35
grocery()#as both item and price as default arguments
'''

#keywords arguments -->whenever we want to specify the name of argument
def employee(name,salary,role):
    """Keyword arguments usage"""
    print(f'Employee name is  {name},role is {role} and salary is {salary} and work in {place}')
employee("bablu",20000,"Admin")
employee(salary = 25000,role="Frontdesk",name="bhavitesh")
employee("Bhavitesh",25000,"IT","Codegnan")

    

