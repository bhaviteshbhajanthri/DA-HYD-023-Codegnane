'''
Tokens -->Variables, punctatuors

Tokens --> Named memory location,its a placeholder for data
#Rules are to be followed

#multiAssignment of Variables

name, age, place = 'codegnan' ,7,'Hyderabad'
print(name,age,place)
print(name,age,place,sep=',')
print(name,age,place,sep='----->')

#a,b = 2,4,5 #ValueError as too many values to unpack
#Reassigning Variables

name = "codegnan"
a,b = 45,1.5
print(a,b)
a,b = b,a
print(a,b,sep=',')

#a,b = b,c #NameError as c is not defined
#print(a,b)

#Delting the variables -->del
#del a
#print(a)
#del a,b
#print(a,b)

#Punctuators --> [](Lists),()(tuples),{}(Dict,sets)
name = "codegnan";age = 7;course = 'Data_Analysis'
print(name,age,course)

#Datatypes --> Numeric (int,float,complex),boolean,None,
          #-->Sequences -->Lists,Tuples,Sets,Strings,
               #           Frozensets,mappinga(dict)

#Numeric type -->int,float,complex

#int datatype --> quantity,age..
age = 7
print(age)
print(type(age)) #type --> returns the datatype of object

print(type(234))

#quantity =03 #it is not allowed
#print(quantity)

#float datatype --> tem,salary,price
price = 750.24;discount = 2.5
print(price,discount)
print(type(price))

#complex -->combination of real and imag
i = 4
data = 5+i
print(data)

data= 5+2j #j is imag representation
print(data)
print(type(data))

#Roolean --> True / False

valid = True
print(type(valid))

error = False
print(type(error))


#Typecasting --> converting one type to another type
#Python by default follows Implict Type  (we need not mention the datatype)

#We will go for Explict Conversion

#Every built-in  datatype is a built-in function
int,float,complex,bool

#Typecasting --> int -->float,complex,bool

age = 35.2
print(type(age))
b = float(age)
print(b)
c = complex(age)
print(c)
d = bool(age) #return True for existing data
print(d)
e=bool(0)
print(e)

#Float --> Typecasting -->int,complex,bool

price=750.45
print(type(price))
d=int(price)
print(d)
print(type(price))
e= complex(price)
print(e)
print(type(price))
f= bool(price)
print(f)

#complex --> Typecasting --> int,float,bool
data=2+5j
print(type(data))
#b=int(data)#TypeError
#print(data)
#c=float(data)
#print(c)
#d=bool(data)
#print(d)
#print(type(d))
'''
f=45+2.5+2+3j+False
print(f)
'''
numbers=
'''




























































